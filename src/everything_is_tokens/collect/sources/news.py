"""News: original reporting and explainers from three openly licensed English-language outlets.

- Global Voices (CC BY 3.0): the WordPress API's posts for the month. The license asks us to credit
  the author, whose name the API hides, so it comes from the author meta tag of the article's page.
- 360info (CC BY 4.0): the WordPress API.
- EFF's Deeplinks blog (CC BY 4.0 for material original to EFF): the posts in EFF's updates listing,
  each read from its page. Skipped too: guest posts, and posts noting other terms for some of their
  material. Calls to action, pull quotes and closing lists of related posts are dropped.

Global Voices' and 360info's posts are read from their WordPress APIs by the URL's slug.

Each outlet's candidates are ordered by sha1(url); outlets take turns, one document each, at most
PER_OUTLET documents per outlet and PER_KEY per author or series (Global Voices' Spotlights). Leading
and trailing editor's notes, bylines, author bios, credits and tip requests are dropped, and so are
images and captions; a table inside a figure stays. Skipped: posts republished from another outlet,
translations, newsletters, the outlets' own announcements. Raw downloads are cached under
outputs/cache/news/, except EFF's listing, which moves as EFF posts; eff.org's robots.txt asks for 30
seconds between requests.
"""

import copy
import html
import json
import re
from collections import Counter
from collections.abc import Iterator
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from itertools import islice
from urllib.parse import urlencode, urljoin

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    classes,
    html_to_markdown,
    http_get,
    month_bounds,
    pace,
    skip,
    url_hash,
)

SOURCE = "news"
DOMAIN = "news"
PER_OUTLET = 17
PER_KEY = 2
PAGE_SIZE = 100  # the WordPress API's maximum
REQUEST_PAUSE = 1.0  # seconds between uncached requests
GLOBAL_VOICES = "https://globalvoices.org/wp-json/wp/v2/posts"
INFO360 = "https://360info.org/wp-json/wp/v2/posts"
EFF_UPDATES = "https://www.eff.org/updates"  # EFF's posts, press releases and events, newest first
EFF_POSTS = "https://www.eff.org/deeplinks/"
EFF_PAUSE = 30.0  # seconds between requests to eff.org: the Crawl-delay its robots.txt asks for
EFF_BODY = (
    '//article[contains(@class, "node--full")]'
    '//div[contains(@class, "field--name-body")]/div[@class="field__items"]/div'
)
# Paragraph classes in a post's body: a call-to-action button, the line under it, and a pull quote,
# which repeats the text.
EFF_EXTRAS = {"take-action", "take-explainer", "pull-quote"}
# Where the buttons of EFF's own announcements lead: donations, its shop, its newsletter.
EFF_ASKS = (
    "https://supporters.eff.org/",
    "https://shop.eff.org/",
    "https://shopeff.org/",
    "https://www.eff.org/effector",
)
# A note that part of a post comes on other terms: EFF's license covers its own material "unless
# otherwise noted".
OTHER_TERMS = re.compile(
    r"Creative Commons(?: Attribution)?[- ](?:Non-?Commercial|No-?Deriv)|\bCC[- ]BY[- ](?:NC|ND)\b"
    r"|all rights reserved|(?:reprinted|republished|reproduced|used) with permission",
    re.IGNORECASE,
)

REPUBLISHED = re.compile(
    r"originally (?:published|appeared)|republished|first (?:published|appeared) (?:in|on|by)"
    r"|content[- ]sharing agreement|content partnership agreement|part of Undertones",
    re.IGNORECASE,
)
OWN_LICENSE_LINE = re.compile(
    r"Originally published under\s*Creative Commons.{0,40}?by\s*360info", re.IGNORECASE
)
NOTE_SPAN = 800  # characters at each end of an article where editors put republishing notes
TAIL_NOTE = re.compile(
    r"contributed (?:reporting|research)|get in touch|\bon Signal\b|reach (?:me|us) at"
    r"|^(?:Correction|Clarification|Update)s?:",
    re.IGNORECASE,
)
SERIES_NOTE = re.compile(r"\bpart of\b.{0,80}\bseries\b", re.IGNORECASE)
BYLINE = re.compile(r"^By [A-Z][^.]{0,80}$")
KEEP = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "blockquote", "table", "pre"}
HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")

type Built = tuple[Item, list[str]] | str  # the item and its author/series keys, or why it was skipped


