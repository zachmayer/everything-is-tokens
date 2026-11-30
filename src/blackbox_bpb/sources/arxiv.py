"""arXiv papers first submitted in the month under CC BY, CC BY-SA or CC0, as Markdown from arXiv's
LaTeXML HTML of version 1.

Two domains: math (primary category math.* or stat.*) and science (physics archives, astro-ph,
cond-mat, quant-ph, eess, q-bio, cs). collect() yields up to `limit` documents per domain,
alternating domains, and yields only items that pass check().

Metadata and licenses come from OAI-PMH, exact v1 timestamps from the export API, full text from
arxiv.org/html/<id>v1. Skipped: papers without HTML or with LaTeXML errors, papers that disclose AI
help, and bodies still showing an author's full name or an email address after cleaning.
Raw downloads are cached under .cache/arxiv/; requests are spaced 3 s apart.
"""

import hashlib
import itertools
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

import lxml.etree
import lxml.html
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

from blackbox_bpb.collect import CACHE as CACHE_ROOT
from blackbox_bpb.collect import USER_AGENT, Item, check, html_to_markdown, in_month, month_bounds

DOMAINS = ("math", "science")

CACHE = CACHE_ROOT / "arxiv"
OAI = "https://oaipmh.arxiv.org/oai"
API = "https://export.arxiv.org/api/query"
SETS = ("math", "stat", "physics", "cs", "q-bio", "eess")
LICENSES = {
    "http://creativecommons.org/licenses/by/4.0/": "CC-BY-4.0",
    "http://creativecommons.org/licenses/by-sa/4.0/": "CC-BY-SA-4.0",
    "http://creativecommons.org/publicdomain/zero/1.0/": "CC0-1.0",
}
SCIENCE_ARCHIVES = (
    "physics", "astro-ph", "cond-mat", "quant-ph", "gr-qc", "hep-ex", "hep-lat", "hep-ph", "hep-th",
    "math-ph", "nlin", "nucl-ex", "nucl-th", "eess", "q-bio", "cs",
)  # fmt: skip
ML_CATEGORIES = {"cs.AI", "cs.CL", "cs.LG"}
PER_AUTHOR = 2
FRONT_MATTER_CHARS = 300  # loose paragraphs shorter than this outside the sections are dropped
MAX_ERRORS = 5  # LaTeXML error marks a paper may have before its HTML counts as broken
SPACING = 3.0  # seconds between requests to arXiv
NOT_FOUND = 404
OAI_NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "a": "http://arxiv.org/OAI/arXiv/"}
ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}
DROP = {
    "ltx_authors", "ltx_dates", "ltx_bibliography", "ltx_title_document", "ltx_title_abstract",
    "ltx_note", "ltx_note_mark", "ltx_pubnotes", "ltx_rdf", "ltx_classification", "ltx_keywords",
    "ltx_page_logo", "ltx_nodisplay", "ltx_ERROR",
}  # fmt: skip
PLACEHOLDER = re.compile(r"QZXMATH(\d{6})XZQ")
CHECKLIST = re.compile(r"checklist", re.IGNORECASE)  # NeurIPS-style templated checklists
AI_TOOL = re.compile(
    r"ChatGPT|GPT-\d|(?<!\w)(?<!Jean-)Claude\b(?! Shannon)|Anthropic|Gemini (?:\d|Pro|Flash|Ultra)"
    r"|Copilot|DeepSeek|(?i:generative AI|GAI tools?|AI[- ]assist\w*|LLM assistants?)"
    r"|AI(?:-based)? (?:tools?|assistants?|systems?|utilities|products?)"
)
AI_HEADING = re.compile(
    r"^#+ (?=.*\b(?:AI|artificial intelligence|LLMs?|generative)\b)"
    r"(?=.*\b(?:use|usage|statement|declaration|disclosure|methodology|tools?)\b)",
    re.IGNORECASE | re.MULTILINE,
)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
AI_VERB = re.compile(
    r"\b(?:(?:was|were) used|used|employed|use of|assist\w*|help\w*|suggested|prepar\w*|polish\w*|revis\w*"
    r"|refin\w*|generated|produced|found by)\b",
    re.IGNORECASE,
)
AI_OBJECT = re.compile(
    r"\b(?:manuscript|paper|document|section|text|writing|draft\w*|language|grammar|typos|clarity"
    r"|readability|wording|phrasing|exposition|proofs?|derivations?|this (?:work|note|article|project)"
    r"|the authors?)\b",
    re.IGNORECASE,
)

