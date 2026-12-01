"""Humanities and social-science research and review articles for the social domain, first published
in the month under CC BY, CC BY-SA or CC0, from structured full text (never PDF):

- Europe PMC JATS (fullTextXML) for the journals in JOURNALS, each with a fixed discipline, and for
  PLOS ONE articles that the PLOS search API files mostly under Social sciences or Humanities; their
  discipline is the PLOS subject most of those terms fall under.
- arXiv HTML (LaTeXML) for papers whose primary category is econ.*, listed by OAI-PMH; v1 must be
  dated in the month and no journal reference recorded. The title is v1's, from arXiv's export API.
- Humanities and Social Sciences Communications (HSSC) pages on nature.com, listed by Crossref; the
  page's subject tags give the discipline. Accelerated Article Previews (PDF only) are skipped.

Skipped: articles Europe PMC links to a preprint, non-research types (editorials, comments, book
reviews, corrections), arXiv papers with LaTeXML errors, articles whose statements declare
generative-AI use, and arXiv papers that disclose AI help as the arxiv source's screen reads them.
JATS and arXiv HTML are converted by the jats and latexml modules;
HSSC pages keep the same parts: title, abstract, body sections, appendices, acknowledgements, tables,
figure captions as text, and footnotes as a final "Notes" section. Dropped: authors, references,
and the funding, ethics, data and contribution statements.

find() lists the month's candidates from those services, orders them by sha1(url) and takes them under
caps: 10 per discipline, 10 per journal (the megajournals here publish one issue per month or year, so
the journal stands in for the issue), and 2 per author. fetch(url) takes the URL find() lists (the DOI,
https://europepmc.org/article/PMC/<pmcid> for an article without one, or https://arxiv.org/abs/<id>v1)
and reads that article's own record from the same service; find() takes each candidate through the
same path, so a listed URL makes the document find() checked. Raw downloads and single-article records
are cached under outputs/cache/social/; listings are always refetched.
"""

import html
import json
import re
import time
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime

import click
import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    cc_license,
    check,
    classes,
    html_to_markdown,
    http_get,
    in_month,
    jats,
    latexml,
    month_bounds,
    month_days,
    notes_html,
    remove,
    skip,
    text_of,
    url_hash,
)
from everything_is_tokens.collect.sources.arxiv import ai_disclosure, first_version

SOURCE = "social"
DOMAIN = "social"
DOMAINS = (DOMAIN,)
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
PLOS = "https://api.plos.org/search"
PLOS_SPACING = 7.0  # PLOS allows 10 requests a minute
PLOS_ONE_DOI = "10.1371/journal.pone."
CROSSREF = "https://api.crossref.org/journals"
HSSC_ISSN = "2662-9992"
HSSC_DOI = "10.1057/s41599-"
HSSC = "Humanit Soc Sci Commun"
HSSC_FIELDS = "DOI,title,license,published-online,author"
ARXIV_OAI = "https://oaipmh.arxiv.org/oai"
ARXIV_SPACING = 3.0  # seconds between arXiv requests, as arXiv asks
ARXIV_NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "a": "http://arxiv.org/OAI/arXivRaw/"}
PER_DISCIPLINE = 10
PER_JOURNAL = 10
PER_AUTHOR = 2

