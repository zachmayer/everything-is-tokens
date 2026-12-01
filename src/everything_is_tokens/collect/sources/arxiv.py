"""arXiv papers first submitted in the month under CC BY, CC BY-SA or CC0, as Markdown from arXiv's
LaTeXML HTML of version 1.

Two domains: math (primary category math.* or stat.*) and science (physics archives, astro-ph,
cond-mat, quant-ph, eess, q-bio, cs). find() lists up to `limit` papers per domain, alternating
domains, each one fetch() makes a document passing check().

fetch(url) takes an abstract URL, https://arxiv.org/abs/<id>v1. Metadata and licenses come from
OAI-PMH (find() harvests the month's records, fetch() reads the paper's own), v1's exact timestamp
and title from the export API pinned to v1 (the OAI record carries the latest version's title), full
text from arxiv.org/html/<id>v1, converted by latexml.py.
Skipped: papers with a journal reference (published before), papers without HTML or with LaTeXML
errors, papers that disclose AI help, and bodies still showing an author's full name or an email
address after cleaning.
Raw downloads are cached under outputs/cache/arxiv/; requests are spaced 3 s apart.
"""

import itertools
import re
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime

import click
import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    cc_license,
    check,
    in_month,
    latexml,
    month_bounds,
    month_days,
    skip,
    url_hash,
)

DOMAINS = ("math", "science")