_last_request = [0.0]


@dataclass(frozen=True)
class Paper:
    id: str  # without version
    title: str
    category: str  # primary
    license: str
    authors: tuple[str, ...]

    @property
    def url(self) -> str:
        return f"https://arxiv.org/abs/{self.id}v1"


def _not_found(error: BaseException) -> bool:
    return isinstance(error, urllib.error.HTTPError) and error.code == NOT_FOUND


@retry(
    retry=retry_if_exception(lambda error: not _not_found(error)),
    stop=stop_after_attempt(5),
    wait=wait_exponential(min=5, max=120),
    reraise=True,
)
def _download(url: str) -> bytes:
    time.sleep(max(0.0, _last_request[0] + SPACING - time.monotonic()))
    _last_request[0] = time.monotonic()
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310 -- https constants
    with urllib.request.urlopen(request, timeout=120) as response:  # noqa: S310 -- https constants
        return response.read()


def fetch(url: str) -> bytes | None:
    """The body at url, or None on 404; cached on disk (an empty file records a 404)."""
    path = CACHE / hashlib.sha256(url.encode()).hexdigest()
    if not path.exists():
        try:
            data = _download(url)
        except urllib.error.HTTPError as error:
            if not _not_found(error):
                raise
            data = b""
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return path.read_bytes() or None


def domain_of(category: str) -> str | None:
    if category.startswith(("math.", "stat.")):
        return "math"
    if category.split(".", maxsplit=1)[0] in SCIENCE_ARCHIVES:
        return "science"
    return None


def group_of(category: str) -> str:
    """Science's spread unit: ML categories together, else the archive (hep-* as one)."""
    if category in ML_CATEGORIES:
        return "cs-ml"
    archive = category.split(".", maxsplit=1)[0]
    return "hep" if archive.startswith("hep-") else archive


def parse_records(xml: bytes, month: str) -> tuple[list[Paper], str | None]:
    """The month's new CC-licensed papers in one ListRecords page, and its resumption token."""
    root = lxml.etree.fromstring(xml)
    prefix = month_bounds(month)[0].strftime("%y%m.")
    papers = []
    for meta in root.iterfind(".//oai:metadata/a:arXiv", OAI_NS):
        paper_id = meta.findtext("a:id", "", OAI_NS)
        license_ = LICENSES.get(meta.findtext("a:license", "", OAI_NS).strip())
        if not paper_id.startswith(prefix) or license_ is None:
            continue
        if meta.findtext("a:journal-ref", "", OAI_NS).strip():  # published before: older text
            continue
        authors = tuple(
            " ".join(f"{a.findtext('a:forenames', '', OAI_NS)} {a.findtext('a:keyname', '', OAI_NS)}".split())
            for a in meta.iterfind("a:authors/a:author", OAI_NS)
        )
        papers.append(
            Paper(
                id=paper_id,
                title=" ".join(meta.findtext("a:title", "", OAI_NS).split()),
                category=meta.findtext("a:categories", "", OAI_NS).split()[0],
                license=license_,
                authors=authors,
            )
        )
    token = root.findtext(".//oai:resumptionToken", None, OAI_NS)
    return papers, token or None


def harvest(month: str) -> list[Paper]:
    """Every new CC-licensed paper of the month in SETS, deduplicated."""
    start, end = month_bounds(month)
    last = min(end - timedelta(days=1), datetime.now(UTC))
    papers: dict[str, Paper] = {}
    for set_ in SETS:
        query = {
            "verb": "ListRecords",
            "metadataPrefix": "arXiv",
            "set": set_,
            "from": f"{start:%Y-%m-%d}",
            "until": f"{last:%Y-%m-%d}",
        }
        url = f"{OAI}?{urllib.parse.urlencode(query)}"
        while url:
            xml = fetch(url)
            if xml is None:
                msg = f"OAI-PMH 404: {url}"
                raise RuntimeError(msg)
            page, token = parse_records(xml, month)
            papers.update((paper.id, paper) for paper in page)
            url = f"{OAI}?verb=ListRecords&resumptionToken={token}" if token else ""
    return list(papers.values())