JOURNALS = {  # Europe PMC journal abbreviation: discipline ("" = from PLOS subjects)
    "Front Psychol": "psychology",
    "Open Mind (Camb)": "psychology",
    "BMC Psychol": "psychology",
    "Psychon Bull Rev": "psychology",
    "Psychol Res": "psychology",
    "Cogn Sci": "psychology",
    "Cogn Res Princ Implic": "psychology",
    "Br J Health Psychol": "psychology",
    "Aust J Psychol": "psychology",
    "Front Sociol": "sociology",
    "Sociol Health Illn": "sociology",
    "Can Rev Sociol": "sociology",
    "Soc Indic Res": "sociology",
    "Cult Med Psychiatry": "anthropology",
    "Hist Philos Life Sci": "history",
    "Jew Cult Hist": "history",
    "Philos Technol": "philosophy",
    "Ethics Hum Res": "philosophy",
    "PLoS One": "",
}
# PLOS subject-path segments and HSSC subject tags that name a discipline, most specific first.
DISCIPLINES = {
    "Education": "education",
    "Linguistics": "linguistics",
    "Language and linguistics": "linguistics",
    "Philosophy": "philosophy",
    "History": "history",
    "Law and legal sciences": "law",
    "Law": "law",
    "Criminology": "law",
    "Anthropology": "anthropology",
    "Archaeology": "anthropology",
    "Political science": "political science",
    "Politics and international relations": "political science",
    "Economics": "economics",
    "Psychology": "psychology",
    "Sociology": "sociology",
    "Religion": "religion",
    "Literature": "literature",
    "Cultural and media studies": "media studies",
    "Human geography": "geography",
    "Geography": "geography",
}
RESEARCH_TYPES = {"research-article", "review-article"}
HSSC_TYPES = {"Article", "Review Article"}
PLOS_NEUTRAL = ("/People and places/", "/Research and analysis methods/")
PLOS_MIN_SHARE = 0.3  # share of a paper's specific PLOS terms under Social sciences or Humanities

AI_USE = re.compile(
    r"(?i)generative ai|chatgpt|large language model|\bllms?\b|\bgpt\b|gpt-\d|claude|gemini|copilot"
    r"|deepseek|grammarly|quillbot|ai[- ]assisted|ai(-based)? tools?|artificial intelligence"
)
STATEMENT = re.compile(  # titles of the statements that disclose AI use
    r"(?i)acknowledg|declaration|generative|\bai\b|artificial intelligence|contribution|disclosure|ethic"
    r"|competing|conflict"
)
NO_AI_USE = re.compile(r"(?i)\b(was|were) not used|did not use|no (generative )?ai\b|not use any")
HSSC_DROPPED_CLASSES = {
    "c-article-section__figure-link",
    "c-article-equation__number",
    "c-article-table-footer",
    "u-hide-print",  # the "Full size table" link under a linked table's caption
}

type Element = lxml.etree._Element
type HtmlElement = lxml.html.HtmlElement


@dataclass(frozen=True)
class Candidate:
    url: str  # canonical article URL, ordered by sha1
    fetch_url: str
    kind: str  # "jats", "hssc" or "arxiv"
    published: datetime
    title: str
    journal: str
    discipline: str  # "" when only the fetched page says
    authors: tuple[str, ...]
    license: str = ""  # "" when the full text says


def find(month: str, limit: int) -> Iterator[str]:
    """Up to limit article URLs: the month's candidates in sha1(url) order under the caps, each one whose
    document passes check()."""
    candidates = sorted(
        epmc_candidates(month) + hssc_candidates(month) + arxiv_candidates(month),
        key=lambda c: url_hash(c.url),
    )
    disciplines, journals, authors = Counter(), Counter(), Counter()
    found = 0
    for candidate in candidates:
        if found == limit:
            return
        if journals[candidate.journal] >= PER_JOURNAL or disciplines[candidate.discipline] >= PER_DISCIPLINE:
            continue
        if any(authors[author] >= PER_AUTHOR for author in candidate.authors):
            continue
        parsed = document(candidate.url)
        if isinstance(parsed, str):
            skip(candidate.url, parsed)
            continue
        item, discipline = parsed
        if disciplines[discipline] >= PER_DISCIPLINE or check(item, month) is not None:
            continue
        disciplines[discipline] += 1
        journals[candidate.journal] += 1
        authors.update(candidate.authors)
        found += 1
        click.echo(f"take {discipline} | {candidate.journal} | {item.title}", err=True)
        yield item.url


def fetch(url: str) -> Item | str:
    """The document at an article URL, or why it can't be one."""
    parsed = document(url)
    return parsed if isinstance(parsed, str) else parsed[0]


