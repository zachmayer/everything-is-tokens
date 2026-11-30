"""Humanities and social-science research and review articles for the social domain, first published
in the month under CC BY, CC BY-SA or CC0, from structured full text (never PDF):

- Europe PMC JATS (fullTextXML) for the journals in JOURNALS, each with a fixed discipline, and for
  PLOS ONE articles that the PLOS search API files mostly under Social sciences or Humanities; their
  discipline is the PLOS subject most of those terms fall under.
- arXiv HTML (LaTeXML) for papers whose primary category is econ.*, listed by OAI-PMH; v1 must be
  dated in the month and no journal reference recorded. Math becomes its TeX alttext.
- Humanities and Social Sciences Communications (HSSC) pages on nature.com, listed by Crossref; the
  page's subject tags give the discipline. Accelerated Article Previews (PDF only) are skipped.

Skipped: articles Europe PMC links to a preprint, non-research types (editorials, comments, book
reviews, corrections), and articles whose statements declare generative-AI use. Kept: title,
abstract, body sections, appendices, tables, figure captions as text, and prose footnotes as a final
"Notes" section. Dropped: authors, references, and the funding, ethics, data and contribution
statements.

Candidates are ordered by sha1(url) and yielded under caps: 10 per discipline, 10 per journal (the
megajournals here publish one issue per month or year, so the journal stands in for the issue), and
2 per author. Raw downloads are cached under CACHE; listings are always refetched.
"""

import copy
import hashlib
import html
import json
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
from email.utils import parsedate_to_datetime
from http import HTTPStatus

import lxml.etree
import lxml.html
import pypandoc

from blackbox_bpb.collect import CACHE as CACHE_ROOT
from blackbox_bpb.collect import USER_AGENT, Item, check, html_to_markdown, http_get, in_month, month_bounds

SOURCE = "social"
DOMAIN = "social"
DOMAINS = (DOMAIN,)
CACHE = CACHE_ROOT / "social"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
PLOS = "https://api.plos.org/search"
CROSSREF = "https://api.crossref.org/journals"
HSSC_ISSN = "2662-9992"
HSSC = "Humanit Soc Sci Commun"
ARXIV_OAI = "https://oaipmh.arxiv.org/oai"
ARXIV_SPACING = 3.0  # seconds between arXiv requests, as arXiv asks
ARXIV_NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "a": "http://arxiv.org/OAI/arXivRaw/"}
ARXIV_DROPPED = {
    "ltx_authors", "ltx_dates", "ltx_bibliography", "ltx_acknowledgements", "ltx_keywords",
    "ltx_classification", "ltx_ERROR", "ltx_page_navbar", "ltx_TOC", "ltx_note_mark", "ltx_tag_note",
    "ltx_pubnotes",
}  # fmt: skip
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

