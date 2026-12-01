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

A document's title, date and speaker or authors come from its own page (a CRS report's from
EveryCRSReport's record of it). Fed pages give a date but no time; FOMC minutes are dated by their page's
last update, the day they were released.

Candidates from every source are ordered by sha1(url), and at most 2 documents come from any one
speaker or author. Footnotes that are prose (not citations or disclaimers) become a final "Notes"
section. Raw article downloads are cached under outputs/cache/econ/; feeds and listings are always refetched.
"""

import copy
import csv
import html
import io
import json
import re
from collections import Counter
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    html_to_markdown,
    http_get,
    in_month,
    skip,
    url_hash,
)

SOURCE = "econ"
DOMAIN = "finance"
LICENSE = "public-domain"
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
class Page:
    title: str
    published: datetime
    body: str  # Markdown
    authors: tuple[str, ...]  # speakers and authors, for MAX_PER_AUTHOR


type Built = tuple[Item, tuple[str, ...]] | str  # the document and its authors, or why it can't be one


def parse_html(data: bytes | str) -> lxml.html.HtmlElement:
    text = data.decode("utf-8") if isinstance(data, bytes) else data
    return lxml.html.fromstring(text)


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def page_date(text: str) -> datetime:
    """A date written like "November 9, 2026", at 00:00 UTC."""
    return datetime.strptime(squash(text), "%B %d, %Y").replace(tzinfo=UTC)


def find(month: str, limit: int) -> Iterator[str]:
    candidates = [*fed_urls(month), *crs_urls(month), *mlr_urls(month)]
    per_author: Counter[str] = Counter()
    found = 0
    for url in sorted(candidates, key=url_hash):
        if found == limit:
            return
        built = document(url)
        if isinstance(built, str):
            skip(url, built)
            continue
        item, authors = built
        if any(per_author[name] >= MAX_PER_AUTHOR for name in authors):
            skip(url, "author limit")
            continue
        if (reason := check(item, month)) is not None:
            skip(url, reason)
            continue
        per_author.update(set(authors))
        found += 1
        yield url


def fetch(url: str) -> Item | str:
    built = document(url)
    return built if isinstance(built, str) else built[0]


def document(url: str) -> Built:
    """The document at a Fed, CRS or MLR URL with its speaker or authors, or why it can't be one."""
    if match := re.fullmatch(r"https://www\.congress\.gov/crs-product/(\w+)", url):
        return crs_document(url, match[1])
    parsers = [parse for pattern, parse in PAGES.items() if re.fullmatch(pattern, url)]
    if not parsers:
        return "not a Fed speech, FEDS Note or FOMC minutes, a CRS report or an MLR article"
    page = parsers[0](cached_get(url, SOURCE))
    return Item(DOMAIN, SOURCE, url, page.published, LICENSE, page.title, page.body), page.authors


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


def fed_urls(month: str) -> list[str]:
    """Speeches, FEDS Notes and FOMC minutes the Board's feeds date in the month."""
    feeds = [*rss_items("speeches.xml"), *rss_items("feds_notes.xml")]
    urls = [link for _, link, published in feeds if in_month(published, month)]
    for title, link, published in rss_items("press_all.xml"):
        if in_month(published, month) and title.startswith("Minutes of the Federal Open Market Committee"):
            release = parse_html(http_get(link))
            minutes = release.xpath('//a[contains(@href, "fomcminutes") and contains(@href, ".htm")]/@href')
            urls.append(FED + minutes[0])
    return urls


def crs_urls(month: str) -> list[str]:
    """New reports that EveryCRSReport's list dates in the month and crs_version() takes."""
    rows = csv.DictReader(io.StringIO(http_get(f"{CRS}/reports.csv").decode("utf-8")))
    numbers = [row["number"] for row in rows if row["latestPubDate"].startswith(month)]
    return [
        f"https://www.congress.gov/crs-product/{n}" for n in numbers if not isinstance(crs_version(n), str)
    ]


def crs_version(number: str) -> dict | str:
    """The one version of a new CRS report on an economic, fiscal or agricultural topic with an HTML
    text, from EveryCRSReport, or why the report can't be a document."""
    if number.startswith("LSB"):
        return "a legal sidebar"
    report = json.loads(cached_get(f"{CRS}/reports/{number}.json", SOURCE))
    if len(report["versions"]) != 1:
        return "revised since it was first published"
    version = report["versions"][0]
    topics = set(report["topics"])
    economic = "Economic Policy" in topics and "Foreign Affairs" not in topics
    if not (economic or CRS_TITLE.search(version["title"])):
        return "not on an economic, fiscal or agricultural topic"
    if not any(f["format"] == "HTML" for f in version["formats"]):
        return "no HTML text"
    return version


def crs_document(url: str, number: str) -> Built:
    version = crs_version(number)
    if isinstance(version, str):
        return version
    published = datetime.strptime(version["date"], "%Y-%m-%d").replace(tzinfo=UTC)
    filename = next(f["filename"] for f in version["formats"] if f["format"] == "HTML")
    body = parse_crs(cached_get(f"{CRS}/{filename}", SOURCE))
    return Item(DOMAIN, SOURCE, url, published, LICENSE, squash(version["title"]), body), ()