def document(url: str) -> tuple[Item, str] | str:
    """The document at an article URL and its discipline, or why it can't be one."""
    candidate = lookup(url)
    return candidate if isinstance(candidate, str) else parse(candidate)


def lookup(url: str) -> Candidate | str:
    """The candidate at an article URL, from its own record in the service that lists it, or why there
    is none."""
    if match := re.fullmatch(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v1)?", url):
        return arxiv_lookup(match[1])
    if match := re.fullmatch(r"https://doi\.org/(10\..+)", url):
        doi = match[1]
        return hssc_lookup(doi) if doi.lower().startswith(HSSC_DOI) else epmc_lookup(f'DOI:"{doi}"')
    if match := re.fullmatch(r"https://europepmc\.org/article/PMC/(PMC\d+)", url):
        return epmc_lookup(f"PMCID:{match[1]}")
    return "not a DOI, Europe PMC article or arXiv abstract URL"


def parse(candidate: Candidate) -> tuple[Item, str] | str:
    """The item and its discipline, or why the candidate is skipped."""
    if candidate.kind == "arxiv":
        raw = cached_get(candidate.fetch_url, SOURCE, spacing=ARXIV_SPACING, missing_ok=True)
        if not raw:
            return "no arXiv HTML"
        parsed, discipline = parse_arxiv(raw, candidate.license), candidate.discipline
    elif candidate.kind == "jats":
        parsed, discipline = parse_jats(cached_get(candidate.fetch_url, SOURCE)), candidate.discipline
    else:
        parsed, discipline = parse_hssc(cached_get(candidate.fetch_url, SOURCE))
    if isinstance(parsed, str):
        return parsed
    title, body, license_ = parsed
    item = Item(DOMAIN, SOURCE, candidate.url, candidate.published, license_, title or candidate.title, body)
    return item, discipline


def day(text: str) -> datetime:
    """Midnight UTC of a date written YYYY-MM-DD or YYYY/MM/DD."""
    return datetime.strptime(text.replace("/", "-"), "%Y-%m-%d").replace(tzinfo=UTC)


def author_key(family: str, given: str) -> str:
    return f"{family} {given[:1]}".strip().lower()


def declares_ai(statements: str) -> bool:
    return bool(AI_USE.search(statements)) and not NO_AI_USE.search(statements)


# Europe PMC and PLOS


def epmc_query(scope: str) -> str:
    """Europe PMC's query for open, CC-licensed full text in JOURNALS with no preprint linked, within
    scope: the month's dates, or one article's DOI or PMCID."""
    journals = " OR ".join(f'JOURNAL:"{name}"' for name in JOURNALS)
    return (
        f"{scope} AND OPEN_ACCESS:y AND HAS_FT:y AND "
        f'(LICENSE:"cc by" OR LICENSE:"cc by-sa" OR LICENSE:"cc0") AND ({journals}) NOT HAS_PREPRINT:y'
    )


def epmc_candidates(month: str) -> list[Candidate]:
    first, last = month_days(month)
    plos = plos_disciplines(month)
    records = epmc_search(epmc_query(f"FIRST_PDATE:[{first} TO {last}]"))
    return [c for record in records if isinstance(c := epmc_candidate(record, plos), Candidate)]


def epmc_lookup(scope: str) -> Candidate | str:
    """The candidate for one article (scope: its DOI or PMCID), from its Europe PMC record."""
    params = {"query": epmc_query(scope), "format": "json", "resultType": "core"}
    records = json.loads(cached_get(f"{EPMC}/search?{urllib.parse.urlencode(params)}", SOURCE))
    if not (results := records["resultList"]["result"]):
        return "Europe PMC has no open, CC-licensed full text of it in JOURNALS without a preprint"
    doi = results[0].get("doi", "")
    return epmc_candidate(results[0], plos_lookup(doi) if doi.lower().startswith(PLOS_ONE_DOI) else {})


