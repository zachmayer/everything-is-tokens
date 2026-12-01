"""Court opinions and Federal Register rules for the law domain.

Opinions: US courts of appeals opinions filed in the month, from GovInfo's USCOURTS collection
(the courts' own PDFs; GovInfo's sitemaps and MODS records need no API key, unlike CourtListener
and api.govinfo.gov). Precedential opinions only, one per case, at most 4 per court and 2 per
authoring judge; amended or reissued opinions are skipped. The Eighth Circuit is left out (see
APPEALS_COURTS). Text comes from poppler's `pdftotext`,
which must be on PATH.

Rules: Federal Register documents of type RULE or PRORULE published in the month: the summary and
supplementary information, without the header block, contacts, footnotes, regulatory text and
signatures. Corrections, extensions and templated series (airworthiness directives, safety zones,
airspace, SIP approvals, fishery actions) are skipped; at most 2 per agency and per title series.

find() lists opinions until limit * 3 // 5 of them pass check(), then rules up to limit in all.
Candidates are ordered by sha1(url). fetch(url) takes an opinion's title and date from its granule's
GovInfo record, and a rule's from the Federal Register API. Raw downloads are cached under
outputs/cache/law/.
"""

import json
import re
import subprocess
import tempfile
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime
from itertools import islice, pairwise
from typing import NamedTuple
from urllib.parse import urlencode

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    html_to_markdown,
    http_get,
    month_bounds,
    skip,
    url_hash,
)

SOURCE = "law"
DOMAIN = "law"
LICENSE = "public-domain"
GOVINFO = "https://www.govinfo.gov"
# The Eighth Circuit is left out: its GovInfo PDFs are the clerk's cover letters, not the opinions.
APPEALS_COURTS = ("ca1", "ca2", "ca3", "ca4", "ca5", "ca6", "ca7", "ca9", "ca10", "ca11", "caDC", "ca13")
MAX_PER_COURT = 4
MAX_PER_KEY = 2  # documents per authoring judge, agency or Federal Register title series
SAME_BASELINE = 2.0  # points between baselines of words on one printed line
RUNNING_HEAD_PAGES = 3  # a margin line repeated on this many pages is a running head
CENTERED = 12.0  # points between a centered line's midpoint and the text block's
MODS = "{http://www.loc.gov/mods/v3}"
XLINK = "{http://www.w3.org/1999/xlink}"
FR_API = "https://www.federalregister.gov/api/v1/documents.json"
FR_DOCUMENT = "https://www.federalregister.gov/api/v1/documents/{}.json"
OPINION_URL = re.compile(r"https://www\.govinfo\.gov/content/pkg/([^/]+)/pdf/([^/]+)\.pdf")
RULE_URL = re.compile(r"https://www\.federalregister\.gov/documents/\d{4}/\d{2}/\d{2}/([^/]+)/[^/]+")
FR_FIELDS = ("title", "action", "agencies", "publication_date", "html_url", "body_html_url")
DATED = re.compile(r"\s*(Dated|Signed|Issued|Done)\b.{0,80}\d{4}\.?\s*$")
FR_SKIP_ACTION = re.compile(
    r"correct|technical amendment|extension|reopen|confirmation|enforcement|closure|reapportion|delay"
    r"|postpone|cost of living|administrative change|general licen|monetary penalt|availability|petition",
    re.IGNORECASE,
)
FR_SKIP_TITLE = re.compile(
    r"^(Airworthiness Directives|Safety Zones?|Security Zones?|Special Local Regulation|Drawbridge"
    r"|Anchorage|Amendment of|Establishment of|Modification of|Revocation of|Standard Instrument"
    r"|IFR Altitudes|Air Plan|Air Quality|Fisheries of|Magnuson-Stevens|Pacific Island Fisheries"
    r"|Atlantic Highly Migratory|International Fisheries|Extension of|.*\bTolerances?\b)",
    re.IGNORECASE,
)