OAI = "https://oaipmh.arxiv.org/oai"
API = "https://export.arxiv.org/api/query"
SETS = ("math", "stat", "physics", "cs", "q-bio", "eess")
SCIENCE_ARCHIVES = (
    "physics", "astro-ph", "cond-mat", "quant-ph", "gr-qc", "hep-ex", "hep-lat", "hep-ph", "hep-th",
    "math-ph", "nlin", "nucl-ex", "nucl-th", "eess", "q-bio", "cs",
)  # fmt: skip
ML_CATEGORIES = {"cs.AI", "cs.CL", "cs.LG"}
ABSTRACT_URL = re.compile(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v1)?")
PER_AUTHOR = 2
SPACING = 3.0  # seconds between requests to arXiv
OAI_NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "a": "http://arxiv.org/OAI/arXiv/"}
ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}
AI_TOOL = re.compile(
    r"ChatGPT|GPT-\d|(?<!\w)(?<!Jean-)Claude\b(?! Shannon)|Anthropic|OpenAI|Google Gemini"
    r"|Gemini (?:\d|Pro|Flash|Ultra)|Copilot|DeepSeek"
    r"|(?i:generative AI|GAI tools?|AI[- ]assist\w*|LLM (?:assistants?|tools?))"
    r"|AI(?:-based)? (?:tools?|assistants?|systems?|utilities|products?)"
)
AI_HEADING = re.compile(
    r"^#+ (?=.*\b(?:AI|artificial intelligence|LLMs?|generative)\b)"
    r"(?=.*\b(?:use|usage|statement|declaration|disclosure|methodology|tools?)\b)",
    re.IGNORECASE | re.MULTILINE,
)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# The authors saying outright that they used AI: "We used AI to discuss possible approaches to the
# proofs", "The authors used LLMs for ... editing".
AUTHORS_USED_AI = re.compile(
    r"\b(?:we|the authors?|I)\s+(?:also\s+)?(?:used|employed|utili[sz]ed)\s+(?:an?\s+)?"
    r"(?:AI|LLMs?|large language models?|generative AI)\b",
    re.IGNORECASE,
)
AI_VERB = re.compile(
    r"\b(?:(?:was|were) used|used|employed|use of|assist\w*|help\w*|suggested|prepar\w*|polish\w*|revis\w*"
    r"|refin\w*|generated|produced|found by|asked|fed|prompted|queried)\b",
    re.IGNORECASE,
)
AI_OBJECT = re.compile(
    r"\b(?:manuscript|paper|document|section|text|writing|draft\w*|language|grammar|typos|clarity"
    r"|readability|wording|phrasing|exposition|proofs?|derivations?|this (?:work|note|article|project)"
    r"|the authors?)\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Paper:
    id: str  # without version
    category: str  # primary
    license: str
    authors: tuple[str, ...]

    @property
    def url(self) -> str:
        return f"https://arxiv.org/abs/{self.id}v1"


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


def parse_paper(meta: lxml.etree._Element) -> Paper | str:
    """The paper in one OAI-PMH arXiv record, or why it can't be a document."""
    license_ = cc_license(meta.findtext("a:license", "", OAI_NS))
    if not license_:
        return "no CC BY, CC BY-SA or CC0 license"
    if meta.findtext("a:journal-ref", "", OAI_NS).strip():  # published before: older text
        return "journal reference: published before"
    authors = tuple(
        " ".join(f"{a.findtext('a:forenames', '', OAI_NS)} {a.findtext('a:keyname', '', OAI_NS)}".split())
        for a in meta.iterfind("a:authors/a:author", OAI_NS)
    )
    category = meta.findtext("a:categories", "", OAI_NS).split()[0]
    return Paper(meta.findtext("a:id", "", OAI_NS), category, license_, authors)


def parse_records(xml: bytes, month: str) -> tuple[list[Paper], str | None]:
    """The month's new CC-licensed papers in one ListRecords page, and its resumption token."""
    root = lxml.etree.fromstring(xml)
    prefix = month_bounds(month)[0].strftime("%y%m.")
    records = root.iterfind(".//oai:metadata/a:arXiv", OAI_NS)
    papers = [parse_paper(meta) for meta in records if meta.findtext("a:id", "", OAI_NS).startswith(prefix)]
    token = root.findtext(".//oai:resumptionToken", None, OAI_NS)
    return [paper for paper in papers if isinstance(paper, Paper)], token or None


def lookup(url: str) -> Paper | str:
    """The paper an abstract URL names, from its OAI-PMH record, or why it can't be a document."""
    match = ABSTRACT_URL.fullmatch(url)
    if match is None:
        return "not an arXiv abstract URL, https://arxiv.org/abs/<id>v1"
    query = {"verb": "GetRecord", "metadataPrefix": "arXiv", "identifier": f"oai:arXiv.org:{match[1]}"}
    xml = cached_get(f"{OAI}?{urllib.parse.urlencode(query)}", "arxiv", spacing=SPACING)
    meta = lxml.etree.fromstring(xml).find(".//oai:metadata/a:arXiv", OAI_NS)
    return "no OAI-PMH record" if meta is None else parse_paper(meta)


def harvest(month: str) -> list[Paper]:
    """Every new CC-licensed paper of the month in SETS, deduplicated."""
    first, last = month_days(month)
    until = min(last, f"{datetime.now(UTC):%Y-%m-%d}")
    papers: dict[str, Paper] = {}
    for set_ in SETS:
        query = {"verb": "ListRecords", "metadataPrefix": "arXiv", "set": set_, "from": first, "until": until}
        url = f"{OAI}?{urllib.parse.urlencode(query)}"
        while url:
            page, token = parse_records(cached_get(url, "arxiv", spacing=SPACING), month)
            papers.update((paper.id, paper) for paper in page)
            url = f"{OAI}?verb=ListRecords&resumptionToken={token}" if token else ""
    return list(papers.values())


def parse_published(xml: bytes) -> dict[str, datetime]:
    """Each paper's v1 submission time from an export API feed, keyed by id without version."""
    root = lxml.etree.fromstring(xml)
    published = {}
    for entry in root.iterfind("atom:entry", ATOM_NS):
        paper_id = re.sub(r"v\d+$", "", entry.findtext("atom:id", "", ATOM_NS).rsplit("/abs/", 1)[-1])
        published[paper_id] = datetime.fromisoformat(entry.findtext("atom:published", "", ATOM_NS))
    return published


def first_published(ids: list[str]) -> dict[str, datetime]:
    query = urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": len(ids)})
    return parse_published(cached_get(f"{API}?{query}", "arxiv", spacing=SPACING))


def first_version(paper_id: str) -> tuple[datetime, str] | None:
    """v1's submission time and title, from the export API pinned to v1, or None without a v1."""
    query = urllib.parse.urlencode({"id_list": f"{paper_id}v1", "max_results": 1})
    feed = lxml.etree.fromstring(cached_get(f"{API}?{query}", "arxiv", spacing=SPACING))
    entry = feed.find("atom:entry[atom:published]", ATOM_NS)  # an error entry has no published
    if entry is None:
        return None
    published = datetime.fromisoformat(entry.findtext("atom:published", "", ATOM_NS))
    return published, " ".join(entry.findtext("atom:title", "", ATOM_NS).split())


def ai_disclosure(body: str) -> bool:
    """Whether the paper says an AI assistant helped make it: an AI-use heading, or a sentence
    naming an assistant, a use and something of the paper's (its text, proofs, authors)."""
    if AI_HEADING.search(body) or AUTHORS_USED_AI.search(body):
        return True
    return any(
        AI_TOOL.search(sentence) and AI_VERB.search(sentence) and AI_OBJECT.search(sentence)
        for sentence in re.split(r"(?<=[.!?])\s+", body)
    )


def select(papers: list[Paper], domain: str) -> list[Paper]:
    """The domain's papers in a deterministic, month-spread order: by sha1 of the URL."""
    chosen = [paper for paper in papers if domain_of(paper.category) == domain]
    return sorted(chosen, key=lambda paper: url_hash(paper.url))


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
    if errors > latexml.MAX_ERRORS:
        return f"LaTeXML errors: {errors}"
    if any(" " in author and author in body for author in paper.authors):
        return "author name in body"
    if ai_disclosure(body):
        return "discloses AI assistance"
    if EMAIL.search(body):
        return "email address in body"
    return None


def fetch(url: str) -> Item | str:
    """The document at an abstract URL, https://arxiv.org/abs/<id>v1, or why it can't be one."""
    paper = lookup(url)
    if isinstance(paper, str):
        return paper
    domain = domain_of(paper.category)
    if domain is None:
        return f"primary category {paper.category}: neither math nor science"
    version = first_version(paper.id)
    if version is None:
        return "no v1 in the export API"
    return _item(paper, domain, *version)


def _item(paper: Paper, domain: str, when: datetime, title: str) -> Item | str:
    """The paper's document from its v1 HTML, or why it can't be one."""
    html = cached_get(f"https://arxiv.org/html/{paper.id}v1", "arxiv", spacing=SPACING, missing_ok=True)
    if not html:
        return "no HTML"
    body, errors = latexml.clean(html)
    if (problem := _body_problem(paper, body, errors)) is not None:
        return problem
    return Item(domain, "arxiv", paper.url, when, paper.license, title, body)


def _document(paper: Paper, month: str, published: dict[str, datetime]) -> Item | str:
    """The paper's document if it is one of the month's, or why not. The listing's v1 timestamps rule
    out other months' papers before anything else is downloaded."""
    when = published.get(paper.id)
    if when is None or not in_month(when, month):
        return f"v1 not in month: {when}"
    item = fetch(paper.url)
    if isinstance(item, str):
        return item
    if (reason := check(item, month)) is not None:
        return f"check: {reason}"
    return item


def find_domain(papers: list[Paper], domain: str, month: str, limit: int) -> Iterator[str]:
    """Up to limit URLs of the domain's papers, spread by _full's caps."""
    taken: Counter[str] = Counter()
    rejected: Counter[str] = Counter()
    found = 0
    for batch in itertools.batched(select(papers, domain), 100):
        published = first_published([paper.id for paper in batch])
        for paper in batch:
            if found == limit:
                break
            result = _full(paper, domain, limit, taken) or _document(paper, month, published)
            if isinstance(result, str):
                rejected[result.split(":", maxsplit=1)[0]] += 1
                skip(paper.url, f"{paper.category}: {result}")
                continue
            taken.update([paper.category, f"group:{group_of(paper.category)}"])
            taken.update(f"author:{author}" for author in paper.authors)
            found += 1
            yield result.url
        if found == limit:
            break
    click.echo(f"arxiv: {domain}: {found} papers; skipped {dict(rejected)}", err=True)


def find(month: str, limit: int) -> Iterator[str]:
    """Up to limit papers' URLs per domain, math and science alternating."""
    papers = harvest(month)
    streams = [find_domain(papers, domain, month, limit) for domain in DOMAINS]
    for pair in itertools.zip_longest(*streams):
        yield from (url for url in pair if url is not None)