def epmc_candidate(record: dict, plos: dict[str, str]) -> Candidate | str:
    """The candidate a Europe PMC record makes, or why it makes none. plos maps lowercased PLOS ONE DOIs
    to their discipline."""
    journal = record.get("journalInfo", {}).get("journal", {}).get("medlineAbbreviation", "")
    discipline = JOURNALS.get(journal) or plos.get(record.get("doi", "").lower(), "")
    types = set(record.get("pubTypeList", {}).get("pubType", []))
    if journal not in JOURNALS:
        return f"journal {journal!r} is not in JOURNALS"
    if not discipline:
        return "PLOS ONE files it mostly outside Social sciences and Humanities"
    if not types & RESEARCH_TYPES or "pmcid" not in record:
        return f"not a research article with PMC full text: {sorted(types)}"
    authors = record.get("authorList", {}).get("author", [])
    doi = record.get("doi")
    return Candidate(
        url=f"https://doi.org/{doi}" if doi else f"https://europepmc.org/article/PMC/{record['pmcid']}",
        fetch_url=f"{EPMC}/{record['pmcid']}/fullTextXML",
        kind="jats",
        published=day(record["firstPublicationDate"]),
        title=record.get("title", "").rstrip("."),
        journal=journal,
        discipline=discipline,
        authors=tuple(
            author_key(a["lastName"], a.get("firstName") or a.get("initials", ""))
            for a in authors
            if a.get("lastName")
        ),
    )


def epmc_search(query: str) -> Iterator[dict]:
    cursor = "*"
    while True:
        params = {"query": query, "format": "json", "pageSize": 1000, "resultType": "core"}
        url = f"{EPMC}/search?{urllib.parse.urlencode({**params, 'cursorMark': cursor})}"
        page = json.loads(http_get(url))
        results = page["resultList"]["result"]
        yield from results
        if not results or page.get("nextCursorMark", cursor) == cursor:
            return
        cursor = page["nextCursorMark"]


def plos_query(scope: str) -> str:
    """The PLOS search query for PLOS ONE research articles under Social sciences or Humanities, within
    scope: the month's publication dates, or one article's DOI."""
    return (
        f"{scope} "
        'AND journal_key:PLoSONE AND doc_type:full AND article_type:"Research Article" '
        'AND (subject_level_1:"Social sciences" OR subject_level_1:"Humanities")'
    )


def plos_disciplines(month: str) -> dict[str, str]:
    """Lowercased DOI: discipline, for PLOS ONE research articles filed mostly under social sciences."""
    start, end = month_bounds(month)
    query = plos_query(f"publication_date:[{start:%Y-%m-%dT%H:%M:%SZ} TO {end:%Y-%m-%dT%H:%M:%SZ}}}")
    disciplines, offset = {}, 0
    while True:
        params = {"q": query, "fl": "id,subject", "rows": 1000, "start": offset, "wt": "json"}
        response = json.loads(http_get(f"{PLOS}?{urllib.parse.urlencode(params)}"))["response"]
        disciplines |= plos_docs_disciplines(response["docs"])
        offset += 1000
        if offset >= response["numFound"]:
            return disciplines
        time.sleep(PLOS_SPACING)


def plos_lookup(doi: str) -> dict[str, str]:
    """plos_disciplines for one PLOS ONE article: its lowercased DOI and discipline, or nothing."""
    params = {"q": plos_query(f'id:"{doi}"'), "fl": "id,subject", "wt": "json"}
    raw = cached_get(f"{PLOS}?{urllib.parse.urlencode(params)}", SOURCE, spacing=PLOS_SPACING)
    return plos_docs_disciplines(json.loads(raw)["response"]["docs"])


def plos_docs_disciplines(docs: list[dict]) -> dict[str, str]:
    """Lowercased DOI: discipline, for the PLOS search results that have one."""
    disciplines = {doc["id"].lower(): plos_discipline(doc.get("subject", [])) for doc in docs}
    return {doi: discipline for doi, discipline in disciplines.items() if discipline}


