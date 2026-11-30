"""Biomedical research articles and clinical case reports first published in the month, open access
under CC BY or CC0, as Markdown from their PMC JATS full text. One domain: biomed.

Candidates come from the Europe PMC search API, limited to established open-access publishers (PLOS,
BMC/SpringerOpen, Frontiers, Wiley's Clinical Case Reports) and to articles Europe PMC links to no
preprint. Off-domain and multidisciplinary journals (PLOS ONE, whose full text here lacks subject tags,
and Nature Communications and Scientific Reports, outside the DOI prefixes) are left out.
Each candidate is then checked again on its own: Crossref must record no preprint, the JATS license
must be CC BY or CC0, the article must not be retracted, and its back matter must not disclose
generative-AI writing. Full text comes from NCBI E-utilities (efetch, db=pmc): Europe PMC's own
fullTextXML endpoint took 30 s an article and then failed with HTTP 500s (2026-11-30).

collect() yields case reports and research articles in a 2:3 mix, at most 2 per journal and 2 per
author, each list ordered by sha1(url), and yields only items that pass check(). Raw downloads are
cached under .cache/europepmc/.
"""

import copy
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime

import lxml.etree
import pypandoc

from blackbox_bpb.collect import CACHE as CACHE_ROOT
from blackbox_bpb.collect import (
    MARKDOWN,
    PANDOC_ARGS,
    Item,
    check,
    http_get,
    in_month,
    month_bounds,
    unescape,
)

DOMAINS = ("biomed",)
CACHE = CACHE_ROOT / "europepmc"
SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
FULL_TEXT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&tool=blackbox-bpb&id={pmc}"
SPACING = 0.4  # seconds between requests: NCBI allows 3 a second without a key
CROSSREF = "https://api.crossref.org/works/{doi}"
DOI_PREFIXES = ("10.1371/", "10.1186/", "10.3389/", "10.1002/ccr3.")
OFF_DOMAIN_JOURNALS = {
    "BMC Med Educ", "BMC Psychol", "Bioresour Bioprocess", "Cogn Res Princ Implic", "Discov Nano",
    "Financ Innov", "Front Artif Intell", "Front Big Data", "Front Chem", "Front Neurorobot",
    "Front Psychol", "Front Res Metr Anal", "Front Robot AI", "Front Sociol", "Front Sports Act Living",
    "Health Justice", "J Cheminform", "PLoS One", "Vis Comput Ind Biomed Art",
}  # fmt: skip
EXCLUDED_TYPES = (
    "review", "meta-analysis", "protocol", "erratum", "correction", "retraction", "editorial",
    "letter", "comment", "news",
)  # fmt: skip
CASE_SHARE = 0.4  # case reports among the documents
PER_JOURNAL = 2
PER_AUTHOR = 2
LICENSES = {
    "creativecommons.org/licenses/by/4.0": "CC-BY-4.0",
    "creativecommons.org/licenses/by/3.0": "CC-BY-3.0",
    "creativecommons.org/licenses/by/2.0": "CC-BY-2.0",
    "creativecommons.org/publicdomain/zero/1.0": "CC0-1.0",
}
MML = "{http://www.w3.org/1998/Math/MathML}"
XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
KEPT_ABSTRACT_TYPES = {None, "", "abstract"}
BACK_SEC_TYPES = {
    "ack", "ref-list", "associated-data", "fn-group", "glossary", "supplementary-material",
    "COI-statement", "data-availability", "ethics-statement", "author-contributions",
    "funding-information", "display-objects", "supplementary-information",
}  # fmt: skip
BACK_TITLES = re.compile(
    r"(references?|bibliography|acknowledge?ments?|funding.*|financial (support|disclosure).*"
    r"|authors?['\u2019]? contributions?|contributions|competing interests?|conflicts? of interests?"
    r"|declaration.*|ethic.*|consent.*|(data|code|materials?) availability.*|availability of .*"
    r"|supporting information|supplementary (materials?|information|data)|associated data"
    r"|abbreviations|publisher['\u2019]?s note|generative ai.*|use of ai.*|footnotes|peer review.*"
    r"|additional information|author information|reporting summary|open access|notes"
    r"|patient perspective|informed consent.*)",
    re.IGNORECASE,
)
ARTICLE_TYPES = {"research-article", "case-report", "case-study", "brief-report"}
AI_TITLE = re.compile(r"generative ai|\bai\b|artificial intelligence|language model", re.IGNORECASE)
AI_USE = re.compile(r"\b(used|use|using|utili[sz]ed|employed|assist\w*|help\w*|generated)\b", re.IGNORECASE)
AI_TOOL = re.compile(
    r"generative ai|artificial intelligence|\bAI\b|ChatGPT|GPT-?\d|large language model|\bLLMs?\b"
    r"|Claude|Gemini|Copilot|DeepSeek|Grammarly|Quillbot",
    re.IGNORECASE,
)
NEGATION = re.compile(r"\b(not|no|none|never|neither|nor)\b|n['\u2019]t\b", re.IGNORECASE)
ALT_TEXT = re.compile(r"alt(ernative)? text", re.IGNORECASE)
UNWRAP = (
    "xref", "ext-link", "uri", "named-content", "styled-content", "email", "abbrev", "target",
    "inline-supplementary-material", "related-article", "sc", "monospace", "underline", "roman",
    "sans-serif", "overline", "chem-struct", "def-head", "term-head",
)  # fmt: skip
DROP = (
    "ref-list", "fn-group", "supplementary-material", "graphic", "inline-graphic", "media",
    "alt-text", "long-desc", "object-id", "fn", "permissions", "attrib", "kwd-group",
)  # fmt: skip