BOILERPLATE = re.compile(
    r"(?i)^\W*(acknowledg|funding|financial|data (and code )?availab|availability|code availab|ethic"
    r"|author(s'|\u2019s|s\u2019)? contribution|contributions|credit author|conflicts? of interest|competing"
    r"|declaration|disclosure|generative ai|use of (generative )?ai|ai (use|statement)|publisher"
    r"|supplementa|supporting information|references|bibliography|associated data|abbreviations"
    r"|consent|open (science|practices)|pre-?registration|transparency|trial registration"
    r"|materials availab|inline recommendations|author information|additional information"
    r"|rights and permissions|about this article|change history|notes$|key ?words|jel)"
)
DROPPED_SEC_TYPES = {
    "ack", "ref-list", "associated-data", "supplementary-material", "supplementary-materials",
    "data-availability", "data-availability-statement", "COI-statement", "funding-information",
    "author-contributions", "ethics-statement", "fn-group",
}  # fmt: skip
BODY_TAGS = {"sec", "app-group", "app", "p", "disp-quote", "list"}
DROPPED_JATS = ("graphic", "inline-graphic", "media", "alt-text", "supplementary-material", "object-id")
AI_USE = re.compile(
    r"(?i)generative ai|chatgpt|large language model|\bllms?\b|\bgpt\b|gpt-\d|claude|gemini|copilot"
    r"|deepseek|grammarly|quillbot|ai[- ]assisted|ai(-based)? tools?|artificial intelligence"
)
STATEMENT = re.compile(  # titles of the statements that disclose AI use
    r"(?i)acknowledg|declaration|generative|\bai\b|artificial intelligence|contribution|disclosure|ethic"
    r"|competing|conflict"
)
NO_AI_USE = re.compile(r"(?i)\b(was|were) not used|did not use|no (generative )?ai\b|not use any")
MIN_NOTE_WORDS = 5
BULLETS = {"\u2022", "\u2219", "\u2013", "-", "\u2217", "*"}  # itemize labels, dropped
XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
HSSC_DROPPED_CLASSES = (
    "c-article-section__figure-link",
    "c-article-equation__number",
    "c-article-table-footer",
)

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
        key=lambda c: hashlib.sha1(c.url.encode()).hexdigest(),  # noqa: S324 -- ordering, not security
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
            print(f"skip {candidate.url}: {parsed}", file=sys.stderr)
            continue
        item, discipline = parsed
        if disciplines[discipline] >= PER_DISCIPLINE or check(item, month) is not None:
            continue
        disciplines[discipline] += 1
        journals[candidate.journal] += 1
        authors.update(candidate.authors)
        yielded += 1
        print(f"take {discipline} | {candidate.journal} | {item.title}", file=sys.stderr)
        yield item


def parse(candidate: Candidate) -> tuple[Item, str] | str:
    """The item and its discipline, or why the candidate is skipped."""
    if candidate.kind == "arxiv":
        raw = arxiv_get(candidate.fetch_url)
        if raw is None:
            return "no arXiv HTML"
        parsed, discipline = parse_arxiv(raw, candidate.license), candidate.discipline
    elif candidate.kind == "jats":
        parsed, discipline = parse_jats(cached_get(candidate.fetch_url)), candidate.discipline
    else:
        parsed, discipline = parse_hssc(cached_get(candidate.fetch_url))
    if isinstance(parsed, str):
        return parsed
    title, body, license_ = parsed
    item = Item(
        domain=DOMAIN,
        source=SOURCE,
        url=candidate.url,
        published=candidate.published,
        license=license_,
        title=title or candidate.title,
        body=body,
    )
    return item, discipline


def cached_get(url: str) -> bytes:
    path = CACHE / hashlib.sha256(url.encode()).hexdigest()
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(http_get(url))
    return path.read_bytes()


def day(text: str) -> datetime:
    """Midnight UTC of a date written YYYY-MM-DD or YYYY/MM/DD."""
    return datetime.strptime(text.replace("/", "-"), "%Y-%m-%d").replace(tzinfo=UTC)


def month_days(month: str) -> tuple[str, str]:
    """The first and last day of the month, as YYYY-MM-DD."""
    start, end = month_bounds(month)
    return f"{start:%Y-%m-%d}", f"{end - timedelta(days=1):%Y-%m-%d}"


def author_key(family: str, given: str) -> str:
    return f"{family} {given[:1]}".strip().lower()


def cc_license(url: str) -> str:
    """The SPDX id of a CC BY, CC BY-SA or CC0 license URL, or ""."""
    if match := re.search(r"creativecommons\.org/licenses/(by|by-sa)/(\d\.\d)", url):
        return f"CC-{match[1].upper()}-{match[2]}"
    if "creativecommons.org/publicdomain/zero/1.0" in url:
        return "CC0-1.0"
    return ""


def markdown(html_text: str) -> str:
    """html_to_markdown, without the empty raw-HTML comment pandoc puts between math and a digit, and
    without the [TABLE] placeholder it writes for a table pipe tables can't hold."""
    text = html_to_markdown(html_text).replace("`<!-- -->`{=html}", "")
    return re.sub(r"^\[TABLE\]\n", "", text, flags=re.MULTILINE)


