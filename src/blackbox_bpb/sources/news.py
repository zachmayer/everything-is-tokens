"""News: original reporting and explainers from four openly licensed English-language outlets.

- Global Voices (CC BY 3.0): the WordPress API's posts for the month.
- The Conversation (CC BY-ND 4.0: we reproduce the text unmodified, minus links and images): the
  English editions' sitemaps, then each article page.
- ProPublica (CC BY-NC-ND 3.0: allowed for this private research set): the WordPress API.
- 360info (CC BY 4.0): the WordPress API.

Each outlet's candidates are ordered by sha1(url); outlets take turns, one document each, at most
PER_OUTLET documents per outlet and PER_KEY per author, series (Global Voices' Spotlights, ProPublica's
series) or 360info's Energy package. Leading and trailing editor's notes, bylines, author bios, credits
and tip requests are dropped; figure captions stay as paragraphs. Skipped: posts republished from
another outlet, translations, newsletters, photo essays, the outlets' own announcements. Raw downloads
are cached under CACHE.
"""

import copy
import hashlib
import html
import json
import re
import sys
import time
from collections import Counter
from collections.abc import Callable, Iterator
from datetime import UTC, datetime
from urllib.parse import urlencode

import lxml.etree
import lxml.html

from blackbox_bpb.collect import CACHE as CACHE_ROOT
from blackbox_bpb.collect import Item, check, html_to_markdown, http_get, month_bounds

DOMAINS = ("news",)

SOURCE = "news"
DOMAIN = "news"
CACHE = CACHE_ROOT / "news"
PER_OUTLET = 15
PER_KEY = 2
PAGE_SIZE = 100  # the WordPress API's maximum
REQUEST_PAUSE = 1.0  # seconds between uncached requests
INFO360_ENERGY = 1425  # 360info's Energy category: its November posts are mostly one package on renewables
GRAPHIC_SENTENCES = 5  # chart notes run to 3 sentences; storytelling graphics to 7 or more
CONVERSATION_EDITIONS = ["us", "uk", "au", "africa", "ca", "global", "nz", "europe"]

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
type Candidate = tuple[str, Callable[[], Built]]


def cached_get(url: str) -> bytes:
    """http_get, cached on disk by sha1(url), pausing before each uncached request."""
    path = CACHE / hashlib.sha1(url.encode()).hexdigest()  # noqa: S324 -- a file name, not security
    if path.exists():
        return path.read_bytes()
    time.sleep(REQUEST_PAUSE)
    data = http_get(url)
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return data


