"""Humanities and social-science research and review articles for the social domain, first published
in the month under CC BY, CC BY-SA or CC0, from structured full text (never PDF):

- Europe PMC JATS (fullTextXML) for the journals in JOURNALS, each with a fixed discipline, and for
  PLOS ONE articles that the PLOS search API files mostly under Social sciences or Humanities; their
  discipline is the PLOS subject most of those terms fall under.
- arXiv HTML (LaTeXML) for papers whose primary category is econ.*, listed by OAI-PMH; v1 must be
  dated in the month and no journal reference recorded. The listing gives the title.
- Humanities and Social Sciences Communications (HSSC) pages on nature.com, listed by Crossref; the
  page's subject tags give the discipline. Accelerated Article Previews (PDF only) are skipped.

Skipped: articles Europe PMC links to a preprint, non-research types (editorials, comments, book
reviews, corrections), arXiv papers with LaTeXML errors, and articles whose statements declare
generative-AI use. JATS and arXiv HTML are converted by the jats and latexml modules;
HSSC pages keep the same parts: title, abstract, body sections, appendices, acknowledgements, tables,
figure captions as text, and footnotes as a final "Notes" section. Dropped: authors, references,
and the funding, ethics, data and contribution statements.

Candidates are ordered by sha1(url) and yielded under caps: 10 per discipline, 10 per journal (the
megajournals here publish one issue per month or year, so the journal stands in for the issue), and
2 per author. Raw downloads are cached under outputs/cache/social/; listings are always refetched.
"""

import html
import json
import re
import time
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime

import click
import lxml.etree
import lxml.html

from everything_is_tokens import jats, latexml
from everything_is_tokens.collect import (
    Item,
    cached_get,
    cc_license,
    check,
    classes,
    html_to_markdown,
    http_get,
    in_month,
    month_bounds,
    month_days,
    notes_html,
    remove,
    skip,
    text_of,
    url_hash,
)

SOURCE = "social"
DOMAIN = "social"
DOMAINS = (DOMAIN,)
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
PLOS = "https://api.plos.org/search"
CROSSREF = "https://api.crossref.org/journals"
HSSC_ISSN = "2662-9992"
HSSC = "Humanit Soc Sci Commun"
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


def collect(month: str, limit: int) -> Iterator[Item]:
    candidates = sorted(
        epmc_candidates(month) + hssc_candidates(month) + arxiv_candidates(month),
        key=lambda c: url_hash(c.url),
    )
    disciplines, journals, authors = Counter(), Counter(), Counter()
    yielded = 0
    for candidate in candidates:
        if yielded == limit:
            return
        if journals[candidate.journal] >= PER_JOURNAL or disciplines[candidate.discipline] >= PER_DISCIPLINE:
            continue
        if any(authors[author] >= PER_AUTHOR for author in candidate.authors):
            continue
        parsed = parse(candidate)
        if isinstance(parsed, str):
            skip(candidate.url, parsed)
            continue
        item, discipline = parsed
        if disciplines[discipline] >= PER_DISCIPLINE or check(item, month) is not None:
            continue
        disciplines[discipline] += 1
        journals[candidate.journal] += 1
        authors.update(candidate.authors)
        yielded += 1
        click.echo(f"take {discipline} | {candidate.journal} | {item.title}", err=True)
        yield item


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


