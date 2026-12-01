"""News: original reporting and explainers from four openly licensed English-language outlets.

- Global Voices (CC BY 3.0): the WordPress API's posts for the month.
- The Conversation (CC BY-ND 4.0: we reproduce the text unmodified, minus links and images): the
  English editions' sitemaps, then each article page.
- ProPublica (CC BY-NC-ND 3.0: allowed for this private research set): the WordPress API.
- 360info (CC BY 4.0): the WordPress API.

A WordPress outlet's post is read from its API by the URL's slug.

Each outlet's candidates are ordered by sha1(url); outlets take turns, one document each, at most
PER_OUTLET documents per outlet and PER_KEY per author or series (Global Voices' Spotlights, ProPublica's
series). Leading and trailing editor's notes, bylines, author bios, credits
and tip requests are dropped; figure captions stay as paragraphs. Skipped: posts republished from
another outlet, translations, newsletters, photo essays, the outlets' own announcements. Raw downloads
are cached under outputs/cache/news/.
"""

import copy
import html
import json
import re
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime
from itertools import islice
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

DOMAINS = ("news",)

SOURCE = "news"
DOMAIN = "news"
PER_OUTLET = 15
PER_KEY = 2
PAGE_SIZE = 100  # the WordPress API's maximum
REQUEST_PAUSE = 1.0  # seconds between uncached requests
GRAPHIC_SENTENCES = 5  # chart notes run to 3 sentences; storytelling graphics to 7 or more
CONVERSATION_EDITIONS = ["us", "uk", "au", "africa", "ca", "global", "nz", "europe"]
GLOBAL_VOICES = "https://globalvoices.org/wp-json/wp/v2/posts"
PROPUBLICA = "https://www.propublica.org/wp-json/wp/v2/posts"
INFO360 = "https://360info.org/wp-json/wp/v2/posts"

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


def wordpress_item(post: dict, license_id: str, caption_xpath: str) -> Item | str:
    if republished(OWN_LICENSE_LINE.sub("", text_of(post["content"]["rendered"]))):
        return "republished, translated or a newsletter"
    title = text_of(post["title"]["rendered"])
    body = body_from_html(post["content"]["rendered"], caption_xpath)
    return Item(DOMAIN, SOURCE, post["link"], utc(post["date_gmt"]), license_id, title, body)


def global_voices(url: str) -> Built:
    if slug(url).startswith(("support-global-voices", "global-voices-")):
        return "an announcement by the outlet"
    post = wordpress_post(GLOBAL_VOICES, "id,date_gmt,link,title,content,author", url)
    if isinstance(post, str):
        return post
    item = wordpress_item(post, "CC-BY-3.0", "")
    if isinstance(item, str):
        return item
    keys = [f"globalvoices-author:{post['author']}"]
    if series := re.search(r"Spotlight series, “([^”]+)”", text_of(post["content"]["rendered"])):
        keys.append(f"globalvoices-series:{series.group(1)}")
    return item, keys


def narrative_in_graphics(fragment: str) -> bool:
    """True when an embedded graphic holds running prose (not just chart labels and notes), which
    the article's text would then be missing."""
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    lxml.etree.strip_elements(root, "style", "script", with_tail=False)
    graphics = '//figure[contains(@class, "graphics-embed") or contains(@class, "propublica-html")]'
    return any(graphic.text_content().count(". ") >= GRAPHIC_SENTENCES for graphic in nodes(root, graphics))


def propublica(url: str) -> Built:
    if not url.startswith("https://www.propublica.org/article/") or "photo-essay" in url:
        return "not an article"
    post = wordpress_post(PROPUBLICA, "id,date_gmt,link,title,content,series,yoast_head_json.author", url)
    if isinstance(post, str):
        return post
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


def info360(url: str) -> Built:
    post = wordpress_post(INFO360, "id,date_gmt,link,title,content,categories", url)
    if isinstance(post, str):
        return post
    item = wordpress_item(post, "CC-BY-4.0", "")
    if isinstance(item, str):
        return item
    return item, []


def conversation_urls(sitemap: str, month: str) -> list[str]:
    """Article URLs in an edition's yearly sitemap last modified in the month."""
    tree = lxml.etree.fromstring(sitemap.encode())
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [
        entry.findtext("s:loc", default="", namespaces=ns)
        for entry in tree.findall("s:url", ns)
        if (entry.findtext("s:lastmod", namespaces=ns) or "").startswith(month)
    ]


def conversation_month(month: str) -> list[str]:
    """Article URLs in the English editions' sitemaps last modified in the month."""
    urls: set[str] = set()
    for edition in CONVERSATION_EDITIONS:
        # Not cached: the year's sitemap grows every month.
        sitemap = http_get(f"https://theconversation.com/{edition}/sitemap_archive_{month[:4]}.xml").decode()
        urls.update(conversation_urls(sitemap, month))
    return list(urls)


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


def conversation(url: str) -> Built:
    return conversation_item(url, cached_get(url, SOURCE, spacing=REQUEST_PAUSE).decode())


def document(url: str) -> Built:
    """The document at an outlet's URL with its author and series keys, or why it can't be one."""
    if url.startswith("https://globalvoices.org/"):
        return global_voices(url)
    if url.startswith("https://theconversation.com/"):
        return conversation(url)
    if url.startswith("https://www.propublica.org/"):
        return propublica(url)
    if url.startswith("https://360info.org/"):
        return info360(url)
    return "not a Global Voices, Conversation, ProPublica or 360info URL"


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
        "conversation": conversation_month(month),
        "propublica": wordpress_links(PROPUBLICA, month),
        "360info": wordpress_links(INFO360, month),
    }
    yield from islice(take_turns(queues, month), limit)


def fetch(url: str) -> Item | str:
    built = document(url)
    return built if isinstance(built, str) else built[0]
