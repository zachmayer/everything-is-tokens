"""Transcribed spoken debate and questioning (domain "dialogue") from three sub-sources:

- UK Parliament committee oral evidence (committees-api.parliament.uk): sessions held and published
  in the month; at most 2 per committee.
- UK Hansard (hansard-api.parliament.uk): Commons Chamber, Westminster Hall and Lords Chamber debate
  items from the month's sitting days; one per title.
- US Congressional Record (govinfo.gov package and granule files, no API key): House and Senate floor
  proceedings with at least two Members speaking; one per title.

A URL's session, debate or granule is read from the same sources by the id in it.

The first round yields about 40% committee evidence, 30% Hansard and 30% Congressional Record of
`limit`; later rounds fill from whichever sub-source still has documents. Each document is one
session or debate item, whole; one too long for a document is skipped. Material that was not
spoken (Congressional Record bill texts and letters, Hansard divisions and column numbers,
editorial italics, cover pages) is dropped."""

import base64
import json
import re
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime
from itertools import chain, islice
from typing import Any
from zoneinfo import ZoneInfo

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    http_get,
    in_month,
    month_bounds,
    skip,
    url_hash,
)

SOURCE = "dialogue"
DOMAIN = "dialogue"
OPEN_PARLIAMENT = "https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/"
COMMITTEES_API = "https://committees-api.parliament.uk/api"
HANSARD_API = "https://hansard-api.parliament.uk"
GOVINFO = "https://www.govinfo.gov"
MODS = "{http://www.loc.gov/mods/v3}"
SHARES = {"committee": 0.4, "hansard": 0.3, "crec": 0.3}
PER_COMMITTEE = 2
MIN_SPEAKERS = 3
MAX_LABEL = 80  # a longer first span is prose, not a speaker label
HANSARD_SECTIONS = {"Commons": ("Debate", "WestHall"), "Lords": ("Debate",)}
# Hansard item tags kept: spoken paragraphs, quotations read out, and (when attributed) the
# question or motion a Lords item opens with. Headings, amendments, procedure and dates go.
HANSARD_SPOKEN = {"hs_Para", "hs_para", "hs_parafo", "Question", "hs_Question"}
HANSARD_QUOTES = {"hs_brev", "hs_quote", "hs_quotefo"}
HANSARD_ATTRIBUTED = {"hs_TabledBy"}
CREC_SPEAKER = re.compile(
    r"^ {2}(?P<name>(?:Mr|Ms|Mrs|Miss|Dr)\. [A-Z][A-Za-z'\-]*[A-Z](?: [A-Z]{2,})*"
    r"(?: of [A-Z][A-Za-z]*(?: [A-Z][A-Za-z]*)*)?"
    r"|The (?:[A-Z]+ )*[A-Z]{2,}(?: pro tempore)?(?: \([^)]*\))?)\. (?P<text>.*)$"
)
CREC_CENTERED = 10  # indent of centered titles
CREC_QUOTE = 600  # longest inserted run kept as a quotation, in characters
UTF8 = lxml.html.HTMLParser(encoding="utf-8")
CREC_NOISE = re.compile(r"^\s*(?:\[\[Page [^\]]*\]\]|\{time\}.*|_+)\s*$")

# A speaker turn: (label, paragraphs). Label None marks a "## heading" (paragraphs[0] is its text);
# "" marks narration before anyone speaks.
Turn = tuple[str | None, list[str]]


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[\u200b\ufeff]", "", text)).strip()


def text_of(element: lxml.etree._Element) -> str:
    return clean(str(element.xpath("string()")))


def prune(turns: list[Turn]) -> list[Turn]:
    """Drop empty paragraphs and turns."""
    kept = [(speaker, [p for p in paragraphs if p]) for speaker, paragraphs in turns]
    return [(speaker, paragraphs) for speaker, paragraphs in kept if paragraphs]


