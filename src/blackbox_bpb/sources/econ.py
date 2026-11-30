"""Economics, central banking and public finance analysis for the finance domain, all US federal
public domain.

- Federal Reserve Board: speeches (feeds/speeches.xml), FEDS Notes (feeds/feds_notes.xml) and FOMC
  minutes released in the month (found through feeds/press_all.xml). FEDS and IFDP working papers
  are PDF-only, so they are skipped.
- Congressional Research Service: new reports (a single version, first dated in the month) on
  economic, fiscal and agricultural topics, chosen by title or by CRS's "Economic Policy" topic
  (unless also "Foreign Affairs"), from EveryCRSReport's mirror; congress.gov refuses scripts.
  Legal sidebars are skipped.
- BLS Monthly Labor Review articles dated in the month.

CBO is not collected: cbo.gov answers scripts with a bot challenge. Regional Reserve Banks are not
collected: their publications are copyrighted.

Candidates from every source are ordered by sha1(url), and at most 2 documents come from any one
speaker or author. Footnotes that are prose (not citations or disclaimers) become a final "Notes"
section. Raw article downloads are cached under CACHE; feeds and listings are always refetched.
"""

import copy
import csv
import hashlib
import html
import io
import json
import re
import sys
from collections import Counter
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime

import lxml.etree
import lxml.html

from blackbox_bpb.collect import CACHE as CACHE_ROOT
from blackbox_bpb.collect import Item, check, html_to_markdown, http_get, in_month

DOMAINS = ("finance",)

SOURCE = "econ"
DOMAIN = "finance"
LICENSE = "public-domain"
CACHE = CACHE_ROOT / "econ"
FED = "https://www.federalreserve.gov"
CRS = "https://www.everycrsreport.com"
MLR = "https://www.bls.gov/opub/mlr/"
MAX_PER_AUTHOR = 2
CRS_TITLE = re.compile(
    r"\b(tax\w*|financ\w*|bank\w*|credit|debt|insurance|econom\w*|investment|trade|tariffs?|budget"
    r"|spending|prices?|rates|inflation|poverty|labor|employ\w*|wages?|social security|stocks?|equity"
    r"|IRS|fiscal|monetary|buy america|appropriations|funding|farm|agricultur\w*|coins?)\b",
    re.IGNORECASE,
)
DISCLAIMER = re.compile(
    r"views expressed|are (my|our) own|solely those of the authors?|not necessarily (those|reflect)"
    r"|should not be interpreted as reflecting|^(we|i) (are|am) grateful|^(we|i) thank|helpful comments"
    r"|\b(authored|written|prepared) by\b",
    re.IGNORECASE,
)
POINTER = re.compile(
    r"^(see|for (example|more|details|a |an |further|additional)[^.]{0,80}?see)\b|^additional information"
    r"|^available at|^source:",
    re.IGNORECASE,
)
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
CITATION = re.compile(
    rf"https?://|www\.|\bCong\.|\bpp?\. \d|\b({MONTHS}) (\d{{1,2}}, )?(19|20)\d\d\b|\((19|20)\d\d[a-z]?\)"
    r"|, (19|20)\d\d[a-z]?[,.;]|\bU\.S\.C\.|\bC\.F\.R\.|\bFed\. Reg\.|[\"“][^\"”]{8,}[,.]?[\"”]|\bet al\."
    r"|\bCRS (Report|In Focus|Insight|Committee Print) [A-Z]{1,3}\d",
)
MIN_NOTE_WORDS = 20
MAX_HEADING_WORDS = 15
MIN_CITATION_SPAN = 80  # a first "sentence" cut short by an abbreviation ("Sen.") still shows its citation


@dataclass(frozen=True)
class Candidate:
    url: str  # canonical
    fetch_url: str  # where the full text is
    published: datetime
    title: str
    kind: str  # speech, note, minutes, crs, mlr: picks the parser
    authors: tuple[str, ...]  # known before fetching; parsers may add more