def url_hash(url: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()  # noqa: S324 -- an ordering key, not security


def text_of(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def republished(text: str) -> bool:
    """A republishing, translation or newsletter note near the start or end of the article."""
    text = text.strip()
    return bool(REPUBLISHED.search(text[:NOTE_SPAN]) or REPUBLISHED.search(text[-NOTE_SPAN:]))


def nodes(root: lxml.html.HtmlElement, path: str) -> list[lxml.html.HtmlElement]:
    result = root.xpath(path)
    if not isinstance(result, list):
        msg = f"{path} is not a node set"
        raise TypeError(msg)
    return [node for node in result if isinstance(node, lxml.html.HtmlElement)]


def strings(root: lxml.html.HtmlElement, path: str) -> list[str]:
    result = root.xpath(path)
    if not isinstance(result, list):
        msg = f"{path} is not a node set"
        raise TypeError(msg)
    return [str(value) for value in result if isinstance(value, str)]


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


def kept_blocks(root: lxml.html.HtmlElement, caption_xpath: str) -> list[lxml.html.HtmlElement]:
    """The article's top-level text blocks: paragraphs, headings, lists, quotes, tables, and figure
    captions as paragraphs. Embeds, promos, pull quotes, images and quotes' original-language versions
    go."""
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
            for caption in nodes(element, caption_xpath) if caption_xpath else []:
                paragraph = lxml.html.Element("p")
                paragraph.text = " ".join(caption.text_content().split())
                blocks.append(paragraph)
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


def body_from_html(fragment: str, caption_xpath: str) -> str:
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    return to_markdown(kept_blocks(root, caption_xpath))


def utc(stamp: str) -> datetime:
    """A WordPress date_gmt or an ISO timestamp ending in Z, as UTC."""
    return datetime.fromisoformat(stamp.removesuffix("Z")).replace(tzinfo=UTC)


def wordpress_posts(api: str, month: str, fields: str) -> list[dict]:
    start, end = month_bounds(month)
    posts, page = [], 1
    while True:
        query = urlencode(
            {
                "after": start.strftime("%Y-%m-%dT%H:%M:%S"),
                "before": end.strftime("%Y-%m-%dT%H:%M:%S"),
                "per_page": PAGE_SIZE,
                "page": page,
                "orderby": "date",
                "order": "asc",
                "_fields": fields,
            }
        )
        batch = json.loads(cached_get(f"{api}?{query}"))
        posts += batch
        if len(batch) < PAGE_SIZE:
            return posts
        page += 1


def wordpress_item(post: dict, license_id: str, caption_xpath: str) -> Item | str:
    if republished(OWN_LICENSE_LINE.sub("", text_of(post["content"]["rendered"]))):
        return "republished, translated or a newsletter"
    return Item(
        domain=DOMAIN,
        source=SOURCE,
        url=post["link"],
        published=utc(post["date_gmt"]),
        license=license_id,
        title=text_of(post["title"]["rendered"]),
        body=body_from_html(post["content"]["rendered"], caption_xpath),
    )


def global_voices(month: str) -> list[Candidate]:
    fields = "id,date_gmt,link,title,content,author"
    posts = wordpress_posts("https://globalvoices.org/wp-json/wp/v2/posts", month, fields)

    def build(post: dict) -> Built:
        slug = post["link"].rstrip("/").rsplit("/", 1)[-1]
        if slug.startswith(("support-global-voices", "global-voices-")):
            return "an announcement by the outlet"
        item = wordpress_item(post, "CC-BY-3.0", "")
        if isinstance(item, str):
            return item
        keys = [f"globalvoices-author:{post['author']}"]
        if series := re.search(r"Spotlight series, “([^”]+)”", text_of(post["content"]["rendered"])):
            keys.append(f"globalvoices-series:{series.group(1)}")
        return item, keys

    return [(post["link"], lambda post=post: build(post)) for post in posts]


def narrative_in_graphics(fragment: str) -> bool:
    """True when an embedded graphic holds running prose (not just chart labels and notes), which
    the article's text would then be missing."""
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    lxml.etree.strip_elements(root, "style", "script", with_tail=False)
    graphics = '//figure[contains(@class, "graphics-embed") or contains(@class, "propublica-html")]'
    return any(graphic.text_content().count(". ") >= GRAPHIC_SENTENCES for graphic in nodes(root, graphics))


def propublica(month: str) -> list[Candidate]:
    fields = "id,date_gmt,link,title,content,series,yoast_head_json.author"
    posts = wordpress_posts("https://www.propublica.org/wp-json/wp/v2/posts", month, fields)

    def build(post: dict) -> Built:
        if (
            not post["link"].startswith("https://www.propublica.org/article/")
            or "photo-essay" in post["link"]
        ):
            return "not an article"
        if narrative_in_graphics(post["content"]["rendered"]):
            return "part of the story told inside an interactive graphic"
        item = wordpress_item(post, "CC-BY-NC-ND-3.0", './/span[@class="attribution__caption"]')
        if isinstance(item, str):
            return item
        authors = re.split(r",\s*(?:and\s+)?|\s+and\s+", post.get("yoast_head_json", {}).get("author", ""))
        keys = [f"propublica-author:{a}" for a in authors if a] + [
            f"propublica-series:{s}" for s in post["series"]
        ]
        return item, keys

    return [(post["link"], lambda post=post: build(post)) for post in posts]


def info360(month: str) -> list[Candidate]:
    fields = "id,date_gmt,link,title,content,categories"
    posts = wordpress_posts("https://360info.org/wp-json/wp/v2/posts", month, fields)

    def build(post: dict) -> Built:
        item = wordpress_item(post, "CC-BY-4.0", "")
        if isinstance(item, str):
            return item
        return item, ["360info-energy"] if INFO360_ENERGY in post["categories"] else []

    return [(post["link"], lambda post=post: build(post)) for post in posts]


def conversation_urls(sitemap: str, month: str) -> list[str]:
    """Article URLs in an edition's yearly sitemap last modified in the month."""
    tree = lxml.etree.fromstring(sitemap.encode())
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [
        entry.findtext("s:loc", default="", namespaces=ns)
        for entry in tree.findall("s:url", ns)
        if (entry.findtext("s:lastmod", namespaces=ns) or "").startswith(month)
    ]


def conversation_item(url: str, page: str) -> Built:
    tree = lxml.html.fromstring(page)
    if not (tree.get("lang") or "").startswith("en"):
        return "not English"
    if strings(tree, '//link[@rel="canonical"]/@href') != [url]:
        return "canonical URL elsewhere"
    published = utc(strings(tree, '//time[@itemprop="datePublished"]/@datetime')[0])
    article = nodes(tree, '//div[@itemprop="articleBody"]')[0]
    if republished(article.text_content()):
        return "republished, translated or a newsletter"
    title = strings(tree, '//meta[@property="og:title"]/@content')[0]
    if "podcast" in title.lower() or "/podcast" in url:
        return "a podcast"
    body = to_markdown(kept_blocks(article, './/figcaption//span[@class="caption"]'))
    item = Item(DOMAIN, SOURCE, url, published, "CC-BY-ND-4.0", title, body)
    authors = strings(tree, '//meta[@name="author"]/@content')
    return item, [f"conversation-author:{a}" for a in authors]


def conversation(month: str) -> list[Candidate]:
    year = month[:4]
    urls: set[str] = set()
    for edition in CONVERSATION_EDITIONS:
        sitemap = cached_get(f"https://theconversation.com/{edition}/sitemap_archive_{year}.xml").decode()
        urls.update(conversation_urls(sitemap, month))

    def build(url: str) -> Built:
        return conversation_item(url, cached_get(url).decode())

    return [(url, lambda url=url: build(url)) for url in urls]


OUTLETS: dict[str, Callable[[str], list[Candidate]]] = {
    "globalvoices": global_voices,
    "conversation": conversation,
    "propublica": propublica,
    "360info": info360,
}


def take_turns(queues: dict[str, list[Candidate]], month: str) -> Iterator[Item]:
    """One document per outlet per turn, each outlet in sha1(url) order, within PER_OUTLET and PER_KEY."""
    pending = {name: sorted(queue, key=lambda c: url_hash(c[0])) for name, queue in queues.items()}
    taken: Counter[str] = Counter()
    while any(pending.values()):
        for name, queue in pending.items():
            while queue and taken[name] < PER_OUTLET:
                url, build = queue.pop(0)
                built = build()
                if isinstance(built, str):
                    print(f"skip {url}: {built}", file=sys.stderr)
                    continue
                item, keys = built
                if reason := check(item, month):
                    print(f"skip {url}: {reason}", file=sys.stderr)
                    continue
                if crowded := [key for key in keys if taken[key] >= PER_KEY]:
                    print(f"skip {url}: {PER_KEY} already from {crowded[0]}", file=sys.stderr)
                    continue
                taken.update([name, *keys])
                yield item
                break
            if taken[name] >= PER_OUTLET:
                queue.clear()


def collect(month: str, limit: int) -> Iterator[Item]:  # noqa: ARG001 -- the caller stops at limit
    yield from take_turns({name: outlet(month) for name, outlet in OUTLETS.items()}, month)