def text_of(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def republished(text: str) -> bool:
    """A republishing, translation or newsletter note near the start or end of the article."""
    text = text.strip()
    return bool(REPUBLISHED.search(text[:NOTE_SPAN]) or REPUBLISHED.search(text[-NOTE_SPAN:]))


def nodes(root: lxml.html.HtmlElement, path: str) -> list[lxml.html.HtmlElement]:
    return [node for node in root.xpath(path) if isinstance(node, lxml.html.HtmlElement)]


def strings(root: lxml.html.HtmlElement, path: str) -> list[str]:
    return [str(value) for value in root.xpath(path) if isinstance(value, str)]


def formatted_only(element: lxml.html.HtmlElement) -> bool:
    """True when all of a paragraph's text sits inside italics or bold: an editor's note, a credit or
    an author bio rather than reporting."""
    bare = copy.deepcopy(element)
    for inner in nodes(bare, ".//em | .//i | .//strong | .//b"):
        inner.drop_tree()
    return bool(element.text_content().strip()) and not bare.text_content().strip()


def is_note(element: lxml.html.HtmlElement, *, tail: bool) -> bool:
    if element.tag != "p":
        return False
    text = element.text_content().strip()
    return formatted_only(element) or bool(BYLINE.match(text)) or (tail and bool(TAIL_NOTE.search(text)))


def kept_blocks(root: lxml.html.HtmlElement) -> list[lxml.html.HtmlElement]:
    """The article's top-level text blocks: paragraphs, headings, lists, quotes and tables, a figure's
    tables among them. Embeds, promos, pull quotes, images, captions and quotes' original-language
    versions go."""
    blocks = []
    for element in root:
        if not isinstance(element.tag, str):
            continue
        classes = element.get("class") or ""
        if (
            element.tag == "blockquote"
            and "translation" in classes.split()
            and blocks
            and blocks[-1].tag == "blockquote"
        ):
            blocks[-1] = element  # Global Voices quotes the original language, then its translation
        elif element.tag in KEEP and "twitter-tweet" not in classes and "instagram-media" not in classes:
            blocks.append(element)
        elif element.tag == "figure":
            blocks += nodes(element, ".//table")
    blocks = [b for b in blocks if b.text_content().strip()]
    blocks = [b for b in blocks if not b.text_content().strip().lower().startswith("read more:")]
    blocks = [b for b in blocks if not (SERIES_NOTE.search(b.text_content()) and formatted_only(b))]
    while blocks and is_note(blocks[0], tail=False):
        blocks.pop(0)
    while blocks and is_note(blocks[-1], tail=True):
        blocks.pop()
    return blocks


def to_markdown(blocks: list[lxml.html.HtmlElement]) -> str:
    """Markdown with the article's heading levels renumbered from ## and bold dropped from headings."""
    levels = sorted({b.tag for b in blocks if b.tag in HEADINGS})
    for block in blocks:
        if block.tag in HEADINGS:
            block.tag = f"h{levels.index(block.tag) + 2}"
            lxml.etree.strip_tags(block, "strong", "b")
    return html_to_markdown(
        "<div>" + "".join(lxml.html.tostring(b, encoding="unicode") for b in blocks) + "</div>"
    )


def body_from_html(fragment: str) -> str:
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    return to_markdown(kept_blocks(root))


def utc(stamp: str) -> datetime:
    """A WordPress date_gmt (UTC, written without an offset) as a timezone-aware datetime."""
    return datetime.fromisoformat(stamp).replace(tzinfo=UTC)


def wordpress_links(api: str, month: str) -> list[str]:
    """The links of an outlet's posts published in the month."""
    start, end = (f"{bound:%Y-%m-%dT%H:%M:%S}" for bound in month_bounds(month))
    links, page = [], 1
    while True:
        params = {"after": start, "before": end, "per_page": PAGE_SIZE, "page": page}
        query = urlencode({**params, "orderby": "date", "order": "asc", "_fields": "link"})
        batch = json.loads(cached_get(f"{api}?{query}", SOURCE, spacing=REQUEST_PAUSE))
        links += [post["link"] for post in batch]
        if len(batch) < PAGE_SIZE:
            return links
        page += 1


def slug(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]


def wordpress_post(api: str, fields: str, url: str) -> dict | str:
    """The post at url, read from the outlet's WordPress API by its slug, or why there is none."""
    query = urlencode({"slug": slug(url), "_fields": fields})
    posts = json.loads(cached_get(f"{api}?{query}", SOURCE, spacing=REQUEST_PAUSE))
    return next((post for post in posts if post["link"] == url), "no post at this URL")


def wordpress_item(post: dict, license_id: str) -> Item | str:
    if republished(OWN_LICENSE_LINE.sub("", text_of(post["content"]["rendered"]))):
        return "republished, translated or a newsletter"
    title = text_of(post["title"]["rendered"])
    body = body_from_html(post["content"]["rendered"])
    return Item(DOMAIN, SOURCE, post["link"], utc(post["date_gmt"]), license_id, title, body)


def named_authors(page: str) -> tuple[str, ...]:
    """The names in an article page's author meta tags, whitespace collapsed (front matter is one line
    per field)."""
    tags = strings(lxml.html.fromstring(page), '//meta[@name="author"]/@content')
    names = [" ".join(tag.split()) for tag in tags]
    return tuple(name for name in names if name)


def translated(page: str) -> bool:
    """Whether an article page's header credits a translator ("Translated (English) by"): Global Voices
    runs English translations of its other editions' posts, which its API doesn't mark. The cards
    promoting other posts on the page carry those posts' credits, so they don't count."""
    own_credits = '//div[contains(@class, "post-header-credit")]//span[@class="credit-label"]/text()'
    labels = strings(lxml.html.fromstring(page), own_credits)
    return any(label.strip().startswith("Translated") for label in labels)


def global_voices(url: str) -> Built:
    if slug(url).startswith(("support-global-voices", "global-voices-")):
        return "an announcement by the outlet"
    post = wordpress_post(GLOBAL_VOICES, "id,date_gmt,link,title,content,author", url)
    if isinstance(post, str):
        return post
    item = wordpress_item(post, "CC-BY-3.0")
    if isinstance(item, str):
        return item
    # The API hides user names, which the license asks us to credit; the article page shows them.
    page = cached_get(url, SOURCE, spacing=REQUEST_PAUSE).decode("utf-8")
    if translated(page):
        return "a translation of another Global Voices edition's post"
    if not (authors := named_authors(page)):
        return "no author named on its page"
    keys = [f"globalvoices-author:{post['author']}"]
    if series := re.search(r"Spotlight series, “([^”]+)”", text_of(post["content"]["rendered"])):
        keys.append(f"globalvoices-series:{series.group(1)}")
    return replace(item, authors=authors), keys


def info360(url: str) -> Built:
    post = wordpress_post(INFO360, "id,date_gmt,link,title,content,categories", url)
    if isinstance(post, str):
        return post
    item = wordpress_item(post, "CC-BY-4.0")
    if isinstance(item, str):
        return item
    return item, []


def eff_listing(page: str) -> tuple[int, list[tuple[str, datetime]]]:
    """The number of teasers on a page of EFF's updates listing, and the link and listed day of each
    Deeplinks post among them (the rest are events, press releases and the like). A listed day is a
    date in EFF's timezone, written here as midnight UTC."""
    teasers = nodes(lxml.html.fromstring(page), '//article[contains(@class, "node--teaser")]')
    posts = []
    for teaser in teasers:
        link = urljoin(EFF_UPDATES, strings(teaser, './/h3[contains(@class, "node__title")]/a/@href')[0])
        if link.startswith(EFF_POSTS):
            day = "".join(strings(teaser, './/span[@class="node-date"]/text()')).strip(" |\n")
            posts.append((link, datetime.strptime(day, "%B %d, %Y").replace(tzinfo=UTC)))
    return len(teasers), posts


def eff_links(month: str) -> list[str]:
    """The links of EFF's Deeplinks posts listed within a day of the month, newest first. The listing's
    days are EFF's, not UTC's; check() decides by each post's exact time. The listing moves as EFF posts,
    so it is read live, not cached. robots.txt allows /updates?page=, not /deeplinks?page=."""
    start, end = month_bounds(month)
    first, last = start - timedelta(days=1), end + timedelta(days=1)
    links, page = [], 0
    while True:
        pace(SOURCE, EFF_PAUSE)
        shown, posts = eff_listing(http_get(f"{EFF_UPDATES}?{urlencode({'page': page})}").decode("utf-8"))
        links += [link for link, day in posts if first <= day < last]
        if not shown or any(day < first for _, day in posts):
            return list(dict.fromkeys(links))  # a post published while paging repeats one on the next page
        page += 1


def eff_authors(root: lxml.html.HtmlElement) -> list[str]:
    """The names in a post's byline ("By A, B and C"), which marks guest posts with "Guest Author"."""
    byline = " ".join(" ".join(strings(root, '//div[@class="byline"]//text()')).split())
    return [name for name in re.split(r", | and ", byline.removeprefix("By ")) if name]


def link_list(element: lxml.html.HtmlElement) -> bool:
    """A list whose text is all in links, such as the related posts at the end of a post."""
    bare = copy.deepcopy(element)
    for link in nodes(bare, ".//a"):
        link.drop_tree()
    return element.tag in {"ul", "ol"} and not bare.text_content().strip()


def closing_extra(element: lxml.html.HtmlElement) -> bool:
    """What EFF puts after a post's last paragraph: a list of related posts, a note under an asterisk
    ("*Apple is an EFF donor."), an editor's note, or an empty paragraph."""
    text = element.text_content().strip()
    return not text or text.startswith("*") or link_list(element) or is_note(element, tail=True)


def eff_body(body: lxml.html.HtmlElement) -> str:
    """Markdown of a post's body, without calls to action, pull quotes or what follows its last
    paragraph."""
    for extra in [child for child in body.iterchildren("p") if classes(child) & EFF_EXTRAS]:
        extra.drop_tree()
    blocks = [child for child in body if isinstance(child.tag, str)]
    while blocks and closing_extra(blocks[-1]):
        blocks.pop().drop_tree()
    return to_markdown(kept_blocks(body))


def eff(url: str) -> Built:
    root = lxml.html.fromstring(cached_get(url, SOURCE, spacing=EFF_PAUSE).decode("utf-8"))
    if strings(root, '//link[@rel="canonical"]/@href') != [url]:
        return "no post at this URL"
    authors = eff_authors(root)
    if "Guest Author" in authors:
        return "a guest post, which EFF's license doesn't cover"
    body = nodes(root, EFF_BODY)[0]
    if republished(body.text_content()):
        return "republished, translated or a newsletter"
    if OTHER_TERMS.search(body.text_content()):
        return "notes other terms for some of its material"
    buttons = strings(body, './/p[contains(@class, "take-action")]//a/@href')
    if any(button.startswith(EFF_ASKS) for button in buttons):
        return "an announcement by the outlet"
    title = " ".join(strings(root, '//meta[@property="og:title"]/@content')[0].split())
    stamp = strings(root, '//meta[@property="article:published_time"]/@content')[0]
    published = datetime.fromisoformat(stamp).astimezone(UTC)
    item = Item(DOMAIN, SOURCE, url, published, "CC-BY-4.0", title, eff_body(body))
    return item, [f"eff-author:{name}" for name in authors]


def document(url: str) -> Built:
    """The document at an outlet's URL with its author and series keys, or why it can't be one."""
    if url.startswith("https://globalvoices.org/"):
        return global_voices(url)
    if url.startswith("https://360info.org/"):
        return info360(url)
    if url.startswith(EFF_POSTS):
        return eff(url)
    return "not a Global Voices, 360info or EFF Deeplinks URL"


def take_turns(queues: dict[str, list[str]], month: str) -> Iterator[str]:
    """One document per outlet per turn, each outlet in sha1(url) order, within PER_OUTLET and PER_KEY."""
    pending = {name: sorted(queue, key=url_hash) for name, queue in queues.items()}
    taken: Counter[str] = Counter()
    while any(pending.values()):
        for name, queue in pending.items():
            while queue and taken[name] < PER_OUTLET:
                url = queue.pop(0)
                built = document(url)
                if isinstance(built, str):
                    skip(url, built)
                    continue
                item, keys = built
                if reason := check(item, month):
                    skip(url, reason)
                    continue
                if crowded := [key for key in keys if taken[key] >= PER_KEY]:
                    skip(url, f"{PER_KEY} already from {crowded[0]}")
                    continue
                taken.update([name, *keys])
                yield url
                break
            if taken[name] >= PER_OUTLET:
                queue.clear()


def find(month: str, limit: int) -> Iterator[str]:
    queues = {
        "globalvoices": wordpress_links(GLOBAL_VOICES, month),
        "360info": wordpress_links(INFO360, month),
        "eff": eff_links(month),
    }
    yield from islice(take_turns(queues, month), limit)


def fetch(url: str) -> Item | str:
    built = document(url)
    return built if isinstance(built, str) else built[0]