def url_hash(url: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()  # noqa: S324 -- an ordering and a file name, not security


def cached_get(url: str) -> bytes:
    """http_get, kept on disk: published articles don't change."""
    path = CACHE / url_hash(url)
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(http_get(url))
    return path.read_bytes()


def parse_html(data: bytes | str) -> lxml.html.HtmlElement:
    text = data.decode("utf-8") if isinstance(data, bytes) else data
    return lxml.html.fromstring(text)


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def collect(month: str, limit: int) -> Iterator[Item]:
    candidates = [*fed_candidates(month), *crs_candidates(month), *mlr_candidates(month)]
    per_author: Counter[str] = Counter()
    yielded = 0
    for candidate in sorted(candidates, key=lambda c: url_hash(c.url)):
        if yielded == limit:
            return
        if any(per_author[name] >= MAX_PER_AUTHOR for name in candidate.authors):
            print(f"skip {candidate.url}: author limit", file=sys.stderr)
            continue
        body, authors = PARSERS[candidate.kind](cached_get(candidate.fetch_url))
        item = Item(
            domain=DOMAIN,
            source=SOURCE,
            url=candidate.url,
            published=candidate.published,
            license=LICENSE,
            title=candidate.title,
            body=body,
        )
        names = {*candidate.authors, *authors}
        if any(per_author[name] >= MAX_PER_AUTHOR for name in names):
            print(f"skip {candidate.url}: author limit", file=sys.stderr)
            continue
        if check(item, month) is None:
            per_author.update(names)
            yielded += 1
        yield item


# Candidates


def rss_items(feed: str) -> list[tuple[str, str, datetime]]:
    """(title, link, pubDate) of a federalreserve.gov RSS feed."""
    root = lxml.etree.fromstring(http_get(f"{FED}/feeds/{feed}"))
    return [
        (
            squash(item.findtext("title") or ""),
            (item.findtext("link") or "").strip(),
            parsedate_to_datetime((item.findtext("pubDate") or "").strip()).astimezone(UTC),
        )
        for item in root.iter("item")
    ]


def fed_candidates(month: str) -> list[Candidate]:
    candidates = []
    for title, link, published in rss_items("speeches.xml"):
        if in_month(published, month):
            speaker, _, name = title.partition(", ")
            candidates.append(Candidate(link, link, published, name, "speech", (speaker,)))
    for title, link, published in rss_items("feds_notes.xml"):
        if in_month(published, month):
            name = title.removeprefix("FEDS Note: ")
            candidates.append(Candidate(link, link, published, name, "note", ()))
    for title, link, published in rss_items("press_all.xml"):
        if in_month(published, month) and title.startswith("Minutes of the Federal Open Market Committee"):
            release = parse_html(http_get(link))
            minutes = release.xpath('//a[contains(@href, "fomcminutes") and contains(@href, ".htm")]/@href')
            url = FED + minutes[0]
            candidates.append(Candidate(url, url, published, title, "minutes", ()))
    return candidates


def crs_candidates(month: str) -> list[Candidate]:
    rows = csv.DictReader(io.StringIO(http_get(f"{CRS}/reports.csv").decode("utf-8")))
    candidates = []
    for row in rows:
        if not row["latestPubDate"].startswith(month) or row["number"].startswith("LSB"):
            continue
        report = json.loads(cached_get(f"{CRS}/{row['url']}"))
        topics = set(report["topics"])
        economic = "Economic Policy" in topics and "Foreign Affairs" not in topics
        if not (economic or CRS_TITLE.search(row["title"])) or len(report["versions"]) != 1:
            continue
        version = report["versions"][0]
        published = datetime.strptime(version["date"], "%Y-%m-%d").replace(tzinfo=UTC)
        files = [f["filename"] for f in version["formats"] if f["format"] == "HTML"]
        if files and in_month(published, month):
            url = version["sourceLink"]
            candidates.append(
                Candidate(url, f"{CRS}/{files[0]}", published, squash(version["title"]), "crs", ())
            )
    return candidates


def mlr_candidates(month: str) -> list[Candidate]:
    listing = parse_html(http_get(MLR))
    links = sorted(set(listing.xpath(f'//a[starts-with(@href, "/opub/mlr/{month[:4]}/article/")]/@href')))
    candidates = []
    for link in links:
        url = "https://www.bls.gov" + link
        article = parse_html(cached_get(url)).get_element_by_id("mlr-main-article")
        dated = article.find_class("date")[0].text_content().strip()
        published = datetime.strptime(dated, "%m/%d/%Y").replace(tzinfo=UTC)
        title = squash(article.xpath(".//h1")[0].text_content())
        if in_month(published, month):
            candidates.append(Candidate(url, url, published, title, "mlr", ()))
    return candidates


# Cleaning


def drop(elements: list[lxml.html.HtmlElement]) -> None:
    """Remove elements, keeping the text that follows each."""
    for element in elements:
        if element.getparent() is not None:
            element.drop_tree()


def drop_markers(root: lxml.html.HtmlElement) -> None:
    """Footnote markers: <a href="#fn1"><sup>1</sup></a> (Fed) or <sup><a href="#fn1">1</a></sup> (CRS)."""
    for anchor in root.xpath('.//a[starts-with(@href, "#fn")]'):
        parent = anchor.getparent()
        lone = parent.tag == "sup" and len(parent) == 1 and not (parent.text or "").strip()
        drop([parent if lone else anchor])


def inline_headings(root: lxml.html.HtmlElement, marks: dict[str, str]) -> None:
    """Fed pages mark sections as <p><strong>Heading</strong><br/>First paragraph...</p>, and
    subsections the same way with <em>. marks maps the inline tag to the heading tag."""
    for p in root.xpath(".//p"):
        if not len(p) or p[0].tag not in marks or (p.text or "").strip():
            continue
        strong = p[0]
        rest = strong.getnext()
        alone = rest is None and not (strong.tail or "").strip()
        short = len(strong.text_content().split()) <= MAX_HEADING_WORDS
        if not short or not (alone or (rest is not None and rest.tag == "br")):
            continue
        heading = lxml.html.Element(marks[strong.tag])
        heading.text = squash(strong.text_content())
        p.addprevious(heading)
        tail = (strong.tail or "") + (rest.tail or "" if rest is not None else "")
        p.remove(strong)
        if rest is not None:
            p.remove(rest)
        p.text = tail
        if not squash(p.text_content()) and len(p) == 0:
            p.getparent().remove(p)


def retag(root: lxml.html.HtmlElement, tags: dict[str, str]) -> None:
    for element in root.iter(*tags):
        element.tag = tags[element.tag]


def substantive(note: str) -> bool:
    """A footnote worth keeping: prose, not a disclaimer, a citation, or a pointer to a source. A
    note whose first sentence cites something is a citation, whatever follows."""
    sentence = re.split(r"(?<=[a-z0-9)][.?!]) (?=[A-Z])", note, maxsplit=1)[0]
    first = note[: max(len(sentence), MIN_CITATION_SPAN)]
    if DISCLAIMER.search(note) or POINTER.search(note) or CITATION.search(first):
        return False
    return len(note.split()) >= MIN_NOTE_WORDS


def note_html(element: lxml.html.HtmlElement) -> str:
    """A footnote's text as a paragraph, without its number and "Return to text" link."""
    element = copy.deepcopy(element)
    drop(element.xpath('.//a[starts-with(@href, "#f") or starts-with(@href, "#if")]'))
    drop(element.xpath(".//a[@name]"))
    for span in element.find_class("MsoEndnoteReference"):
        drop([span])
    lxml.etree.strip_tags(element, "sup", "sub")
    inner = "".join(
        [html.escape(element.text or ""), *(lxml.html.tostring(c, encoding="unicode") for c in element)]
    )
    inner = re.sub(r"^\s*\d+\.?\s*", "", inner)
    return f"<p>{inner.strip()}</p>"


def tidy_tables(root: lxml.html.HtmlElement) -> None:
    """Captions become a paragraph before the table, source rows a paragraph after it, and
    one-column layout tables (CRS figures) plain paragraphs."""
    for table in root.xpath(".//table"):
        for caption in table.xpath("./caption"):
            paragraph = lxml.html.Element("p")
            paragraph.text = squash(caption.text_content())
            table.addprevious(paragraph)
            drop([caption])
        for row in reversed(table.xpath('.//tr[contains(@class, "footnotes")]')):
            paragraph = lxml.html.Element("p")
            paragraph.text = squash(row.text_content())
            table.addnext(paragraph)
            drop([row])
        rows = table.xpath(".//tr")
        if rows and all(len(row.xpath("./td|./th")) == 1 for row in rows):
            for cell in rows[::-1]:
                for child in cell.xpath("./td|./th"):
                    child.tag = "div"
                    table.addnext(child)
            drop([table])


def fed_math(html: str) -> str:
    """FEDS Notes write inline TeX as $$x$$ and display TeX as $$$$x$$$$; make them $x$ and $$x$$."""
    html = re.sub(r"(?<!\$)\$\$(?!\$)(.+?)(?<!\$)\$\$(?!\$)", r"$\1$", html)
    return re.sub(r"\$\$\$\$(.+?)\$\$\$\$", r"$$\1$$", html)


def finish(root: lxml.html.HtmlElement, notes: list[lxml.html.HtmlElement]) -> str:
    """Markdown of root, then the substantive footnotes under "## Notes"."""
    drop_markers(root)
    tidy_tables(root)
    lxml.etree.strip_tags(root, "figure", "figcaption", "sup", "sub")
    for element in root.iter():
        kept_attributes = {k: v for k, v in element.attrib.items() if k in {"colspan", "rowspan"}}
        element.attrib.clear()
        element.attrib.update(kept_attributes)
    kept = [n for n in map(note_html, notes) if substantive(squash(parse_html(n).text_content()))]
    body = html_to_markdown(fed_math(lxml.html.tostring(root, encoding="unicode")))
    if kept:
        body += "\n\n## Notes\n\n" + html_to_markdown("<div>" + "".join(kept) + "</div>")
    return re.sub(r"[ \t]*\\$", "", body, flags=re.MULTILINE)


def split_at_rule(container: lxml.html.HtmlElement) -> list[lxml.html.HtmlElement]:
    """Cut everything after the footnote rule (<hr>) out of container; return the footnotes there."""
    rules = container.xpath("./hr")
    if not rules:
        return []
    after = list(rules[0].itersiblings())
    notes = [
        p
        for element in after
        for p in element.xpath('self::p[a[starts-with(@name, "fn")]] | .//p[a[starts-with(@name, "fn")]]')
    ]
    drop([rules[0], *after])
    return notes


def fed_figures(root: lxml.html.HtmlElement) -> None:
    """Figure panels: keep the title as a caption paragraph, drop the image and "Accessible version"."""
    for title in root.xpath('.//*[contains(@class, "panel-title")]'):
        title.tag = "p"
    drop(root.xpath('.//p[a and normalize-space(.) = "Accessible version"]'))
    drop(root.xpath(".//a[@class='watchLive']"))


def parse_speech(data: bytes) -> tuple[str, list[str]]:
    article = parse_html(data).get_element_by_id("article")
    body = next(
        d
        for d in article.xpath("./div")
        if "col-md-8" in d.get("class", "") and "heading" not in d.get("class", "")
    )
    notes = split_at_rule(body)
    for p in body.xpath("./p"):
        if (
            (p.text or "").strip()
            or len(p) != 1
            or p[0].tag not in {"em", "strong"}
            or (p[0].tail or "").strip()
        ):
            break
        drop([p])  # an editor's note above the speech, such as where else it was given
    fed_figures(body)
    retag(body, {"h3": "h2", "h4": "h2", "h5": "h3"})
    inline_headings(body, {"strong": "h2", "em": "h3"})
    return finish(body, notes), []


def parse_note(data: bytes) -> tuple[str, list[str]]:
    content = parse_html(data).get_element_by_id("content")
    body = next(d for d in content.xpath(".//div[contains(@class, 'col-md-8')]") if d.xpath("./h3"))
    title = body.xpath("./h3")[0]
    byline = title.getnext()
    drop_markers(byline)
    authors = [name for name in re.split(r",\s*(?:and\s+)?|\s+and\s+", squash(byline.text_content())) if name]
    date = title.getprevious()
    references = body.xpath('./h4[normalize-space(.) = "References"]')
    notes = split_at_rule(body)
    drop([e for e in (date, title, byline) if e is not None])
    if references:
        drop([references[0], *references[0].itersiblings()])
    fed_figures(body)
    retag(body, {"h4": "h2", "h5": "p"})
    inline_headings(body, {"strong": "h3", "em": "h4"})
    return finish(body, notes), authors


def parse_minutes(data: bytes) -> tuple[str, list[str]]:
    body = parse_html(data).get_element_by_id("article")
    notes = split_at_rule(body)
    drop(body.xpath("./h3"))
    inline_headings(body, {"strong": "h2", "em": "h3"})
    first = body.xpath("./h2")[0]
    drop(list(first.itersiblings(preceding=True)))
    if first.text and re.fullmatch(r"\w+ \d+.\d+, \d{4}", first.text):
        drop([first])
    attendance = body.xpath('./h2[normalize-space(.) = "Attendance"]')
    if attendance:
        drop([attendance[0], *attendance[0].itersiblings()])
    return finish(body, notes), []


def parse_crs(data: bytes) -> tuple[str, list[str]]:
    root = parse_html(data)
    drop(root.find_class("ReportHeader"))
    drop(root.xpath("//h1"))
    for date in root.xpath("//div[not(*)]"):
        if re.fullmatch(r"\w+ \d{1,2}, \d{4} \(\w+\)", squash(date.text_content())):
            # In Focus and Insight pages: <div>Title</div><div><div>Date (number)</div></div>
            holder = date.getparent() if len(date.getparent()) == 1 else date
            title = holder.getprevious()
            drop([holder] + ([title] if title is not None and title.tag == "div" and len(title) == 0 else []))
    notes: list[lxml.html.HtmlElement] = []
    for heading in root.xpath("//h2"):
        name = squash(heading.text_content())
        if name not in {"Contents", "Figures", "Tables", "Footnotes", "Author Information", "Disclaimer"}:
            continue
        section = []
        for sibling in heading.itersiblings():
            if sibling.tag in {"h1", "h2"}:
                break
            section.append(sibling)
        if name == "Footnotes":
            notes = [cell for s in section for cell in s.xpath(".//tr/td[2]")]
        drop([heading, *section])
    drop(root.xpath("//hr"))
    return finish(root, notes), []


def parse_mlr(data: bytes) -> tuple[str, list[str]]:
    page = parse_html(data)
    authors = [squash(a.text_content()) for a in page.find_class("author-name-link")]
    article = page.get_element_by_id("mlr-main-article")
    notes = article.find_class("MsoEndnoteText")
    drop(article.find_class("date"))
    drop(article.xpath(".//h1"))
    drop(article.find_class("citation"))
    drop(article.find_class("notes"))
    drop(article.xpath('.//div[starts-with(@id, "chart") and not(normalize-space(.))]'))
    for span in article.find_class("MsoEndnoteReference"):
        drop([span])
    retag(article, {"h3": "h2", "h4": "h3"})
    return finish(article, notes), authors


PARSERS: dict[str, Callable[[bytes], tuple[str, list[str]]]] = {
    "speech": parse_speech,
    "note": parse_note,
    "minutes": parse_minutes,
    "crs": parse_crs,
    "mlr": parse_mlr,
}
