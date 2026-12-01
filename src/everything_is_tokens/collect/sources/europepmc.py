"""Biomedical research articles and clinical case reports first published in the month, open access
under CC BY or CC0, as Markdown from their PMC JATS full text (jats.py). One domain: biomed.

Candidates come from the Europe PMC search API, limited to established open-access publishers (PLOS,
BMC/SpringerOpen, Frontiers, Wiley's Clinical Case Reports) and to articles Europe PMC links to no
preprint. Off-domain and multidisciplinary journals (PLOS ONE, whose full text here lacks subject tags,
and Nature Communications and Scientific Reports, outside the DOI prefixes) are left out.
fetch() takes an article's https://doi.org/ URL, finds its record with a Europe PMC search for the
DOI, and checks the article again on its own: Crossref must record no preprint, the JATS license
must be CC BY or CC0, the article must not be retracted, and its back matter must not disclose
generative-AI writing. Full text comes from NCBI E-utilities (efetch, db=pmc): Europe PMC's own
fullTextXML endpoint took 30 s an article and then failed with HTTP 500s (2026-11-30).

find() lists case reports and research articles in a 2:3 mix, at most 2 per journal and 2 per
author, each list ordered by sha1(url), and lists only articles whose fetch() passes check(). Raw
downloads are cached under outputs/cache/europepmc/.
"""

import json
import re
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime

import lxml.etree

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    in_month,
    jats,
    month_days,
    skip,
    text_of,
    url_hash,
)

DOMAINS = ("biomed",)
DOI_URL = "https://doi.org/"
SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
FULL_TEXT = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&tool=everything-is-tokens&id={pmc}"
)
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
ARTICLE_TYPES = {"research-article", "case-report", "case-study", "brief-report"}
AI_TITLE = re.compile(r"generative ai|\bai\b|artificial intelligence|language model", re.IGNORECASE)
AI_USE = re.compile(
    r"\b(used|use|using|utili[sz]ed|employed|assist\w*|help\w*|generated|asked|fed|prompted)\b", re.IGNORECASE
)
AI_TOOL = re.compile(
    r"generative ai|artificial intelligence|\bAI\b|ChatGPT|GPT-?\d|large language model|\bLLMs?\b"
    r"|Claude|Gemini|Copilot|DeepSeek|Grammarly|Quillbot",
    re.IGNORECASE,
)
# Assistants an acknowledgement names without an AI heading. Narrow on purpose: an acknowledgement
# also thanks people named Claude and telescopes named Gemini.
NAMED_TOOL = re.compile(
    r"ChatGPT|GPT-?\d|OpenAI|Anthropic|Copilot|DeepSeek|Grammarly|Quill[Bb]ot"
    r"|\bClaude (?:AI|\d|Sonnet|Opus|Haiku)|Google Gemini|\bGemini (?:AI|\d|Pro|Flash|Ultra)"
)
NEGATION = re.compile(r"\b(not|no|none|never|neither|nor)\b|n['\u2019]t\b", re.IGNORECASE)
ALT_TEXT = re.compile(r"alt(ernative)? text", re.IGNORECASE)


def search(month: str) -> list[dict]:
    """Every search hit for the month, in Europe PMC's lite record format."""
    first, last = month_days(month)
    prefixes = " OR ".join(f"DOI:{prefix}*" for prefix in DOI_PREFIXES)
    query = (
        f"FIRST_PDATE:[{first} TO {last}] AND OPEN_ACCESS:y AND HAS_FT:y"
        f' AND (LICENSE:"cc by" OR LICENSE:"cc0") AND HAS_PREPRINT:n AND ({prefixes})'
    )
    records, cursor = [], "*"
    while True:
        params = {
            "query": query,
            "format": "json",
            "resultType": "lite",
            "pageSize": 1000,
            "cursorMark": cursor,
        }
        url = f"{SEARCH}?{urllib.parse.urlencode(params)}"
        data = json.loads(cached_get(url, "europepmc", spacing=SPACING))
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
    return f"{DOI_URL}{record['doi'].lower()}"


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
    ordered = sorted(by_doi.values(), key=lambda record: url_hash(url_of(record)))
    return {kind: [record for record in ordered if kind_of(record) == kind] for kind in ("case", "research")}