def declares_ai(statements: str) -> bool:
    return bool(AI_USE.search(statements)) and not NO_AI_USE.search(statements)


def remove(element: Element) -> None:
    """Remove element, keeping its tail text."""
    parent = element.getparent()
    if parent is None:
        return
    if element.tail:
        previous = element.getprevious()
        if previous is not None:
            previous.tail = (previous.tail or "") + element.tail
        else:
            parent.text = (parent.text or "") + element.tail
    parent.remove(element)


def text_of(element: Element) -> str:
    return " ".join("".join(map(str, element.itertext())).split())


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
        page = json.loads(
            http_get(f"{EPMC}/search?{urllib.parse.urlencode({**params, 'cursorMark': cursor})}")
        )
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
    meta = article.find("front/article-meta")
    if meta is None:
        return "no article-meta"
    license_ = jats_license(meta)
    if not license_:
        return "no CC BY, CC BY-SA or CC0 license in the XML"
    title = meta.find("title-group/article-title")
    sections = [s for part in ("body", "back") if (p := article.find(part)) is not None for s in p]
    statements = [text_of(s) for s in sections if STATEMENT.search(sec_title(s))] + [
        text_of(a) for a in article.iter("ack")
    ]
    if declares_ai(" ".join(statements)):
        return "declares generative-AI use"
    out = lxml.etree.Element("article")
    body = lxml.etree.SubElement(out, "body")
    for abstract in meta.findall("abstract"):
        if abstract.get("abstract-type") is None:
            body.extend(abstract_blocks(abstract))
    body.extend(copy.deepcopy(s) for s in sections if s.tag in BODY_TAGS and not is_boilerplate(s))
    if (notes := jats_notes(article)) is not None:
        body.append(notes)
    clean_jats(out)
    converted = pypandoc.convert_text(
        lxml.etree.tostring(out, encoding="unicode"),
        "html",
        format="jats",
        extra_args=["--math-method=mathml", "--shift-heading-level-by=1", "--quiet"],
    )
    return (text_of(title) if title is not None else ""), markdown(converted), license_


def jats_license(meta: Element) -> str:
    for element in meta.iterfind(".//permissions//*"):
        for value in (element.get(XLINK_HREF, ""), element.text or ""):
            if license_ := cc_license(value):
                return license_
    return ""


def is_boilerplate(section: Element) -> bool:
    if section.tag == "ack" or section.get("sec-type") in DROPPED_SEC_TYPES:
        return True
    return section.tag == "sec" and bool(BOILERPLATE.match(sec_title(section)))


def sec_title(section: Element) -> str:
    title = section.find("title")
    return text_of(title) if title is not None else ""


def abstract_blocks(abstract: Element) -> list[Element]:
    """The abstract's paragraphs; a structured abstract's headings run into its paragraphs in bold."""
    blocks = []
    for child in abstract:
        if child.tag == "sec" and is_boilerplate(child):
            continue
        if child.tag == "sec":
            paragraphs = [copy.deepcopy(p) for p in child.findall("p")]
            heading = child.find("title")
            if heading is not None and paragraphs:
                bold = lxml.etree.Element("bold")
                bold.text = text_of(heading).rstrip(":. ") + "."
                bold.tail = " " + (paragraphs[0].text or "")
                paragraphs[0].text = None
                paragraphs[0].insert(0, bold)
            blocks += paragraphs
        elif child.tag in {"p", "list", "disp-quote"}:
            blocks.append(copy.deepcopy(child))
    return [b for b in blocks if not re.match(r"(?i)(key ?words|jel)\b", text_of(b))]


def jats_notes(article: Element) -> Element | None:
    """A "Notes" section of the numbered footnotes outside tables, or None if none is prose."""
    outside = {"table-wrap", "table-wrap-foot", "author-notes"}
    notes = [
        fn
        for fn in article.iter("fn")
        if fn.find("label") is not None
        and not any(a.tag in outside for a in fn.iterancestors())
        and len(text_of(fn).split()) > MIN_NOTE_WORDS
    ]
    if not notes:
        return None
    section = lxml.etree.Element("sec")
    lxml.etree.SubElement(section, "title").text = "Notes"
    listing = lxml.etree.SubElement(section, "list", {"list-type": "order"})
    for fn in notes:
        lxml.etree.SubElement(listing, "list-item").extend(copy.deepcopy(p) for p in fn.findall("p"))
    return section