def find(month: str, limit: int) -> Iterator[str]:
    found = list(islice(opinions(month), limit * 3 // 5))
    yield from found
    yield from islice(rules(month), limit - len(found))


def fetch(url: str) -> Item | str:
    if match := OPINION_URL.fullmatch(url):
        return opinion(url, *match.groups())
    if match := RULE_URL.fullmatch(url):
        return rule(match[1])
    return "not a GovInfo opinion PDF or a Federal Register document"


def refusal(url: str, month: str) -> str | None:
    """Why fetch(url) gives no document for the month, or None."""
    item = fetch(url)
    return item if isinstance(item, str) else check(item, month)


# Court opinions


def sitemap_packages(court: str, month: str) -> list[str]:
    """Package ids of a court's GovInfo sitemap for the month's year, changed since the month began."""
    start, _ = month_bounds(month)
    xml = http_get(f"{GOVINFO}/sitemap/USCOURTS/USCOURTS_{court}_{start.year}_sitemap.xml")
    root = lxml.etree.fromstring(xml)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    ids = []
    for url in root.iter(f"{ns}url"):
        lastmod = url.findtext(f"{ns}lastmod") or ""
        if datetime.fromisoformat(lastmod) >= start:
            ids.append((url.findtext(f"{ns}loc") or "").rsplit("/", 1)[-1])
    return ids


def granules(mods_xml: bytes) -> list[dict[str, str]]:
    """Each opinion in a USCOURTS package's MODS record: pdf url, title, subtitle, date issued."""
    root = lxml.etree.fromstring(mods_xml)
    found = []
    for part in root.findall(f"{MODS}relatedItem[@type='constituent']"):
        pdf = part.find(f"{MODS}relatedItem[@type='otherFormat']")
        found.append(
            {
                "pdf": "" if pdf is None else pdf.get(f"{XLINK}href", ""),
                "title": part.findtext(f"{MODS}titleInfo/{MODS}title") or "",
                "subtitle": part.findtext(f"{MODS}titleInfo/{MODS}subTitle") or "",
                "date": part.findtext(f"{MODS}originInfo/{MODS}dateIssued") or "",
            }
        )
    return found


def precedential(subtitle: str) -> bool:
    """GovInfo's docket text marks the opinion published or precedential, and not an errata, order
    or judgment. Each circuit words it its own way: "Published", "Precedential Opinion", "Decision
    for publication" (6th), "Filed opinion of the court" (7th), "OPINION" (9th, D.C.)."""
    text = subtitle.lower()
    return bool(
        re.search(
            r"\b(published|precedential)\b|decision for publication|filed opinion of the court"
            r"|^(filed )?opinion\b",
            text,
        )
        and not re.search(
            r"(?:non|not|un)[- ]?(?:published|precedential)|not for publication|errata|amended|corrected",
            text,
        )
    )


AUTHOR_PATTERNS = (
    r"AUTHORING JUDGE: ?(.+?)(?:, Jr\.)?(?= \(| \[|<| Denying| Granting|$)",
    r"Authoring Judge: ([\w'-]+)",
    r"Judge: (\S+) Authoring",
    r"([\w'-]+)(?:, Jr\.)?,? \(?author(?:ing)?\b",
    r"(?:of the court|Opinion|for the Court) by (?:Chief )?Judge ((?:St\. )?[\w'-]+)",
)


def author(subtitle: str) -> str:
    """The authoring judge's surname, as GovInfo's docket text names it, or "" when it names none."""
    for pattern in AUTHOR_PATTERNS:
        match = re.search(pattern, subtitle, re.IGNORECASE)
        if match:
            return match.group(1).split()[-1].upper()
    return ""


def opinion_candidates(month: str) -> list[tuple[str, dict[str, str]]]:
    """Each case's first precedential opinion filed in the month. A case is a court's docket, or a
    title shared by consolidated dockets."""
    found: dict[tuple[str, str], tuple[str, dict[str, str]]] = {}
    for court in APPEALS_COURTS:
        for package in sitemap_packages(court, month):
            # A case's record gains filings over the months, so each month keeps its own copy.
            mods = cached_get(f"{GOVINFO}/metadata/pkg/{package}/mods.xml", f"{SOURCE}/{month}")
            filed = sorted(
                (g for g in granules(mods) if g["date"].startswith(month) and g["pdf"]),
                key=lambda g: g["pdf"],
            )
            first = next((g for g in filed if precedential(g["subtitle"])), None)
            if first is not None:
                case = (court, re.sub(r"\W+", " ", first["title"].lower()).strip())
                found.setdefault(case, (first["pdf"], {**first, "court": court}))
    return sorted(found.values(), key=lambda pair: url_hash(pair[0]))


def opinions(month: str) -> Iterator[str]:
    per_court: Counter[str] = Counter()
    per_author: Counter[str] = Counter()
    for url, meta in opinion_candidates(month):
        judge = author(meta["subtitle"])
        if per_court[meta["court"]] >= MAX_PER_COURT or (judge and per_author[judge] >= MAX_PER_KEY):
            continue
        if (reason := refusal(url, month)) is not None:
            skip(url, reason)
            continue
        per_court[meta["court"]] += 1
        per_author[judge] += 1
        yield url


def opinion(url: str, package: str, granule: str) -> Item | str:
    """A court opinion PDF, titled and dated by its granule's GovInfo record."""
    record = cached_get(f"{GOVINFO}/metadata/granule/{package}/{granule}/mods.xml", SOURCE)
    meta = next((g for g in granules(record) if g["pdf"] == url), None)
    if meta is None:
        return "not in its GovInfo record"
    pages = pdf_rows(cached_get(url, SOURCE))
    if reissued(" ".join(row.text for page in pages[:2] for row in page)):
        return "an amended or reissued opinion"
    published = datetime.strptime(meta["date"], "%Y-%m-%d").replace(tzinfo=UTC)
    return Item(DOMAIN, SOURCE, url, published, LICENSE, meta["title"], opinion_markdown(pages))


def reissued(head: str) -> bool:
    """An amended, corrected or substituted version of an opinion filed earlier."""
    return bool(
        re.search(r"\bAMENDED\b|\bCORRECTED\b|\bREVISED\b", head)
        or re.search(r"(withdraw|vacate)\w* (our|the) (prior|previous|earlier) opinion", head, re.IGNORECASE)
    )


class Word(NamedTuple):
    """One word's box on a PDF page, in PDF points from the page's top left."""

    x0: float
    y0: float
    x1: float
    y1: float  # baseline
    text: str


class Row(NamedTuple):
    """One printed line of a PDF page, in PDF points from the page's top left."""

    page: int
    page_height: float
    x0: float
    x1: float
    y1: float  # baseline
    height: float  # font size, roughly
    text: str
    note: bool  # starts with a footnote number: the first line of a footnote, usually


def pdf_rows(pdf: bytes) -> list[list[Row]]:
    """Each page's printed lines, top to bottom, from poppler's word boxes; small raised footnote
    markers are dropped."""
    with tempfile.NamedTemporaryFile(suffix=".pdf") as handle:
        handle.write(pdf)
        handle.flush()
        result = subprocess.run(  # noqa: S603 -- fixed argv, our own temp file
            ["pdftotext", "-bbox", "-enc", "UTF-8", handle.name, "-"],  # noqa: S607 -- poppler's pdftotext from PATH
            capture_output=True,
            check=True,
        )
    root = lxml.etree.fromstring(result.stdout, lxml.etree.XMLParser(recover=True))
    xhtml = "{http://www.w3.org/1999/xhtml}"
    pages = [
        (float(page.get("height", 0)), [word_of(w) for w in page.iter(f"{xhtml}word")])
        for page in root.iter(f"{xhtml}page")
    ]
    body = mode([round(w.y1 - w.y0, 1) for _, words in pages for w in words for _ in w.text])
    return [rows(number, height, words, body) for number, (height, words) in enumerate(pages)]


def word_of(element: lxml.etree._Element) -> Word:
    x0, y0, x1, y1 = (float(element.get(name, 0)) for name in ("xMin", "yMin", "xMax", "yMax"))
    return Word(x0, y0, x1, y1, element.text or "")


def mode(values: list[float]) -> float:
    return Counter(values).most_common(1)[0][0] if values else 0.0


def rows(page: int, page_height: float, words: list[Word], body: float) -> list[Row]:
    """Words grouped into lines by baseline. Small footnote numbers are dropped; a line that one
    starts, on the line itself or raised just above it, is marked as a note."""
    lines: list[list[Word]] = []
    for word in sorted(words, key=lambda w: (w.y1, w.x0)):
        if lines and abs(lines[-1][0].y1 - word.y1) < SAME_BASELINE:
            lines[-1].append(word)
        else:
            lines.append([word])
    found = []
    marker: Word | None = None
    for line in sorted(lines, key=lambda line: line[0].y1):
        ordered = sorted(line, key=lambda w: w.x0)
        small = [w for w in ordered if w.y1 - w.y0 < 0.8 * body and re.fullmatch(r"[\d*†‡]+", w.text)]
        kept = [w for w in ordered if w not in small]
        if not kept:
            marker = small[0]
            continue
        raised = marker is not None and kept[0].y1 - marker.y1 < body and marker.x0 <= kept[0].x0
        note = raised or (bool(small) and small[0].x0 <= kept[0].x0)
        marker = None
        text = "".join(
            ("" if i == 0 or w.x0 - kept[i - 1].x1 < 1 else " ") + w.text for i, w in enumerate(kept)
        ).translate(LIGATURES)
        height = mode([round(w.y1 - w.y0, 1) for w in kept for _ in w.text])
        x1, y1 = max(w.x1 for w in kept), max(w.y1 for w in kept)
        found.append(Row(page, page_height, kept[0].x0, x1, y1, height, text, note))
    return found


LIGATURES = str.maketrans({"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"})
ECF_STAMP = re.compile(r"\b(Document|Doc|Filed|Date Filed|Pg|Page|Appellate Case|USCA\d+ Case|Entry ID):")
AUTHOR_LINE = re.compile(
    r"^(?:(?i:per curiam)|(?!Before|Present|Argued)(?:[A-Z][\w'\u2019.-]*\s){0,3}[A-Z][\w'\u2019.-]+,"
    r" (?:(?:(?:Chief|Senior|Circuit|District|Associate|Bankruptcy) )*(?:Judges?|Justices?)|J\.)"
    r"(?:, (?P<kind>(?i:concurring|dissenting)[^.:]*))?)(?:[.:]|(?<=J\.)$|(?<=\w)$)"
)
HEADING = re.compile(r"^(?:[^a-z]*[A-Z][^a-z]{0,79}|(?:[IVXL]+|[A-Z])\. [^.]{1,40})$")
SMALL_WORD = r"(?:a|an|and|as|at|by|for|in|of|on|or|the|to|under|v\.)"
ENUMERATED_HEADING = re.compile(
    r"^(?:[IVXL]+|[A-Z]|\d{1,2})\. (?:[^a-z]{3,80}"
    rf"|[A-Z][\w\u2019'-]*(?: (?:[A-Z][\w\u2019'-]*|{SMALL_WORD})){{1,9}})$"
)


def opinion_markdown(pages: list[list[Row]]) -> str:
    """An opinion's text from its first author line on: running heads, ECF stamps, page numbers,
    footnotes, captions and author lines dropped; separate opinions headed by their kind."""
    body_height = mode([row.height for page in pages for row in page for _ in row.text])
    repeats = Counter(margin_key(row) for page in pages for row in page if in_margin(row))
    kept = []
    for page in pages:
        text_rows = [
            row
            for row in page
            if not (
                in_margin(row)
                and (
                    ECF_STAMP.search(row.text)
                    or re.fullmatch(r"[\d\W]*", row.text)
                    or repeats[margin_key(row)] >= RUNNING_HEAD_PAGES
                )
            )
            and not (row.height < 0.9 * body_height and re.fullmatch(r"[\d*†‡ ]+", row.text))
        ]
        while text_rows and re.fullmatch(r"\d{1,3}", text_rows[0].text):
            text_rows = text_rows[1:]
        while text_rows and re.fullmatch(r"\d{1,3}", text_rows[-1].text):
            text_rows = text_rows[:-1]
        kept.append(text_rows)
    pitch = mode(
        [
            round(b.y1 - a.y1)
            for page in kept
            for a, b in pairwise(page)
            if min(a.height, b.height) >= 0.9 * body_height
        ]
    )
    body_rows = [
        row
        for page in kept
        for row in page[: footnotes_start(page, body_height, pitch)]
        if not re.fullmatch(r"[_\W]*_{3,}[_\W]*", row.text)
    ]
    return render_rows(opinion_rows(body_rows), pitch)


def in_margin(row: Row) -> bool:
    return not 0.16 * row.page_height < row.y1 < 0.9 * row.page_height


def margin_key(row: Row) -> str:
    return re.sub(r"\d+", "#", row.text.lower())


def footnotes_start(page: list[Row], body_height: float, pitch: float) -> int:
    """Index of the page's first footnote line: among the last 40% of the page's lines, the first
    after a wide gap or a numbered line after a gap; else the first of the small-type lines that end
    the page. (A wide gap higher up, or before more lines, is a figure; a small line without
    lowercase is a small-caps heading or author line.)"""
    for i in range(1, len(page)):
        gap = page[i].y1 - page[i - 1].y1
        tail = page[i].y1 > 0.4 * page[i].page_height and len(page) - i <= 0.4 * len(page)
        if tail and (gap > 2.5 * pitch or (page[i].note and gap > 1.3 * pitch)):
            return i
    end = len(page)
    while end > 0 and page[end - 1].height < 0.9 * body_height and re.search("[a-z]", page[end - 1].text):
        end -= 1
    return end


def author_line(rows: list[Row], i: int) -> re.Match[str] | None:
    """The author line at rows[i], unless it continues an unfinished "Before: ..." panel list or
    names the trial judge in the caption ("John Preston Bailey, District Judge.", where a district
    judge sitting by designation is written in capitals)."""
    if i > 0 and rows[i - 1].text.startswith("Before") and not rows[i - 1].text.endswith("."):
        return None
    match = AUTHOR_LINE.match(rows[i].text)
    if match and re.match(r"[^,]*[a-z][^,]*, District Judge", match.group(0)):
        return None
    return match


def opinion_rows(rows: list[Row]) -> list[Row | str]:
    """Rows from the first author line on, with later caption blocks dropped and author lines
    replaced by "## Concurring"-style headings for separate opinions. An author line may run on
    into the opinion's first sentence, which stays, or onto a short second line."""
    start = next((i for i in range(len(rows)) if author_line(rows, i)), None)
    if start is None:
        return []
    out: list[Row | str] = []
    in_caption = False
    skip = False
    for i, row in enumerate(rows[start:], start):
        if skip:
            skip = False
            continue
        if row.text.startswith("United States Court of Appeals"):
            in_caption = True
        match = author_line(rows, i)
        if not match:
            if not in_caption:
                out.append(row)
            continue
        in_caption = False
        kind = match.group("kind") or ""
        if (
            not re.search(r"[.:]$", row.text)
            and i + 1 < len(rows)
            and re.fullmatch(r".{1,30}[.:]", rows[i + 1].text)
        ):
            kind += " " + rows[i + 1].text[:-1]
            skip = True
        if kind and i > start:
            kind = re.sub(r",? (with whom|in which)\b.*", "", kind.strip())
            out.append("## " + kind[0].upper() + kind[1:].lower())
        rest = row.text[match.end() :].strip()
        if rest:
            out.append(row._replace(text=rest))
    return out


def render_rows(rows: list[Row | str], pitch: float) -> str:
    """Rows joined into paragraphs: a paragraph starts at an indented line, after a short line that
    ends a sentence, or after a gap; centered short lines become headings, indented paragraphs quotes."""
    lines = [row for row in rows if isinstance(row, Row)]
    left = mode([round(row.x0) for row in lines])
    right = mode([round(row.x1) for row in lines])
    paragraphs: list[list[Row] | str] = []
    previous: Row | None = None
    for row in rows:
        if isinstance(row, str):
            paragraphs.append(row)
            previous = None
            continue
        centered = abs((row.x0 + row.x1) / 2 - (left + right) / 2) < CENTERED and row.x0 > left + 15
        if (centered and HEADING.match(row.text)) or ENUMERATED_HEADING.match(row.text):
            paragraphs.append("## " + row.text)
            previous = None
            continue
        new = (
            previous is None
            or isinstance(paragraphs[-1], str)
            or row.x0 > previous.x0 + 8
            or (row.x0 < previous.x0 - 8 and block_quote(paragraphs[-1], left, right))
            or (previous.x1 < right - 40 and re.search(r"[.:?!”\"]$", previous.text))
            or (row.page == previous.page and row.y1 - previous.y1 > 1.6 * pitch)
        )
        if new:
            paragraphs.append([row])
        else:
            paragraph = paragraphs[-1]
            if isinstance(paragraph, list):
                paragraph.append(row)
        previous = row
    texts = []
    for paragraph in paragraphs:
        if isinstance(paragraph, str):
            texts.append(paragraph)
            continue
        text = join_lines([row.text for row in paragraph])
        texts.append("> " + text if block_quote(paragraph, left, right) else text)
    return "\n\n".join(texts)


def block_quote(paragraph: list[Row] | str, left: float, right: float) -> bool:
    """Two or more lines, all indented from both margins."""
    return (
        isinstance(paragraph, list)
        and len(paragraph) > 1
        and all(row.x0 > left + 15 and row.x1 < right - 15 for row in paragraph)
    )


def join_lines(lines: list[str]) -> str:
    """Lines of one paragraph joined, undoing end-of-line hyphenation before a lowercase letter and
    keeping a dash that ends a line attached to the next word."""
    text = lines[0] if lines else ""
    for line in lines[1:]:
        if re.search(r"[A-Za-z]-$", text) and line[:1].islower():
            text = text[:-1] + line
        elif re.search(r"\w[\u2013\u2014]$", text):
            text = text + line
        else:
            text = text + " " + line
    return text


# Federal Register rules


def fr_candidates(month: str) -> list[tuple[str, dict]]:
    start, end = month_bounds(month)
    query = [
        ("conditions[publication_date][gte]", start.date().isoformat()),
        ("conditions[publication_date][lt]", end.date().isoformat()),
        ("conditions[type][]", "RULE"),
        ("conditions[type][]", "PRORULE"),
        ("per_page", "1000"),
        ("order", "oldest"),
        *(("fields[]", field) for field in FR_FIELDS),
    ]
    results = json.loads(http_get(f"{FR_API}?{urlencode(query)}"))["results"]
    eligible = [
        doc
        for doc in results
        if not FR_SKIP_ACTION.search(doc["action"] or "") and not FR_SKIP_TITLE.search(doc["title"])
    ]
    return sorted(((doc["html_url"], doc) for doc in eligible), key=lambda pair: url_hash(pair[0]))


def agency(doc: dict) -> str:
    """The issuing agency: the sub-agency when the document names a parent and a sub-agency."""
    agencies = doc["agencies"]
    sub = [a for a in agencies if a.get("parent_id")]
    return (sub or agencies)[0].get("slug") or agencies[0].get("raw_name", "")


def rules(month: str) -> Iterator[str]:
    seen: Counter[str] = Counter()
    for url, doc in fr_candidates(month):
        keys = (f"agency:{agency(doc)}", f"series:{doc['title'].split(';')[0].strip().lower()}")
        if any(seen[key] >= MAX_PER_KEY for key in keys):
            continue
        if (reason := refusal(url, month)) is not None:
            skip(url, reason)
            continue
        seen.update(keys)
        yield url


# The FCC's synopsis sentence: "This is a summary of the Commission's Report and Order ... released on
# October 1, 2026." Its text was public on that date, before the Federal Register printed it.
SUMMARY_OF = re.compile(
    r"This is a summary of .{0,300}?released on ([A-Z][a-z]+ \d{1,2}, \d{4})"
)  # "No." has a dot


def rule(number: str) -> Item | str:
    """A Federal Register document, titled and dated by the Federal Register API; or why not, when it
    summarizes a document released before the month it was printed in."""
    query = urlencode([("fields[]", field) for field in FR_FIELDS])
    doc = json.loads(cached_get(f"{FR_DOCUMENT.format(number)}?{query}", SOURCE))
    body = clean_rule(cached_get(doc["body_html_url"], SOURCE).decode("utf-8"))
    published = datetime.strptime(doc["publication_date"], "%Y-%m-%d").replace(tzinfo=UTC)
    if (summary := SUMMARY_OF.search(body)) is not None:
        released = datetime.strptime(summary[1], "%B %d, %Y").replace(tzinfo=UTC)
        if (released.year, released.month) < (published.year, published.month):
            return f"summarizes a document released on {summary[1]}"
    return Item(DOMAIN, SOURCE, doc["html_url"], published, LICENSE, doc["title"], body)


def clean_rule(html: str) -> str:
    """Summary and supplementary information of a Federal Register full-text HTML page, as Markdown:
    everything from the list of subjects, regulatory text or signature on is dropped."""
    tree = lxml.html.fromstring(f"<div>{html}</div>")
    summary = [e for e in tree.iter("div") if e.get("id") == "summary"]
    info = [e for e in tree.iter("div") if "supplemental-info" in (e.get("class") or "").split()]
    if not summary or not info:
        return ""
    info_html = lxml.html.tostring(info[0], encoding="unicode")
    ends = re.finditer(r'<div class="(?:list-of-subjects|signature|part|regtext)\b', info_html)
    cut = min([len(info_html), *(m.start() for m in ends)])
    parts = [summary[0], lxml.html.fromstring(info_html[:cut])]
    for part in parts:
        for element in [e for e in part.iter() if boilerplate(e)]:
            drop(element)
        for element in part.iter():
            element.attrib.pop("id", None)
    html_out = "<h2>Summary</h2>" + "".join(lxml.html.tostring(part, encoding="unicode") for part in parts)
    return re.sub(r"\*\* (?=[.,;:)])", "**", html_to_markdown(html_out))


def boilerplate(element: lxml.etree._Element) -> bool:
    """Section labels ("SUMMARY:"), footnote references, printed-page markers and signature dates."""
    classes = (element.get("class") or "").split()
    return (
        element.tag == "h1"
        or (
            element.tag == "sup"
            and any("footnote-reference" in (a.get("class") or "") for a in element.iter("a"))
        )
        or "unprinted-element" in classes
        or (element.tag == "p" and bool(DATED.match(str(element.xpath("string()")))))
    )


def drop(element: lxml.etree._Element) -> None:
    """Remove an element but keep the text that follows it, with one space where it stood."""
    parent = element.getparent()
    if parent is None:
        return
    previous = element.getprevious()
    before = (previous.tail if previous is not None else parent.text) or ""
    after = element.tail or ""
    if after[:1].isspace():
        before = before.rstrip()
    if previous is not None:
        previous.tail = before + after
    else:
        parent.text = before + after
    parent.remove(element)