def plos_discipline(subjects: list[str]) -> str:
    """The discipline most of a paper's social-science and humanities terms fall under, or "" when
    those are under PLOS_MIN_SHARE of its subject-specific terms."""
    specific = [s for s in subjects if not s.startswith(PLOS_NEUTRAL)]
    social = [s for s in specific if s.startswith(("/Social sciences/", "/Humanities/"))]
    if not social or len(social) < PLOS_MIN_SHARE * len(specific):
        return ""
    votes = Counter()
    for path in social:
        if named := [DISCIPLINES[segment] for segment in path.split("/") if segment in DISCIPLINES]:
            votes[named[-1]] += 1
    return votes.most_common(1)[0][0] if votes else ""


def parse_jats(raw: bytes) -> tuple[str, str, str] | str:
    """(title, Markdown body, license) of a JATS article, or why it is skipped."""
    article = lxml.etree.fromstring(raw)
    license_ = jats.license_of(article)
    if license_ is None:
        return "no CC BY, CC BY-SA or CC0 license in the XML"
    sections = [s for part in ("body", "back") if (p := article.find(part)) is not None for s in p]
    statements = [text_of(s) for s in sections if STATEMENT.search(sec_title(s))] + [
        text_of(a) for a in article.iter("ack")
    ]
    if declares_ai(" ".join(statements)):
        return "declares generative-AI use"
    return jats.title_of(article), jats.markdown(article), license_


def sec_title(section: Element) -> str:
    title = section.find("title")
    return text_of(title) if title is not None else ""


# Humanities and Social Sciences Communications


def hssc_candidates(month: str) -> list[Candidate]:
    """The month's HSSC candidates. Whether Europe PMC links one to a preprint is left to hssc_lookup,
    which find() calls for each."""
    first, last = month_days(month)
    params = {
        "filter": f"from-online-pub-date:{first},until-online-pub-date:{last},type:journal-article",
        "rows": 1000,
        "select": HSSC_FIELDS,
    }
    works = json.loads(http_get(f"{CROSSREF}/{HSSC_ISSN}/works?{urllib.parse.urlencode(params)}"))
    return [c for work in works["message"]["items"] if isinstance(c := hssc_candidate(work), Candidate)]


def hssc_lookup(doi: str) -> Candidate | str:
    """The candidate for one HSSC article, from its Crossref record, or why there is none."""
    params = {"filter": f"doi:{doi},type:journal-article", "select": HSSC_FIELDS}
    works = json.loads(cached_get(f"{CROSSREF}/{HSSC_ISSN}/works?{urllib.parse.urlencode(params)}", SOURCE))
    if not (items := works["message"]["items"]):
        return "not an HSSC journal article in Crossref"
    candidate = hssc_candidate(items[0])
    if isinstance(candidate, Candidate) and epmc_preprinted(items[0]["DOI"]):
        return "Europe PMC links it to a preprint"
    return candidate


def hssc_candidate(work: dict) -> Candidate | str:
    """The candidate a Crossref HSSC record makes, or why it makes none."""
    if not any(cc_license(x["URL"]) for x in work.get("license", [])):
        return "no CC BY, CC BY-SA or CC0 license in Crossref"
    return Candidate(
        url=f"https://doi.org/{work['DOI']}",
        fetch_url=f"https://www.nature.com/articles/{work['DOI'].split('/', 1)[1]}",
        kind="hssc",
        published=day("-".join(f"{n:02d}" for n in work["published-online"]["date-parts"][0])),
        title=work["title"][0],
        journal=HSSC,
        discipline="",
        authors=tuple(
            author_key(a["family"], a.get("given", "")) for a in work.get("author", []) if a.get("family")
        ),
    )


def epmc_preprinted(doi: str) -> bool:
    """Whether Europe PMC links the article with this DOI to a preprint."""
    params = {"query": f'(DOI:"{doi}") AND HAS_PREPRINT:y', "format": "json", "resultType": "core"}
    records = json.loads(cached_get(f"{EPMC}/search?{urllib.parse.urlencode(params)}", SOURCE))
    return any(r.get("doi", "").lower() == doi.lower() for r in records["resultList"]["result"])