def clean_jats(tree: Element) -> None:
    """Drop graphics, footnote markers and equation labels; figures and tables become their caption
    as a paragraph, then the table and its footnotes."""
    for element in list(tree.iter(*DROPPED_JATS)):
        remove(element)
    for xref in list(tree.iter("xref")):
        if xref.get("ref-type") == "fn":
            remove(xref)
    for sup in list(tree.iter("sup")):
        if len(sup) == 0 and not (sup.text or "").strip():
            remove(sup)
    for label in [label for formula in tree.iter("disp-formula") for label in formula.findall("label")]:
        remove(label)
    for wrapper in list(tree.iter("fig", "table-wrap")):
        flatten(wrapper)


def flatten(wrapper: Element) -> None:
    """Replace a fig or table-wrap by its caption paragraph, its table and the table's footnotes."""
    blocks = [caption_paragraph(wrapper)]
    for table in wrapper.iter("table"):
        bare = lxml.etree.Element("table-wrap")  # pandoc reads a table only inside a table-wrap
        bare.append(copy.deepcopy(table))
        blocks.append(bare)
    blocks += [copy.deepcopy(p) for foot in wrapper.iter("table-wrap-foot") for p in foot.iter("p")]
    if wrapper.tail and wrapper.tail.strip():
        tail = lxml.etree.Element("p")
        tail.text = wrapper.tail
        blocks.append(tail)
    parent = wrapper.getparent()
    if parent is None:
        return
    index = parent.index(wrapper)
    parent.remove(wrapper)
    for offset, block in enumerate(b for b in blocks if b is not None):
        block.tail = None
        parent.insert(index + offset, block)


def caption_paragraph(wrapper: Element) -> Element | None:
    """The label and caption as one paragraph, inline markup kept."""
    label = (wrapper.findtext("label") or "").strip()
    caption = wrapper.find("caption")
    blocks = list(caption) if caption is not None else []
    if not label and not blocks:
        return None
    paragraph = lxml.etree.Element("p")
    paragraph.text = label
    for block in blocks:
        span = copy.deepcopy(block)
        span.tag = "styled-content"
        span.tail = None
        if len(paragraph):
            paragraph[-1].tail = " "
        elif paragraph.text:
            paragraph.text += ". " if not paragraph.text.endswith((".", ":")) else " "
        paragraph.append(span)
    return paragraph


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
    licenses = [
        cc_license(a.get("href", "")) for a in page.iter("a") if "creativecommons.org" in a.get("href", "")
    ]
    license_ = next((x for x in licenses if x), "")
    if not license_:
        return "no CC BY license on the page", ""
    subjects = [m.get("content", "") for m in page.iterfind(".//meta[@name='dc.subject']")]
    named = [DISCIPLINES[s] for s in DISCIPLINES if s in subjects]
    discipline = named[0] if named else (subjects or ["humanities"])[0].lower()
    sections = [s for s in page.iter("section") if s.get("data-title")]
    statements = " ".join(text_of(s) for s in sections if STATEMENT.search(s.get("data-title", "")))
    if declares_ai(statements):
        return "declares generative-AI use", discipline
    parts = []
    for section in sections:
        title = section.get("data-title", "")
        content = next(
            (d for d in section.iter("div") if d.get("class") == "c-article-section__content"), None
        )
        if content is None or (BOILERPLATE.match(title) and title != "Notes"):
            continue
        clean_hssc(content)
        if title == "Notes":
            notes = [inner_html(li) for li in content.iter("li") if len(text_of(li).split()) > MIN_NOTE_WORDS]
            parts += (
                ["<h2>Notes</h2><ol>" + "".join(f"<li>{n}</li>" for n in notes) + "</ol>"] if notes else []
            )
        else:
            parts.append(
                ("" if title == "Abstract" else f"<h2>{html.escape(title)}</h2>") + inner_html(content)
            )
    body = markdown("<div>" + "".join(parts) + "</div>")
    return (meta(page, "dc.title"), body, license_), discipline