def render(turns: list[Turn]) -> str:
    """Turns as "**Name:** text" paragraphs and "## Heading" lines, the whole debate: one too long for
    a document fails check()."""
    blocks: list[str] = []
    for speaker, paragraphs in turns:
        if speaker is None:
            block = f"## {paragraphs[0]}"
        elif speaker:
            block = f"**{speaker}:** " + "\n\n".join(paragraphs)
        else:
            block = "\n\n".join(paragraphs)
        blocks.append(block)
    while blocks and blocks[-1].startswith("## "):
        blocks.pop()
    return "\n\n".join(blocks)


def speakers(turns: list[Turn]) -> int:
    """Distinct speakers, counting "Mr A (Seat) (Party)" and "Mr A" as one."""
    return len({re.sub(r"\s*\(.*", "", speaker) for speaker, _ in turns if speaker})


def as_item(url: str, published: datetime, license_id: str, title: str, turns: list[Turn]) -> Item | str:
    """The session or debate as an Item, or why it can't be one: fewer than MIN_SPEAKERS speakers."""
    if speakers(turns) < MIN_SPEAKERS:
        return f"{speakers(turns)} speakers"
    return Item(DOMAIN, SOURCE, url, published, license_id, title, render(turns))


def accepted(url: str, month: str) -> Item | None:
    """The document at url when it is one passing check(); otherwise None, saying why."""
    item = fetch(url)
    if isinstance(item, str):
        skip(url, item)
        return None
    if (reason := check(item, month)) is not None:
        skip(url, reason)
        return None
    return item


# UK Parliament committee oral evidence


def committee_speaker(block: lxml.etree._Element, text: str) -> Turn | None:
    """The turn a paragraph opens when its first span (after any question number) is "Name:"."""
    spans = [text_of(child) for child in block]
    label = next((span for span in spans if span and not re.fullmatch(r"Q?\d*", span)), "")
    prefix, _, rest = text.partition(label) if label else (text, "", "")
    if label.endswith(":") and len(label) <= MAX_LABEL and re.fullmatch(r"(?:Q?\d+)?\s*", prefix):
        return label[:-1].strip(), [rest.strip()]
    return None


def drop_footnotes(tree: lxml.etree._Element) -> None:
    """Remove editorial footnotes and their [1] markers."""
    for element in list(tree.iter("a", "div")):
        anchor = element.get("href") or element.get("id") or ""
        if isinstance(element, lxml.html.HtmlElement) and re.match(r"#?_ftn\d", anchor):
            element.drop_tree()


def committee_turns(html: str) -> list[Turn]:
    """Turns of an oral evidence transcript (Aspose-generated XHTML). A turn starts at a paragraph
    whose first span is a "Name:" label; the cover page, panel headings, witness lists and
    editorial footnotes go."""
    tree = lxml.html.fromstring(html.encode(), parser=UTF8)
    drop_footnotes(tree)
    turns: list[Turn] = []
    after_heading = False
    cover = True
    for block in tree.iter("p", "li"):
        parent = block.getparent()
        text = text_of(block)
        if (block.tag == "p" and parent is not None and parent.tag == "li") or not text:
            continue
        if after_heading:  # the witness names under "Examination of witnesses"
            after_heading = False
            continue
        heading = re.fullmatch(r"Examination of witness(?:es)?", text, flags=re.IGNORECASE)
        if heading or text.endswith(" made representations."):
            if cover:  # "Members present:" and the like were cover-page labels, not speakers
                turns.clear()
                cover = False
            after_heading = bool(heading)
        elif re.match(r"Witness(?:es)?: ", text):
            continue
        elif turn := committee_speaker(block, text):
            turns.append(turn)
        elif turns:
            turns[-1][1].append(text)
    return prune(turns)