_last_request = [0.0]


def fetch(url: str) -> bytes | None:
    """The body at url, or None on 404; cached on disk (an empty file records a 404)."""
    path = CACHE / hashlib.sha256(url.encode()).hexdigest()
    if not path.exists():
        time.sleep(max(0.0, _last_request[0] + SPACING - time.monotonic()))
        _last_request[0] = time.monotonic()
        try:
            data = http_get(url)
        except urllib.error.HTTPError as error:
            if error.code != 404:  # noqa: PLR2004 -- HTTP Not Found
                raise
            data = b""
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return path.read_bytes() or None


def search_query(month: str) -> str:
    start, end = month_bounds(month)
    last = datetime.fromordinal(end.toordinal() - 1).replace(tzinfo=UTC)
    prefixes = " OR ".join(f"DOI:{prefix}*" for prefix in DOI_PREFIXES)
    return (
        f"FIRST_PDATE:[{start:%Y-%m-%d} TO {last:%Y-%m-%d}] AND OPEN_ACCESS:y AND HAS_FT:y"
        f' AND (LICENSE:"cc by" OR LICENSE:"cc0") AND HAS_PREPRINT:n AND ({prefixes})'
    )


def search(month: str) -> list[dict]:
    """Every search hit for the month, in Europe PMC's lite record format."""
    records, cursor = [], "*"
    while True:
        params = {
            "query": search_query(month),
            "format": "json",
            "resultType": "lite",
            "pageSize": 1000,
            "cursorMark": cursor,
        }
        page = fetch(f"{SEARCH}?{urllib.parse.urlencode(params)}")
        if page is None:
            msg = f"Europe PMC search 404 for {month}"
            raise RuntimeError(msg)
        data = json.loads(page)
        records += data["resultList"]["result"]
        if not data["resultList"]["result"] or data.get("nextCursorMark", cursor) == cursor:
            return records
        cursor = data["nextCursorMark"]


def kind_of(record: dict) -> str | None:
    """ "case", "research", or None for any other article type."""
    types = record.get("pubType", "").lower()
    if any(word in types for word in EXCLUDED_TYPES):
        return None
    if any(word in types for word in ("case-report", "case reports", "case-study")):
        return "case"
    if "research-article" in types:
        return "research"
    return None


def url_of(record: dict) -> str:
    return f"https://doi.org/{record['doi'].lower()}"


def sort_key(record: dict) -> str:
    return hashlib.sha1(url_of(record).encode()).hexdigest()  # noqa: S324 -- an ordering, not security


def eligible(records: list[dict], month: str) -> dict[str, list[dict]]:
    """Candidates by kind, deduplicated by DOI, each list ordered by sha1(url)."""
    by_doi = {}
    for record in records:
        doi = record.get("doi", "").lower()
        published = record.get("firstPublicationDate", "")
        if (
            doi.startswith(DOI_PREFIXES)
            and record.get("pmcid")
            and record.get("journalTitle") not in OFF_DOMAIN_JOURNALS
            and kind_of(record)
            and published
            and in_month(datetime.fromisoformat(published).replace(tzinfo=UTC), month)
        ):
            by_doi.setdefault(doi, record)
    return {
        kind: [record for record in sorted(by_doi.values(), key=sort_key) if kind_of(record) == kind]
        for kind in ("case", "research")
    }