def meta(page: HtmlElement, name: str) -> str:
    element = page.find(f".//meta[@name='{name}']")
    return element.get("content", "").strip() if element is not None else ""


def inner_html(element: HtmlElement) -> str:
    return html.escape(element.text or "") + "".join(
        lxml.html.tostring(child, encoding="unicode") for child in element
    )


def has_class(element: HtmlElement, name: str) -> bool:
    return name in (element.get("class") or "").split()


def clean_hssc(content: HtmlElement) -> None:
    """Footnote markers, figure links and equation numbers out; figures and linked tables become
    their caption as a paragraph; MathJax TeX becomes $math$."""
    for anchor in [a for a in content.iter("a") if a.get("data-track-action") == "footnote anchor"]:
        parent = anchor.getparent()
        alone = parent is not None and parent.tag == "sup" and text_of(parent) == text_of(anchor)
        remove(parent if alone and parent is not None else anchor)
    for junk in [
        e for e in content.iter() if e.tag == "button" or any(has_class(e, c) for c in HSSC_DROPPED_CLASSES)
    ]:
        remove(junk)
    captioned = [
        e
        for e in content.iter()
        if e.tag == "figure" or (has_class(e, "c-article-table") and next(e.iter("table"), None) is None)
    ]
    for figure in captioned:
        paragraph = lxml.html.Element("p")
        paragraph.text = " ".join(text_of(figure).split())
        paragraph.tail = figure.tail
        if (parent := figure.getparent()) is not None:
            parent.replace(figure, paragraph)
    for span in [s for s in content.iter("span") if has_class(s, "mathjax-tex")]:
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
    params = {
        "verb": "ListRecords",
        "metadataPrefix": "arXivRaw",
        "set": "econ",
        "from": month_days(month)[0],
    }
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
        if not (license_ and primary.startswith("econ.") and v1) or record.findtext(
            "a:journal-ref", None, ARXIV_NS
        ):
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


def arxiv_get(url: str) -> bytes | None:
    """The page at url, or None on 404; cached on disk (an empty file records a 404)."""
    path = CACHE / hashlib.sha256(url.encode()).hexdigest()
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        time.sleep(ARXIV_SPACING)
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310 -- https constant
        try:
            with urllib.request.urlopen(request, timeout=120) as response:  # noqa: S310 -- https constant
                path.write_bytes(response.read())
        except urllib.error.HTTPError as error:
            if error.code != HTTPStatus.NOT_FOUND:
                raise
            path.write_bytes(b"")
    return path.read_bytes() or None


def classes(element: Element) -> set[str]:
    return set((element.get("class") or "").split())


def replace_with(
    element: Element, tag: str, text: str, after: tuple[Element, ...] | list[Element] = ()
) -> None:
    """Replace element by a new tag holding only text, then the elements after, keeping element's tail."""
    parent = element.getparent()
    if parent is None:
        return
    new = lxml.html.Element(tag)
    new.text = text
    index = parent.index(element)
    blocks = [new, *after]
    for block in after:
        block.tail = None
    blocks[-1].tail = element.tail
    parent.remove(element)
    for offset, block in enumerate(blocks):
        parent.insert(index + offset, block)


def promote_header(table: Element) -> None:
    """Put a LaTeXML table's first row in a thead with th cells, so pandoc keeps it as the header."""
    if table.find("thead") is not None:
        return
    rows = [row for part in [table, *table.findall("tbody")] for row in part if row.tag == "tr"]
    while rows and not text_of(rows[0]):  # a rule drawn as an empty row
        rows.pop(0)
    if not rows:
        return
    for child in list(table):
        if child.tag in {"tr", "tbody"}:
            table.remove(child)
    head = lxml.html.Element("thead")
    body = lxml.html.Element("tbody")
    for cell in rows[0]:
        cell.tag = "th"
    head.append(rows[0])
    body.extend(rows[1:])
    table.append(head)
    table.append(body)