def parse_published(xml: bytes) -> dict[str, datetime]:
    """Each paper's v1 submission time from an export API feed, keyed by id without version."""
    root = lxml.etree.fromstring(xml)
    published = {}
    for entry in root.iterfind("atom:entry", ATOM_NS):
        paper_id = re.sub(r"v\d+$", "", entry.findtext("atom:id", "", ATOM_NS).rsplit("/abs/", 1)[-1])
        stamp = entry.findtext("atom:published", "", ATOM_NS)
        published[paper_id] = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    return published


def first_published(ids: list[str]) -> dict[str, datetime]:
    query = urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": len(ids)})
    xml = fetch(f"{API}?{query}")
    if xml is None:
        msg = f"export API 404 for {ids}"
        raise RuntimeError(msg)
    return parse_published(xml)


def _classes(element: lxml.etree._Element) -> set[str]:
    return set((element.get("class") or "").split())


def _with_class(tree: lxml.etree._Element, classes: set[str]) -> list[lxml.etree._Element]:
    return [element for element in tree.iter() if _classes(element) & classes]


def _replace(element: lxml.etree._Element, text: str) -> None:
    """Swap element for plain text, keeping its tail."""
    parent = element.getparent()
    if parent is None:
        return
    rest = text + (element.tail or "")
    previous = element.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + rest
    else:
        parent.text = (parent.text or "") + rest
    parent.remove(element)


def _tex(math: lxml.etree._Element) -> str:
    """The alttext, whitespace collapsed, nested $x$ (as in \\text{for $x$}) as \\(x\\) so it can't
    end the outer $...$; in a tabular, bars as \\vert so pipe tables survive."""
    tex = " ".join(math.get("alttext", "").split())
    tex = re.sub(r"(?<!\\)\$(.*?)(?<!\\)\$", r"\\(\1\\)", tex)
    if any("ltx_eqn_table" not in _classes(table) for table in math.iterancestors("table")):
        return tex.replace("\\|", "\\Vert ").replace("|", "\\vert ")
    return tex


def _equation_row(row: lxml.etree._Element) -> str:
    """One displayed equation row's LaTeX, without its equation number."""
    parts = []
    for cell in row.iterfind("td"):
        if "ltx_eqn_eqno" in _classes(cell):
            continue
        maths = list(cell.iter("math"))
        if maths:
            parts.extend(_tex(math) for math in maths)
        elif text := " ".join(lxml.etree.tostring(cell, method="text", encoding="unicode").split()):
            parts.append(f"\\text{{{text}}}")
    return " ".join(part for part in parts if part)


def _hold_math(article: lxml.etree._Element) -> list[str]:
    """Replace equation tables and math with placeholders; return the LaTeX they stand for."""
    held: list[str] = []

    def hold(tex: str) -> str:
        held.append(tex)
        return f"QZXMATH{len(held) - 1:06d}XZQ"

    for table in _with_class(article, {"ltx_equation", "ltx_equationgroup"}):
        parent = table.getparent()
        if table.tag != "table" or parent is None:
            continue
        div = lxml.etree.Element("div")
        for row in table.iter("tr"):
            if tex := _equation_row(row):
                lxml.etree.SubElement(div, "p").text = hold(f"$${tex}$$")
        div.tail = table.tail
        parent.replace(table, div)
    for math in list(article.iter("math")):
        tex = _tex(math)
        delimiter = "$$" if math.get("display") == "block" else "$"
        _replace(math, hold(f"{delimiter}{tex}{delimiter}") if tex else "")
    return held


def _promote_header(table: lxml.etree._Element) -> None:
    """Make a tabular's first row its header, so the pipe table has no empty header row."""
    rows = table.findall("tr") + table.findall("tbody/tr")
    if table.find("thead") is not None or not rows:
        return
    head = lxml.etree.Element("thead")
    table.insert(0, head)
    head.append(rows[0])
    for cell in rows[0].iterfind("td"):
        cell.tag = "th"