def parse_hssc(raw: bytes) -> tuple[tuple[str, str, str] | str, str]:
    """((title, Markdown body, license) or why it is skipped, discipline) of a nature.com HSSC page."""
    text = raw.decode("utf-8")
    if not re.search(r'"articleInPress":"?false', text):
        return "Accelerated Article Preview: PDF only", ""
    page = lxml.html.document_fromstring(text)
    article_type = meta(page, "citation_article_type")
    if article_type not in HSSC_TYPES:
        return f"article type {article_type!r}", ""
    license_ = next(filter(None, (cc_license(a.get("href", "")) for a in page.iter("a"))), "")
    if not license_:
        return "no CC BY license on the page", ""
    subjects = [m.get("content", "") for m in page.iterfind(".//meta[@name='dc.subject']")]
    named = [DISCIPLINES[s] for s in DISCIPLINES if s in subjects]
    discipline = named[0] if named else (subjects or ["humanities"])[0].lower()
    sections = [s for s in page.iter("section") if s.get("data-title")]
    statements = " ".join(text_of(s) for s in sections if STATEMENT.search(s.get("data-title", "")))
    if declares_ai(statements):
        return "declares generative-AI use", discipline
    parts: list[str] = []
    notes: list[str] = []
    for section in sections:
        title = section.get("data-title", "")
        content = next(
            (d for d in section.iter("div") if d.get("class") == "c-article-section__content"), None
        )
        if content is None or (jats.DECLARATION_TITLES.fullmatch(title.rstrip(" .:")) and title != "Notes"):
            continue
        clean_hssc(content)
        if title == "Notes":  # last, as the other sources' notes are
            notes = [inner_html(li) for li in content.iter("li") if text_of(li)]
        else:
            parts.append(f"<h2>{html.escape(title)}</h2>" + inner_html(content))
    body = html_to_markdown("<div>" + "".join(parts) + notes_html(notes) + "</div>")
    return (meta(page, "dc.title"), body, license_), discipline


def meta(page: HtmlElement, name: str) -> str:
    element = page.find(f".//meta[@name='{name}']")
    return element.get("content", "").strip() if element is not None else ""


def inner_html(element: HtmlElement) -> str:
    return html.escape(element.text or "") + "".join(
        lxml.html.tostring(child, encoding="unicode") for child in element
    )


def clean_hssc(content: HtmlElement) -> None:
    """Footnote markers, figure and table links and equation numbers out; figures and linked tables
    become their caption as a paragraph; MathJax TeX becomes $math$."""
    for anchor in [a for a in content.iter("a") if a.get("data-track-action") == "footnote anchor"]:
        parent = anchor.getparent()
        alone = parent is not None and parent.tag == "sup" and text_of(parent) == text_of(anchor)
        remove(parent if alone and parent is not None else anchor)
    for junk in [e for e in content.iter() if e.tag == "button" or classes(e) & HSSC_DROPPED_CLASSES]:
        remove(junk)
    captioned = [
        e
        for e in content.iter()
        if e.tag == "figure" or ("c-article-table" in classes(e) and next(e.iter("table"), None) is None)
    ]
    for figure in captioned:
        paragraph = lxml.html.Element("p")
        paragraph.text = text_of(figure)
        paragraph.tail = figure.tail
        if (parent := figure.getparent()) is not None:
            parent.replace(figure, paragraph)
    for span in [s for s in content.iter("span") if "mathjax-tex" in classes(s)]:
        tex = text_of(span)
        if tex.startswith("\\(") and tex.endswith("\\)"):
            tex = f"${tex[2:-2].strip()}$"
        replacement = lxml.html.Element("span")
        replacement.text = tex
        replacement.tail = span.tail
        if (parent := span.getparent()) is not None:
            parent.replace(span, replacement)


# arXiv economics