def authors_of(record: dict) -> list[str]:
    return [name.strip().rstrip(".") for name in record.get("authorString", "").split(",") if name.strip()]


def crossref_preprint(doi: str) -> bool:
    """Whether Crossref records a preprint of the article."""
    data = fetch(CROSSREF.format(doi=urllib.parse.quote(doi)))
    if data is None:
        return False
    relation = json.loads(data)["message"].get("relation", {})
    return "has-preprint" in relation or "is-version-of" in relation


def text_of(element: lxml.etree._Element) -> str:
    return " ".join("".join(str(text) for text in element.itertext()).split())


def license_of(root: lxml.etree._Element) -> str | None:
    """The SPDX id of the article's CC BY or CC0 license, or None for any other license."""
    links = [text_of(ref) for ref in root.iter("{http://www.niso.org/schemas/ali/1.0/}license_ref")]
    for license_ in root.iterfind(".//article-meta/permissions/license"):
        links += [license_.get(XLINK_HREF) or ""]
        links += [link.get(XLINK_HREF) or "" for link in license_.iter("ext-link")]
    found = {spdx for link in links for key, spdx in LICENSES.items() if key in link}
    return found.pop() if len(found) == 1 else None


def ai_disclosed(root: lxml.etree._Element) -> bool:
    """Whether a declaration says generative AI helped write the article. Publishers' notes on
    machine-written figure alt text don't count."""
    statements = [
        text_of(part)
        for part in root.iter("sec", "notes", "fn", "ack")
        if AI_TITLE.search(part.findtext("title") or "")
    ]
    statements += [
        text_of(p) for p in root.iter("p") if "during the preparation of this" in text_of(p).lower()
    ]
    for statement in statements:
        for sentence in re.split(r"(?<=[.;])\s+", statement):
            if (
                AI_TOOL.search(sentence)
                and AI_USE.search(sentence)
                and not NEGATION.search(sentence)
                and not ALT_TEXT.search(sentence)
            ):
                return True
    return False


def preprint_linked(root: lxml.etree._Element) -> bool:
    """Whether the JATS links a preprint or records a preprint event."""
    related = {element.get("related-article-type", "") for element in root.iter("related-article")}
    events = {element.get("event-type", "") for element in root.iter("event")}
    return any("preprint" in value.lower() for value in related | events)


def first_published(root: lxml.etree._Element) -> datetime | None:
    """The earliest full publication date in the JATS front matter."""
    dates = []
    for element in root.iterfind(".//article-meta/pub-date"):
        if element.get("pub-type") in {"collection", "ppub"} or element.get("date-type") == "collection":
            continue
        year, month, day = (element.findtext(part, "") for part in ("year", "month", "day"))
        if year.isdigit() and month.isdigit() and day.isdigit():
            dates.append(datetime(int(year), int(month), int(day), tzinfo=UTC))
    return min(dates, default=None)


def tex_of(formula: lxml.etree._Element) -> str | None:
    """A formula's TeX: its tex-math (unwrapped from any LaTeX document) or its MathML alttext."""
    tex = formula.find(".//tex-math")
    if tex is not None:
        source = "".join(str(text) for text in tex.itertext())
        body = re.search(r"\\begin\{document\}(.*)\\end\{document\}", source, re.DOTALL)
        source = body.group(1) if body else source
        source = source.strip().strip("$").strip()
        source = re.sub(r"^\\\[(.*)\\\]$", r"\1", source, flags=re.DOTALL).strip()
        return " ".join(source.split()) or None
    math = formula.find(f".//{MML}math")
    if math is not None and math.get("alttext"):
        return " ".join(math.get("alttext", "").split())
    return None


def replace_formulas(tree: lxml.etree._Element) -> None:
    """Each formula becomes a bare tex-math element that pandoc renders as $...$ or $$...$$;
    a MathML-only formula is left for pandoc to convert."""
    for formula in list(tree.iter("inline-formula", "disp-formula")):
        tex = tex_of(formula)
        if tex is None:
            for child in list(formula):
                if child.tag not in {f"{MML}math", "alternatives"}:
                    formula.remove(child)
            continue
        tail = formula.tail
        formula.clear()
        formula.tail = tail
        lxml.etree.SubElement(formula, "tex-math").text = tex