def _compact_row(line: str) -> str:
    """A pipe-table line without pandoc's alignment padding."""
    if not (line.startswith("|") and line.endswith("|")):
        return line
    if re.fullmatch(r"[|:\- ]+", line):
        return re.sub(r"-{3,}", "---", line.replace(" ", ""))
    return re.sub(r"\s*\|\s*", " | ", line).strip()  # \s also takes the no-break spaces in the padding


def ai_disclosure(body: str) -> bool:
    """Whether the paper says an AI assistant helped make it: an AI-use heading, or a sentence
    naming an assistant, a use and something of the paper's (its text, proofs, authors)."""
    if AI_HEADING.search(body):
        return True
    return any(
        AI_TOOL.search(sentence) and AI_VERB.search(sentence) and AI_OBJECT.search(sentence)
        for sentence in re.split(r"(?<=[.!?])\s+", body)
    )


def _hollow_sections(article: lxml.etree._Element) -> list[lxml.etree._Element]:
    """Sections that are only a heading, or titled as checklists (venue templates, not the
    authors' prose)."""
    hollow = []
    for section in article.iter("section"):
        heading = next(iter(section), None)
        if heading is None or not re.fullmatch(r"h[1-6]", str(heading.tag)):
            continue
        rest = "".join(_text(child) for child in list(section)[1:]) + (heading.tail or "").strip()
        if CHECKLIST.search(_text(heading)) or not rest:
            hollow.append(section)
    return hollow


def _list_tags(article: lxml.etree._Element) -> list[lxml.etree._Element]:
    """Item label elements, to drop. Bullets and the "1." numbers of plain numbered lists go, as
    Markdown writes its own; a list labelled otherwise, like (a) or (i), becomes a bullet list with
    each label moved to the start of its item's first paragraph."""
    labels = []
    for items in list(article.iter("ul", "ol")):
        tagged = [
            (item, tags[0]) for item in items.iterfind("li") if (tags := _with_class(item, {"ltx_tag_item"}))
        ]
        labels.extend(tag for _, tag in tagged)
        texts = {item: _text(tag) for item, tag in tagged}
        if items.tag != "ol" or all(re.fullmatch(r"\d+\.", text) for text in texts.values()):
            continue
        items.tag = "ul"
        for item, text in texts.items():
            paragraphs = _with_class(item, {"ltx_p"})[:1]
            if paragraphs:
                paragraphs[0].text = f"{text} {paragraphs[0].text or ''}"
    return labels


def _text(element: lxml.etree._Element) -> str:
    return " ".join(lxml.etree.tostring(element, method="text", encoding="unicode").split())


def _loose_ends(article: lxml.etree._Element) -> list[lxml.etree._Element]:
    """Short loose paragraphs before the first, or after the last, section or long paragraph:
    affiliations, addresses, emails and contribution notes from macros LaTeXML doesn't know."""
    loose = []
    if article.find("section") is None:
        return loose
    for children in (list(article), list(reversed(article))):
        for child in children:
            if child.tag == "section":
                break
            if "ltx_para" not in _classes(child):
                continue
            if (
                len(lxml.etree.tostring(child, method="text", encoding="unicode").strip())
                >= FRONT_MATTER_CHARS
            ):
                break
            loose.append(child)
    return loose


def clean(html: bytes) -> tuple[str, int]:
    """The article's Markdown body and its count of LaTeXML error marks. Math reaches pandoc as
    placeholders and comes back as its LaTeX alttext, so pandoc neither converts nor escapes it."""
    tree = lxml.html.fromstring(html)
    articles = [element for element in tree.iter("article") if "ltx_document" in _classes(element)]
    if not articles:
        return "", 0
    article = articles[0]
    errors = len(_with_class(article, {"ltx_ERROR"}))
    chrome = _with_class(article, DROP) + list(article.iter("object", "img", "svg", "button"))
    for element in _list_tags(article) + _loose_ends(article) + _hollow_sections(article) + chrome:
        _replace(element, "")
    held = _hold_math(article)
    for table in list(article.iter("table")):
        _promote_header(table)
    for caption in article.iter("figcaption"):
        caption.tag = "p"
    lxml.etree.strip_tags(article, "figure")
    for element in article.iter():
        element.attrib.pop("id", None)  # LaTeXML ids would come out as {#id} attributes and ::: divs
    markdown = html_to_markdown(lxml.html.tostring(article, encoding="unicode"))
    markdown = "\n".join(_compact_row(line) for line in markdown.split("\n"))
    return PLACEHOLDER.sub(lambda match: held[int(match[1])], markdown), errors