def committee_urls(month: str) -> Iterator[str]:
    start, end = month_bounds(month)
    sessions: list[dict[str, Any]] = []
    while True:
        url = (
            f"{COMMITTEES_API}/OralEvidence?StartDate={start:%Y-%m-%d}&EndDate={end:%Y-%m-%d}"
            f"&Take=100&Skip={len(sessions)}"
        )
        page = json.loads(cached_get(url, SOURCE))
        sessions += page["items"]
        if not page["items"] or len(sessions) >= page["totalResults"]:
            break
    candidates: list[tuple[str, int]] = []  # (url, committee id)
    for session in sessions:
        spoken = session["activityStartDate"] or session["meetingDate"]
        if not (spoken and session["publicationDate"] and session["document"]):
            continue
        if in_month(utc(spoken), month) and in_month(utc(session["publicationDate"]), month):
            url = f"https://committees.parliament.uk/oralevidence/{session['id']}/html/"
            candidates.append((url, session["committees"][0]["id"]))
    taken: Counter[int] = Counter()
    bodies: set[str] = set()  # a session can be listed twice with the same transcript
    for url, committee in sorted(candidates, key=lambda candidate: url_hash(candidate[0])):
        if taken[committee] >= PER_COMMITTEE:
            continue
        item = accepted(url, month)
        if item is None:
            continue
        if item.body in bodies:
            skip(url, "same transcript as an earlier session")
            continue
        taken[committee] += 1
        bodies.add(item.body)
        yield url


def committee_item(url: str, session_id: str) -> Item | str:
    session = json.loads(cached_get(f"{COMMITTEES_API}/OralEvidence/{session_id}", SOURCE))
    if not (session["publicationDate"] and session["document"]):
        return "no published transcript"
    document = json.loads(cached_get(f"{COMMITTEES_API}/OralEvidence/{session_id}/Document/Html", SOURCE))
    turns = committee_turns(base64.b64decode(document["data"]).decode("utf-8-sig"))
    businesses = session["committeeBusinesses"]
    topic = f": {businesses[0]['title']}" if businesses else ""
    title = f"{session['committees'][0]['name']}, oral evidence{topic}"
    return as_item(url, utc(session["publicationDate"]), OPEN_PARLIAMENT, title, turns)


def utc(timestamp: str) -> datetime:
    """A naive UK timestamp from the Parliament APIs, in UTC."""
    return datetime.fromisoformat(timestamp).replace(tzinfo=ZoneInfo("Europe/London")).astimezone(UTC)


# UK Hansard


def hansard_paragraphs(value: str, *, quote: bool) -> list[str]:
    """Paragraphs of one Hansard contribution's HTML; none when it is all italics (editorial notes
    such as "Question agreed to." or "indicated assent.")."""
    fragment = lxml.html.fragment_fromstring(value or "<span></span>", create_parent="div")
    for marker in fragment.xpath('.//span[contains(@class, "column-number")]'):
        marker.drop_tree()
    for br in fragment.iter("br"):
        br.tail = "\n" + (br.tail or "")
    roman = lxml.html.fragment_fromstring(lxml.html.tostring(fragment, encoding="unicode"))
    for italic in roman.xpath(".//em | .//i"):
        italic.drop_tree()
    if not re.search(r"\w", roman.text_content()):
        return []
    lines = [clean(line) for line in fragment.text_content().split("\n")]
    return [f"> {line}" if quote else line for line in lines if line]


def hansard_turns(debate: dict[str, Any]) -> list[Turn]:
    turns: list[Turn] = []
    for entry in debate["Items"]:
        tag, speaker = entry["HRSTag"], entry["AttributedTo"]
        kept = tag in HANSARD_SPOKEN | HANSARD_QUOTES or (tag in HANSARD_ATTRIBUTED and speaker)
        if entry["ItemType"] != "Contribution" or not kept:
            continue
        paragraphs = hansard_paragraphs(entry["Value"], quote=tag in HANSARD_QUOTES)
        if speaker:
            turns.append((clean(speaker), paragraphs))
        elif turns:
            turns[-1][1].extend(paragraphs)
    for child in debate["ChildDebates"]:
        turns.append((None, [clean(child["Overview"]["Title"])]))
        turns += hansard_turns(child)
    return prune(turns)