def caption_paragraph(element: lxml.etree._Element) -> lxml.etree._Element | None:
    """A figure's or table's label and caption as one plain paragraph, or None if it has neither."""
    parts = [element.find("label"), *element.iterfind("caption/title"), *element.iterfind("caption/p")]
    parts = [part for part in parts if part is not None and text_of(part)]
    if not parts:
        return None
    return paragraph_of(parts)


def paragraph_of(parts: list[lxml.etree._Element]) -> lxml.etree._Element:
    """One paragraph holding the inline content of each part, space separated."""
    paragraph = lxml.etree.Element("p")
    for part in parts:
        joint = " " if paragraph.text or len(paragraph) else ""
        if len(paragraph):
            paragraph[-1].tail = (paragraph[-1].tail or "") + joint + (part.text or "")
        else:
            paragraph.text = (paragraph.text or "") + joint + (part.text or "")
        paragraph.extend(list(part))
    return paragraph


def renderable(table: lxml.etree._Element) -> bool:
    """Whether a table fits a pipe table: no merged cells, no block content inside cells."""
    for cell in table.iter("td", "th"):
        if int(cell.get("rowspan") or 1) > 1 or int(cell.get("colspan") or 1) > 1:
            return False
        if any(child.tag in {"p", "list", "table", "disp-formula"} for child in cell):
            return False
    return bool(table.findall(".//tr"))


def replace_floats(tree: lxml.etree._Element) -> None:
    """Figures become their caption; tables become caption, pipe-renderable table, then footnotes.
    A float inside a paragraph moves to just after the paragraph."""
    for element in list(tree.iter("fig", "table-wrap")):
        parent = element.getparent()
        if parent is None:
            continue
        caption = caption_paragraph(element)
        replacement = [] if caption is None else [caption]
        if element.tag == "table-wrap":
            replacement += [table for table in element.iter("table") if renderable(table)]
            notes = [p for p in element.iterfind("table-wrap-foot//p") if text_of(p)]
            replacement += [paragraph_of(notes)] if notes else []
        index = parent.index(element)
        remove(element)
        for new in reversed(replacement):
            if parent.tag == "p":
                parent.addnext(new)
            else:
                parent.insert(index, new)


def back_matter(element: lxml.etree._Element) -> bool:
    if element.tag in {"ref-list", "fn-group", "glossary", "notes", "ack", "def-list", "app-group"}:
        return element.tag != "app-group"
    title_element = element.find("title")
    title = text_of(title_element) if title_element is not None else ""
    return element.get("sec-type") in BACK_SEC_TYPES or bool(title and BACK_TITLES.fullmatch(title))


def article_jats(root: lxml.etree._Element) -> lxml.etree._Element:
    """A minimal JATS article: the abstract as the first section, then the body's sections and any
    appendices, without back matter, references, figures' images or supplementary files."""
    article = lxml.etree.Element("article")
    body = lxml.etree.SubElement(article, "body")
    for abstract in root.iterfind("front/article-meta/abstract"):
        if abstract.get("abstract-type") not in KEPT_ABSTRACT_TYPES:
            continue
        section = lxml.etree.SubElement(body, "sec")
        lxml.etree.SubElement(section, "title").text = "Abstract"
        section.extend(copy.deepcopy(child) for child in abstract if child.tag != "title")
        break
    source = root.find("body")
    children = list(source) if source is not None else []
    children += [app for app in root.iterfind("back/app-group/app")]
    body.extend(copy.deepcopy(child) for child in children if not back_matter(child))
    return article


def remove(element: lxml.etree._Element) -> None:
    """Remove an element, keeping the text that follows it."""
    parent = element.getparent()
    if parent is None:
        return
    previous = element.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + (element.tail or "")
    else:
        parent.text = (parent.text or "") + (element.tail or "")
    parent.remove(element)


def drop_footnote_markers(article: lxml.etree._Element) -> None:
    """Footnote cross-references go, with any superscript left empty by their going."""
    for xref in list(article.iter("xref")):
        if xref.get("ref-type") in {"fn", "table-fn"}:
            parent = xref.getparent()
            remove(xref)
            if parent is not None and parent.tag == "sup" and not text_of(parent):
                remove(parent)