def mlr_urls(month: str) -> list[str]:
    """MLR articles linked from the journal's front page and dated in the month."""
    listing = parse_html(http_get(MLR))
    links = sorted(set(listing.xpath(f'//a[starts-with(@href, "/opub/mlr/{month[:4]}/article/")]/@href')))
    urls = ["https://www.bls.gov" + link for link in links]
    return [url for url in urls if in_month(mlr_date(parse_html(cached_get(url, SOURCE))), month)]


def mlr_date(page: lxml.html.HtmlElement) -> datetime:
    dated = page.get_element_by_id("mlr-main-article").find_class("date")[0].text_content().strip()
    return datetime.strptime(dated, "%m/%d/%Y").replace(tzinfo=UTC)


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
    drop(element.find_class("MsoEndnoteReference"))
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
        for name in set(element.attrib) - {"colspan", "rowspan"}:
            del element.attrib[name]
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


def parse_speech(data: bytes) -> Page:
    article = parse_html(data).get_element_by_id("article")
    heading = article.find_class("heading")[0]
    title = squash(heading.find_class("title")[0].text_content())
    speaker = squash(heading.find_class("speaker")[0].text_content())
    published = page_date(heading.find_class("article__time")[0].text_content())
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
    return Page(title, published, finish(body, notes), (speaker,))


def parse_note(data: bytes) -> Page:
    content = parse_html(data).get_element_by_id("content")
    body = next(d for d in content.xpath(".//div[contains(@class, 'col-md-8')]") if d.xpath("./h3"))
    title = body.xpath("./h3")[0]
    byline = title.getnext()
    drop_markers(title)
    drop_markers(byline)
    authors = [name for name in re.split(r",\s*(?:and\s+)?|\s+and\s+", squash(byline.text_content())) if name]
    date = title.getprevious()
    heading, published = squash(title.text_content()), page_date(date.text_content())
    references = body.xpath('./h4[normalize-space(.) = "References"]')
    notes = split_at_rule(body)
    drop([date, title, byline])
    if references:
        drop([references[0], *references[0].itersiblings()])
    fed_figures(body)
    retag(body, {"h4": "h2", "h5": "p"})
    inline_headings(body, {"strong": "h3", "em": "h4"})
    return Page(heading, published, finish(body, notes), tuple(authors))


def parse_minutes(data: bytes) -> Page:
    page = parse_html(data)
    body = page.get_element_by_id("article")
    meeting = squash(body.xpath("./p/strong")[0].text_content())
    title = f"{squash(body.xpath('./h3')[0].text_content())}, {meeting}"
    published = minutes_released(meeting)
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
    return Page(title, published, finish(body, notes), ())


def minutes_released(meeting: str) -> datetime:
    """When the Fed released a meeting's minutes: three weeks after the meeting's last day, at 2 p.m.
    Eastern, as it always does. The page's "Last Update" moves whenever the page is edited."""
    last = re.split(r"\s*[-\u2013]\s*", meeting)[-1]  # "28, 2026", or "November 1, 2026" across months
    if not last[0].isalpha():
        last = f"{meeting.split(maxsplit=1)[0]} {last}"
    eastern = ZoneInfo("America/New_York")
    day = datetime.strptime(squash(last), "%B %d, %Y").replace(tzinfo=eastern) + timedelta(days=21)
    return day.replace(hour=14).astimezone(UTC)


def parse_crs(data: bytes) -> str:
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
    return finish(root, notes)


def parse_mlr(data: bytes) -> Page:
    page = parse_html(data)
    authors = tuple(squash(a.text_content()) for a in page.find_class("author-name-link"))
    published = mlr_date(page)
    article = page.get_element_by_id("mlr-main-article")
    title = squash(article.xpath(".//h1")[0].text_content())
    notes = article.find_class("MsoEndnoteText")
    drop(article.find_class("date"))
    drop(article.xpath(".//h1"))
    drop(article.find_class("citation"))
    drop(article.find_class("notes"))
    drop(article.xpath('.//div[starts-with(@id, "chart") and not(normalize-space(.))]'))
    drop(article.find_class("MsoEndnoteReference"))
    retag(article, {"h3": "h2", "h4": "h3"})
    return Page(title, published, finish(article, notes), authors)


PAGES: dict[str, Callable[[bytes], Page]] = {  # a URL pattern: the parser of its pages
    r"https://www\.federalreserve\.gov/newsevents/speech/\w+\.htm": parse_speech,
    r"https://www\.federalreserve\.gov/econres/notes/feds-notes/[\w-]+\.html": parse_note,
    r"https://www\.federalreserve\.gov/monetarypolicy/fomcminutes\d{8}\.htm": parse_minutes,
    r"https://www\.bls\.gov/opub/mlr/\d{4}/article/[\w-]+\.htm": parse_mlr,
}