def hansard_times(debate: dict[str, Any]) -> list[str]:
    """Every time stamped in the debate and its children: Commons timecodes, Lords "HH:MM:SS"
    timestamps on the sitting date."""
    date = debate["Overview"]["Date"][:10]
    times = [
        entry["Timecode"] or f"{date}T{entry['Value']}"
        for entry in debate["Items"]
        if entry["Timecode"]
        or (entry["ItemType"] == "Timestamp" and re.fullmatch(r"\d\d:\d\d:\d\d", entry["Value"] or ""))
    ]
    return times + [time for child in debate["ChildDebates"] for time in hansard_times(child)]


def hansard_candidates(month: str) -> list[tuple[str, str]]:
    """(url, title) of each top-level debate item, and of each department's oral questions, on the
    month's sitting days."""
    start, _ = month_bounds(month)
    candidates = []
    for house, sections in HANSARD_SECTIONS.items():
        url = f"{HANSARD_API}/overview/calendar.json?year={start.year}&month={start.month}&house={house}"
        days = json.loads(cached_get(url, SOURCE))
        for day in days:
            date = day["ItemDate"][:10]
            for section in sections:
                url = f"{HANSARD_API}/overview/sectiontrees.json?date={date}&house={house}"
                trees = json.loads(cached_get(f"{url}&section={section}", SOURCE))
                for tree in trees:
                    nodes = tree["SectionTreeItems"]
                    roots = {node["Id"] for node in nodes if node["ParentId"] is None}
                    questions = {
                        node["Id"]
                        for node in nodes
                        if node["ParentId"] in roots and clean(node["Title"]) == "Oral Answers to Questions"
                    }
                    for node in nodes:
                        top = node["ParentId"] in roots and node["Id"] not in questions
                        if top or node["ParentId"] in questions:
                            title = clean(node["Title"])
                            slug = re.sub(r"[^A-Za-z0-9]", "", title)
                            url = f"https://hansard.parliament.uk/{house}/{date}/debates/{node['ExternalId']}/{slug}"
                            candidates.append((url, title))
    return candidates


def hansard_urls(month: str) -> Iterator[str]:
    seen: set[str] = set()
    for url, title in sorted(hansard_candidates(month), key=lambda candidate: url_hash(candidate[0])):
        if title.lower() not in seen and accepted(url, month) is not None:
            seen.add(title.lower())
            yield url


def hansard_item(url: str, debate_id: str) -> Item | str:
    debate = json.loads(cached_get(f"{HANSARD_API}/debates/debate/{debate_id}.json", SOURCE))
    turns = hansard_turns(debate)
    published = utc(max(hansard_times(debate), default=debate["Overview"]["Date"]))
    return as_item(url, published, OPEN_PARLIAMENT, clean(debate["Overview"]["Title"]), turns)


# US Congressional Record


def crec_paragraphs(html: str) -> list[tuple[int, str]]:
    """(indent, text) of each paragraph of a Congressional Record granule's preformatted text,
    hard-wrapped lines joined. Spoken paragraphs are indented 2 spaces, inserted material 6 to 9
    (its wrapped lines 5), centered titles 10 or more."""
    text = str(lxml.html.fromstring(html.encode(), parser=UTF8).xpath("string()"))
    text = text.replace("``", "\u201c").replace("''", "\u201d")
    lines = text.split("\n")
    start = next(
        (i + 1 for i, line in enumerate(lines) if line.startswith("From the Congressional Record")), 0
    )
    paragraphs: list[tuple[int, str]] = []
    for line in lines[start:]:
        if not line.strip() or CREC_NOISE.match(line):
            continue
        if re.match(r" {2}\S| {6,}", line) or not paragraphs:
            paragraphs.append((len(line) - len(line.lstrip(" ")), line.strip()))
        else:
            indent, joined = paragraphs[-1]
            glue = "" if re.search(r"[A-Za-z]-$", joined) else " "
            paragraphs[-1] = (indent, joined + glue + line.strip())
    return paragraphs