def select(papers: list[Paper], domain: str) -> list[Paper]:
    """The domain's papers in a deterministic, month-spread order: by sha1 of the URL."""
    chosen = [paper for paper in papers if domain_of(paper.category) == domain]
    return sorted(chosen, key=lambda paper: hashlib.sha1(paper.url.encode()).hexdigest())  # noqa: S324 -- an order, not security


def _full(paper: Paper, domain: str, limit: int, taken: Counter[str]) -> str | None:
    """Why the spread caps rule paper out, or None. taken counts categories, groups and authors:
    at most limit // 10 per primary category and PER_AUTHOR per author; in science at most 7/50
    of limit from cs.AI, cs.CL and cs.LG together and limit // 5 per archive."""
    group = group_of(paper.category)
    if taken[paper.category] >= max(1, limit // 10):
        return "category full"
    group_cap = max(1, limit * 7 // 50) if group == "cs-ml" else max(1, limit // 5)
    if domain == "science" and taken[f"group:{group}"] >= group_cap:
        return "archive full"
    if any(taken[f"author:{author}"] >= PER_AUTHOR for author in paper.authors):
        return "author has 2"
    return None


def _body_problem(paper: Paper, body: str, errors: int) -> str | None:
    """Why a cleaned body can't be used, or None."""
    if errors > MAX_ERRORS:
        return f"LaTeXML errors: {errors}"
    if any(" " in author and author in body for author in paper.authors):
        return "author name in body"
    if ai_disclosure(body):
        return "discloses AI assistance"
    if EMAIL.search(body):
        return "email address in body"
    return None


def _document(paper: Paper, domain: str, month: str, published: dict[str, datetime]) -> Item | str:
    """The paper's item, or why it can't be one."""
    when = published.get(paper.id)
    if when is None or not in_month(when, month):
        return f"v1 not in month: {when}"
    html = fetch(f"https://arxiv.org/html/{paper.id}v1")
    if html is None:
        return "no HTML"
    body, errors = clean(html)
    if (problem := _body_problem(paper, body, errors)) is not None:
        return problem
    item = Item(domain, "arxiv", paper.url, when, paper.license, paper.title, body)
    if (reason := check(item, month)) is not None:
        return f"check: {reason}"
    return item


def collect_domain(papers: list[Paper], domain: str, month: str, limit: int) -> Iterator[Item]:
    """Up to limit items of the domain, spread by _full's caps."""
    taken: Counter[str] = Counter()
    rejected: Counter[str] = Counter()
    yielded = 0
    for batch in itertools.batched(select(papers, domain), 100):
        published = first_published([paper.id for paper in batch])
        for paper in batch:
            if yielded == limit:
                break
            result = _full(paper, domain, limit, taken) or _document(paper, domain, month, published)
            if isinstance(result, str):
                rejected[result.split(":", maxsplit=1)[0]] += 1
                print(f"arxiv: skip {paper.id} ({paper.category}): {result}", file=sys.stderr)
                continue
            taken.update([paper.category, f"group:{group_of(paper.category)}"])
            taken.update(f"author:{author}" for author in paper.authors)
            yielded += 1
            yield result
        if yielded == limit:
            break
    print(f"arxiv: {domain}: {yielded} items; skipped {dict(rejected)}", file=sys.stderr)


def collect(month: str, limit: int) -> Iterator[Item]:
    """Up to limit items per domain, math and science alternating."""
    papers = harvest(month)
    streams = [collect_domain(papers, domain, month, limit) for domain in ("math", "science")]
    for pair in itertools.zip_longest(*streams):
        yield from (item for item in pair if item is not None)