def epmc_candidates(month: str) -> list[Candidate]:
    first, last = month_days(month)
    journals = " OR ".join(f'JOURNAL:"{name}"' for name in JOURNALS)
    query = (
        f"FIRST_PDATE:[{first} TO {last}] AND OPEN_ACCESS:y AND HAS_FT:y AND "
        f'(LICENSE:"cc by" OR LICENSE:"cc by-sa" OR LICENSE:"cc0") AND ({journals}) NOT HAS_PREPRINT:y'
    )
    plos = plos_disciplines(month)
    candidates = []
    for record in epmc_search(query):
        journal = record.get("journalInfo", {}).get("journal", {}).get("medlineAbbreviation", "")
        discipline = JOURNALS.get(journal) or plos.get(record.get("doi", "").lower(), "")
        types = set(record.get("pubTypeList", {}).get("pubType", []))
        if journal not in JOURNALS or not discipline or not types & RESEARCH_TYPES or "pmcid" not in record:
            continue
        authors = record.get("authorList", {}).get("author", [])
        doi = record.get("doi")
        candidates.append(
            Candidate(
                url=f"https://doi.org/{doi}"
                if doi
                else f"https://europepmc.org/article/PMC/{record['pmcid']}",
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
        )
    return candidates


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


def plos_disciplines(month: str) -> dict[str, str]:
    """Lowercased DOI: discipline, for PLOS ONE research articles filed mostly under social sciences."""
    start, end = month_bounds(month)
    query = (
        f"publication_date:[{start:%Y-%m-%dT%H:%M:%SZ} TO {end:%Y-%m-%dT%H:%M:%SZ}}} "
        'AND journal_key:PLoSONE AND doc_type:full AND article_type:"Research Article" '
        'AND (subject_level_1:"Social sciences" OR subject_level_1:"Humanities")'
    )
    disciplines, offset = {}, 0
    while True:
        params = {"q": query, "fl": "id,subject", "rows": 1000, "start": offset, "wt": "json"}
        response = json.loads(http_get(f"{PLOS}?{urllib.parse.urlencode(params)}"))["response"]
        for doc in response["docs"]:
            if discipline := plos_discipline(doc.get("subject", [])):
                disciplines[doc["id"].lower()] = discipline
        offset += 1000
        if offset >= response["numFound"]:
            return disciplines
        time.sleep(7)  # PLOS allows 10 requests a minute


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
    first, last = month_days(month)
    params = {
        "filter": f"from-online-pub-date:{first},until-online-pub-date:{last},type:journal-article",
        "rows": 1000,
        "select": "DOI,title,license,published-online,author",
    }
    works = json.loads(http_get(f"{CROSSREF}/{HSSC_ISSN}/works?{urllib.parse.urlencode(params)}"))
    items = [w for w in works["message"]["items"] if any(cc_license(x["URL"]) for x in w.get("license", []))]
    preprinted = epmc_preprinted([w["DOI"] for w in items])
    return [
        Candidate(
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
        for work in items
        if work["DOI"].lower() not in preprinted
    ]


def epmc_preprinted(dois: list[str]) -> set[str]:
    """The lowercased DOIs among dois that Europe PMC links to a preprint."""
    found = set()
    for start in range(0, len(dois), 50):
        batch = " OR ".join(f'DOI:"{doi}"' for doi in dois[start : start + 50])
        found |= {r["doi"].lower() for r in epmc_search(f"({batch}) AND HAS_PREPRINT:y") if "doi" in r}
    return found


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
    """Footnote markers, figure links and equation numbers out; figures and linked tables become
    their caption as a paragraph; MathJax TeX becomes $math$."""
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
    """Candidates among OAI-PMH arXivRaw records: econ primary, open license, v1 in the month, and
    no journal reference."""
    candidates = []
    for record in root.iterfind(".//a:arXivRaw", ARXIV_NS):
        paper = record.findtext("a:id", "", ARXIV_NS)
        license_ = cc_license(record.findtext("a:license", "", ARXIV_NS))
        primary = (record.findtext("a:categories", "", ARXIV_NS).split() or [""])[0]
        v1 = record.findtext("a:version[@version='v1']/a:date", "", ARXIV_NS)
        journal_ref = record.findtext("a:journal-ref", None, ARXIV_NS)
        if not (license_ and primary.startswith("econ.") and v1) or journal_ref:
            continue
        published = parsedate_to_datetime(v1).astimezone(UTC)
        if not in_month(published, month):
            continue
        names = re.split(r",\s*|\s+and\s+", " ".join(record.findtext("a:authors", "", ARXIV_NS).split()))
        candidates.append(
            Candidate(
                url=f"https://arxiv.org/abs/{paper}v1",
                fetch_url=f"https://arxiv.org/html/{paper}v1",
                kind="arxiv",
                published=published,
                title=" ".join(record.findtext("a:title", "", ARXIV_NS).split()),
                journal=f"arXiv {primary}",
                discipline="economics",
                authors=tuple(author_key(n.split()[-1], n) for n in names if n.split()),
                license=license_,
            )
        )
    return candidates


def parse_arxiv(raw: bytes, license_: str) -> tuple[str, str, str] | str:
    """("", Markdown body, license) of a LaTeXML arXiv page, or why it is skipped. The title is left
    to the listing's, whose TeX reads better than the page's rendered heading."""
    page = lxml.html.document_fromstring(raw.decode("utf-8"))
    acknowledgements = [text_of(e) for e in page.iter() if "ltx_acknowledgements" in classes(e)]
    if declares_ai(" ".join(acknowledgements)):
        return "declares generative-AI use"
    body, errors = latexml.clean(raw)
    if errors > latexml.MAX_ERRORS:
        return f"LaTeXML errors: {errors}"
    return "", body, license_