def arxiv_candidates(month: str) -> list[Candidate]:
    first, _ = month_days(month)
    params = {"verb": "ListRecords", "metadataPrefix": "arXivRaw", "set": "econ", "from": first}
    url = f"{ARXIV_OAI}?{urllib.parse.urlencode(params)}"
    candidates = []
    while url:
        root = lxml.etree.fromstring(http_get(url))
        candidates += arxiv_records(root, month)
        token = root.findtext(".//oai:resumptionToken", "", ARXIV_NS)
        url = f"{ARXIV_OAI}?verb=ListRecords&resumptionToken={token}" if token else ""
        time.sleep(ARXIV_SPACING)
    return candidates


def arxiv_records(root: Element, month: str) -> list[Candidate]:
    """The month's candidates among OAI-PMH arXivRaw records: v1 in the month, and arxiv_candidate's rules."""
    candidates = [arxiv_candidate(record) for record in root.iterfind(".//a:arXivRaw", ARXIV_NS)]
    return [c for c in candidates if isinstance(c, Candidate) and in_month(c.published, month)]


def arxiv_lookup(paper: str) -> Candidate | str:
    """The candidate for one arXiv paper, from its OAI-PMH arXivRaw record, titled as v1 was: the record
    carries the latest version's title."""
    params = {"verb": "GetRecord", "metadataPrefix": "arXivRaw", "identifier": f"oai:arXiv.org:{paper}"}
    xml = cached_get(f"{ARXIV_OAI}?{urllib.parse.urlencode(params)}", SOURCE, spacing=ARXIV_SPACING)
    record = lxml.etree.fromstring(xml).find(".//a:arXivRaw", ARXIV_NS)
    candidate = "no arXiv record" if record is None else arxiv_candidate(record)
    if isinstance(candidate, str):
        return candidate
    version = first_version(paper)
    return "no v1 in arXiv's export API" if version is None else replace(candidate, title=version[1])


def arxiv_candidate(record: Element) -> Candidate | str:
    """The candidate an arXivRaw record makes: econ primary, open license, a v1 date and no journal
    reference; or why it makes none."""
    paper = record.findtext("a:id", "", ARXIV_NS)
    license_ = cc_license(record.findtext("a:license", "", ARXIV_NS))
    primary = (record.findtext("a:categories", "", ARXIV_NS).split() or [""])[0]
    v1 = record.findtext("a:version[@version='v1']/a:date", "", ARXIV_NS)
    if not primary.startswith("econ."):
        return f"primary category {primary!r} is not econ"
    if not license_:
        return "no CC BY, CC BY-SA or CC0 license"
    if not v1:
        return "no v1 date"
    if record.findtext("a:journal-ref", None, ARXIV_NS):
        return "journal reference: published before"
    names = re.split(r",\s*|\s+and\s+", " ".join(record.findtext("a:authors", "", ARXIV_NS).split()))
    return Candidate(
        url=f"https://arxiv.org/abs/{paper}v1",
        fetch_url=f"https://arxiv.org/html/{paper}v1",
        kind="arxiv",
        published=parsedate_to_datetime(v1).astimezone(UTC),
        title=" ".join(record.findtext("a:title", "", ARXIV_NS).split()),
        journal=f"arXiv {primary}",
        discipline="economics",
        authors=tuple(author_key(n.split()[-1], n) for n in names if n.split()),
        license=license_,
    )


def parse_arxiv(raw: bytes, license_: str) -> tuple[str, str, str] | str:
    """("", Markdown body, license) of a LaTeXML arXiv page, or why it is skipped: its acknowledgements
    declare generative-AI use, or its text discloses AI help as the arxiv source's screen reads it. The
    title is left to the export API's, whose TeX reads better than the page's rendered heading."""
    page = lxml.html.document_fromstring(raw.decode("utf-8"))
    acknowledgements = [text_of(e) for e in page.iter() if "ltx_acknowledgements" in classes(e)]
    body, errors = latexml.clean(raw)
    if declares_ai(" ".join(acknowledgements)) or ai_disclosure(body):
        return "declares generative-AI use"
    if errors > latexml.MAX_ERRORS:
        return f"LaTeXML errors: {errors}"
    return "", body, license_