def parse_arxiv(raw: bytes, license_: str) -> tuple[str, str, str] | str:
    """(title, Markdown body, license) of a LaTeXML arXiv page, or why it is skipped."""
    page = lxml.html.document_fromstring(raw.decode("utf-8"))
    article = next((e for e in page.iter("article") if "ltx_document" in classes(e)), None)
    if article is None:
        return "no LaTeXML article"
    acknowledgements = [text_of(e) for e in article.iter() if "ltx_acknowledgements" in classes(e)]
    if declares_ai(" ".join(acknowledgements)):
        return "declares generative-AI use"
    heading = next((e for e in article.iter("h1") if "ltx_title_document" in classes(e)), None)
    title = text_of(heading) if heading is not None else ""
    dropped = [e for e in article.iter() if classes(e) & ARXIV_DROPPED or e is heading]
    dropped += [e for e in article.iter("h6") if "ltx_title_abstract" in classes(e)]
    dropped += [
        p for p in article if "ltx_para" in classes(p) and re.match(r"(?i)\s*(jel|key ?words)", text_of(p))
    ]
    for element in dropped:
        remove(element)
    notes = arxiv_notes(article)
    rewrite_latexml(article)
    body = markdown(lxml.html.tostring(article, encoding="unicode") + notes)
    return title, body, license_


def rewrite_latexml(article: Element) -> None:
    """Math as TeX, equation arrays as display math, nested tables as text, enumeration labels inline,
    figures as their caption, and no ids (pandoc would keep them as attributes)."""
    for table in [e for e in article.iter("table") if classes(e) & {"ltx_equation", "ltx_equationgroup"}]:
        replace_with(table, "p", " ".join(f"$${tex}$$" for tex in map(math_tex, table.iter("math")) if tex))
    for math in list(article.iter("math")):
        tex = math_tex(math)
        replace_with(
            math, "span", (f"$${tex}$$" if math.get("display") == "block" else f"${tex}$") if tex else ""
        )
    tabulars = [t for t in article.iter("table") if "ltx_tabular" in classes(t)]
    for table in tabulars:
        if any(a.tag in {"td", "th"} for a in table.iterancestors()):
            replace_with(table, "span", text_of(table))
    for table in [t for t in tabulars if t.getparent() is not None]:
        promote_header(table)
    for tag in [e for e in article.iter("span") if "ltx_tag_item" in classes(e)]:
        label = text_of(tag)
        item = next(tag.iterancestors("li"), None)
        paragraph = next(item.iter("p"), None) if item is not None else None
        if paragraph is not None and label not in BULLETS:
            paragraph.text = f"{label} {paragraph.text or ''}"
        remove(tag)
    for figure in list(article.iter("figure")):
        caption = next(figure.iter("figcaption"), None)
        tables = [t for t in figure.iter("table") if "ltx_tabular" in classes(t)]
        replace_with(figure, "p", text_of(caption) if caption is not None else "", tables)
    for element in article.iter():
        element.attrib.pop("id", None)


def math_tex(math: Element) -> str:
    return re.sub(r"^\\displaystyle\s*", "", (math.get("alttext") or "").strip())


def arxiv_notes(article: Element) -> str:
    """Take the footnotes out of the text; return the prose ones as a "Notes" section in HTML."""
    notes = []
    for note in [e for e in article.iter() if {"ltx_note", "ltx_role_footnote"} <= classes(e)]:
        content = next((e for e in note.iter() if "ltx_note_content" in classes(e)), None)
        if content is not None and len(text_of(content).split()) > MIN_NOTE_WORDS:
            notes.append(lxml.html.tostring(content, encoding="unicode", with_tail=False))
        remove(note)
    if not notes:
        return ""
    return "<h2>Notes</h2><ol>" + "".join(f"<li>{n}</li>" for n in notes) + "</ol>"