def authors_of(record: dict) -> list[str]:
    return [name.strip().rstrip(".") for name in record.get("authorString", "").split(",") if name.strip()]


def crossref_preprint(doi: str) -> bool:
    """Whether Crossref records a preprint of the article."""
    url = CROSSREF.format(doi=urllib.parse.quote(doi))
    data = cached_get(url, "europepmc", spacing=SPACING, missing_ok=True)
    if not data:
        return False
    relation = json.loads(data)["message"].get("relation", {})
    return "has-preprint" in relation or "is-version-of" in relation


def ai_disclosed(root: lxml.etree._Element) -> bool:
    """Whether a declaration, or an acknowledgement naming an AI assistant, says AI helped write the
    article. Publishers' notes on machine-written figure alt text don't count."""
    statements = [
        text_of(part)
        for part in root.iter("sec", "notes", "fn", "ack")
        if AI_TITLE.search(part.findtext("title") or "")
    ]
    statements += [
        text_of(p) for p in root.iter("p") if "during the preparation of this" in text_of(p).lower()
    ]
    acknowledgements = [text_of(ack) for ack in root.iter("ack")]
    return any(discloses(statement, AI_TOOL) for statement in statements) or any(
        discloses(ack, NAMED_TOOL) for ack in acknowledgements
    )


def discloses(statement: str, tools: re.Pattern[str]) -> bool:
    """Whether a sentence of the statement names one of the tools as used, and isn't a negation or a
    note on machine-written alt text."""
    return any(
        tools.search(sentence)
        and AI_USE.search(sentence)
        and not NEGATION.search(sentence)
        and not ALT_TEXT.search(sentence)
        for sentence in re.split(r"(?<=[.;])\s+", statement)
    )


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


def retracted(root: lxml.etree._Element) -> bool:
    return any(
        meta.findtext("meta-name") == "is-retracted" and meta.findtext("meta-value") == "yes"
        for meta in root.iter("custom-meta")
    )


def license_of(root: lxml.etree._Element) -> str | None:
    """The article's CC BY or CC0 license, or None: CC BY-SA is left out, as the search leaves it out."""
    license_ = jats.license_of(root)
    return None if license_ is None or license_.startswith("CC-BY-SA") else license_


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
    title = jats.title_of(root) or record["title"].rstrip(".")
    listed = datetime.fromisoformat(record["firstPublicationDate"]).replace(tzinfo=UTC)
    published = first_published(root) or listed
    return Item("biomed", "europepmc", url_of(record), published, license_, title, jats.markdown(root))


def record_of(doi: str) -> dict | None:
    """Europe PMC's lite record of the article with this DOI and a PMC copy, or None."""
    params = {"query": f'DOI:"{doi}"', "format": "json", "resultType": "lite"}
    data = json.loads(cached_get(f"{SEARCH}?{urllib.parse.urlencode(params)}", "europepmc", spacing=SPACING))
    return next((record for record in data["resultList"]["result"] if record.get("pmcid")), None)


def fetch(url: str) -> Item | str:
    """The article at an https://doi.org/ URL, or why it can't be a document."""
    if not url.startswith(DOI_URL):
        return f"not a {DOI_URL} URL"
    record = record_of(url.removeprefix(DOI_URL))
    if record is None:
        return "no Europe PMC record with a PMC copy"
    if crossref_preprint(record["doi"]):
        return "preprint in Crossref"
    full_text = FULL_TEXT.format(pmc=record["pmcid"].removeprefix("PMC"))
    xml = cached_get(full_text, "europepmc", spacing=SPACING, missing_ok=True)
    if not xml:
        return "no full text"
    return item_of(record, xml)


def find(month: str, limit: int) -> Iterator[str]:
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
        url = url_of(record)
        item = fetch(url)
        if (reason := item if isinstance(item, str) else check(item, month)) is not None:
            skip(url, reason)
            continue
        journals[record["journalTitle"]] += 1
        authors.update(names)
        yielded[kind] += 1
        yield url