def crec_turns(html: str) -> list[Turn]:
    """Turns of a Congressional Record granule. A spoken paragraph opens a turn when it starts with
    "Mr. NAME." or "The PRESIDING OFFICER."; a short run of inserted material inside a turn (a
    quotation) stays as a block quote, a longer one (bill text, letters) and centered titles go."""
    turns: list[Turn] = []
    inserted: list[str] = []
    for indent, text in [*crec_paragraphs(html), (2, "")]:
        if indent >= CREC_CENTERED:
            continue
        if indent > 2:  # noqa: PLR2004 -- the spoken indent
            inserted.append(text)
            continue
        if turns and sum(map(len, inserted)) <= CREC_QUOTE:
            turns[-1][1].extend(f"> {quote}" for quote in inserted)
        inserted = []
        match = CREC_SPEAKER.match(f"  {text}")
        if match:
            turns.append((match["name"], [match["text"]]))
        elif turns:
            turns[-1][1].append(text)
        else:
            turns.append(("", [text]))
    return prune(turns)


def crec_granules(package: str) -> dict[str, tuple[str, datetime]]:
    """(title, publication date) of each House and Senate granule of a daily issue with two or more
    Members speaking, by URL."""
    mods = lxml.etree.fromstring(cached_get(f"{GOVINFO}/metadata/pkg/{package}/mods.xml", SOURCE))
    # a calendar date in Washington, kept as that day at 00:00 UTC (utc() would read it as London time)
    ingested = datetime.fromisoformat(mods.findtext(f"{MODS}extension/{MODS}dateIngested") or "").replace(
        tzinfo=UTC
    )
    granules = {}
    for granule in mods.iterfind(f"{MODS}relatedItem[@type='constituent']"):
        extension = granule.find(f"{MODS}extension")
        if extension is None or extension.findtext(f"{MODS}granuleClass") not in {"HOUSE", "SENATE"}:
            continue
        if len(extension.findall(f"{MODS}congMember[@role='SPEAKING']")) < 2:  # noqa: PLR2004 -- a dialogue
            continue
        url = f"{GOVINFO}/content/pkg/{package}/html/{extension.findtext(f'{MODS}accessId')}.htm"
        granules[url] = (clean(granule.findtext(f"{MODS}titleInfo/{MODS}title") or ""), ingested)
    return granules


def crec_urls(month: str) -> Iterator[str]:
    sitemap = http_get(f"{GOVINFO}/sitemap/CREC_{month[:4]}_sitemap.xml").decode()  # grows all year
    packages = sorted(set(re.findall(rf"CREC-{month}-\d\d", sitemap)))
    candidates = [(url, title) for package in packages for url, (title, _) in crec_granules(package).items()]
    seen: set[str] = set()
    for url, title in sorted(candidates, key=lambda candidate: url_hash(candidate[0])):
        if title.lower() not in seen and accepted(url, month) is not None:
            seen.add(title.lower())
            yield url


def crec_item(url: str, package: str) -> Item | str:
    granules = crec_granules(package)
    if url not in granules:
        return "not a House or Senate debate with two or more Members speaking"
    title, published = granules[url]
    turns = crec_turns(cached_get(url, SOURCE).decode())
    return as_item(url, published, "public-domain", title, turns)


def find(month: str, limit: int) -> Iterator[str]:
    streams = {"committee": committee_urls(month), "hansard": hansard_urls(month), "crec": crec_urls(month)}
    shares = [islice(stream, round(limit * SHARES[name])) for name, stream in streams.items()]
    yield from islice(chain(*shares, *streams.values()), limit)


def fetch(url: str) -> Item | str:
    if match := re.fullmatch(r"https://committees\.parliament\.uk/oralevidence/(\d+)/html/", url):
        return committee_item(url, match[1])
    if match := re.fullmatch(
        r"https://hansard\.parliament\.uk/(?:Commons|Lords)/[\d-]+/debates/([\w-]+)/\w+", url
    ):
        return hansard_item(url, match[1])
    if match := re.fullmatch(r"https://www\.govinfo\.gov/content/pkg/(CREC-[\d-]+)/html/[\w-]+\.htm", url):
        return crec_item(url, match[1])
    return "not a committee oral evidence, Hansard debate or Congressional Record URL"