def clean(article: lxml.etree._Element) -> None:
    lxml.etree.strip_elements(article, lxml.etree.ProcessingInstruction, lxml.etree.Comment, with_tail=False)
    for section in list(article.iter("sec")):
        parent = section.getparent()
        if parent is not None and back_matter(section):
            parent.remove(section)
    replace_formulas(article)
    replace_floats(article)
    drop_footnote_markers(article)
    lxml.etree.strip_elements(article, *DROP, with_tail=False)
    lxml.etree.strip_tags(article, *UNWRAP)
    for element in article.iter():
        if element.tag != "tex-math":
            for name in list(element.attrib):
                if name not in {"list-type", "content-type", "sec-type"}:
                    del element.attrib[name]
    for label in list(article.iter("label")):
        parent = label.getparent()
        if parent is not None and parent.tag in {"sec", "app", "list-item"}:
            parent.remove(label)


def display_math_apart(markdown: str) -> str:
    """Display math on lines of its own: pandoc writes a formula inside a paragraph in place."""
    return re.sub(r"[ \t]*((?<!\\)\$\$.+?(?<!\\)\$\$)[ \t]*", r"\n\n\1\n\n", markdown, flags=re.DOTALL)


def to_markdown(article: lxml.etree._Element) -> str:
    markdown = pypandoc.convert_text(
        lxml.etree.tostring(article, encoding="unicode"),
        MARKDOWN,
        format="jats",
        extra_args=[*PANDOC_ARGS, "--shift-heading-level-by=1"],
    )
    return display_math_apart(unescape(markdown))


def retracted(root: lxml.etree._Element) -> bool:
    return any(
        meta.findtext("meta-name") == "is-retracted" and meta.findtext("meta-value") == "yes"
        for meta in root.iter("custom-meta")
    )


def rejection(root: lxml.etree._Element) -> str | None:
    """Why the article's JATS rules it out, or None."""
    reasons = [
        (root.get("article-type") not in ARTICLE_TYPES, f"article type {root.get('article-type')}"),
        (retracted(root), "retracted"),
        (preprint_linked(root), "preprint linked in JATS"),
        (license_of(root) is None, "license not CC BY or CC0"),
        (ai_disclosed(root), "generative AI disclosed"),
    ]
    return next((reason for failed, reason in reasons if failed), None)


def item_of(record: dict, xml: bytes) -> Item | str:
    """The record's Item, or why it can't be one."""
    root = lxml.etree.fromstring(xml)
    root = root if root.tag == "article" else root.find("article")
    if root is None:
        return "no article in full text"
    reason = rejection(root)
    license_ = license_of(root)
    if reason is not None or license_ is None:
        return reason or "license not CC BY or CC0"
    title = root.find(".//article-meta/title-group/article-title")
    published = first_published(root) or datetime.fromisoformat(record["firstPublicationDate"]).replace(
        tzinfo=UTC
    )
    article = article_jats(root)
    clean(article)
    return Item(
        domain="biomed",
        source="europepmc",
        url=url_of(record),
        published=published,
        license=license_,
        title=text_of(title) if title is not None else record["title"].rstrip("."),
        body=to_markdown(article),
    )


def candidate(record: dict, month: str) -> Item | str:
    """The record's Item if it passes every check, or why not."""
    if crossref_preprint(record["doi"]):
        return "preprint in Crossref"
    xml = fetch(FULL_TEXT.format(pmc=record["pmcid"].removeprefix("PMC")))
    if xml is None:
        return "no full text"
    outcome = item_of(record, xml)
    if isinstance(outcome, str):
        return outcome
    return check(outcome, month) or outcome


def collect(month: str, limit: int) -> Iterator[Item]:
    kinds = eligible(search(month), month)
    journals: Counter[str] = Counter()
    authors: Counter[str] = Counter()
    yielded: Counter[str] = Counter()
    while sum(yielded.values()) < limit and any(kinds.values()):
        want_case = yielded["case"] < round((yielded.total() + 1) * CASE_SHARE)
        kind = "case" if (want_case and kinds["case"]) or not kinds["research"] else "research"
        record = kinds[kind].pop(0)
        names = authors_of(record)
        if journals[record["journalTitle"]] >= PER_JOURNAL or any(
            authors[name] >= PER_AUTHOR for name in names
        ):
            continue
        outcome = candidate(record, month)
        if isinstance(outcome, str):
            print(f"europepmc skip {url_of(record)}: {outcome}", file=sys.stderr)
            continue
        journals[record["journalTitle"]] += 1
        authors.update(names)
        yielded[kind] += 1
        yield outcome
