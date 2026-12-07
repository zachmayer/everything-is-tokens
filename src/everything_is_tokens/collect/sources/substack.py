"""Commentary: every post of the month from one author's Substack.

- Don't Worry About the Vase, by Zvi Mowshowitz (thezvi.substack.com): long posts on AI and policy
  that quote and link heavily. Its About page lets anyone republish a post who names him as the
  author and links back to it; the front matter does both.

The publication's sitemap lists its posts with the day each last changed, so a month's posts are among
those changed since the month began. Each is read from Substack's post API by its slug. The sitemap
moves as he posts, so it is read live; the posts are cached under outputs/cache/substack/.

Kept as written: headings, lists and their sub-items, quotes, and links with their addresses, less
the parameters that track who shared a link (utm_*, and Substack's r). Dropped: images with their
captions, and embedded videos and prediction markets. Skipped: posts for paying subscribers;
podcasts, threads and videos; and a post with a kind of embed not listed in EMBEDS, until someone
decides whether that kind holds the author's text.
"""

import json
import re
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from urllib.parse import urlsplit, urlunsplit

import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    classes,
    html_to_markdown,
    http_get,
    month_days,
    remove,
    skip,
    url_hash,
)

SOURCE = "substack"
DOMAIN = "commentary"
REQUEST_PAUSE = 1.0  # seconds between uncached requests


@dataclass(frozen=True)
class Publication:
    site: str  # its address, without a trailing slash
    author: str  # whom its terms ask us to name
    terms: str  # the page that allows republishing


PUBLICATIONS = (
    Publication("https://thezvi.substack.com", "Zvi Mowshowitz", "https://thezvi.substack.com/about"),
)
SITEMAP_POST = re.compile(r"<loc>([^<]+/p/[^<]+)</loc><lastmod>(\d{4}-\d{2}-\d{2})</lastmod>")
HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")
# The classes of the <div>s Substack wraps around what isn't the author's text: an image with its
# caption and buttons, a video, a prediction market's widget.
EMBEDS = {"captioned-image-container", "youtube-wrap", "polymarket-embed"}


class UnknownEmbedError(ValueError):
    """A post's body has a <div> whose classes aren't in EMBEDS."""


def sitemap_posts(sitemap: str) -> list[tuple[str, str]]:
    """Each post in a publication's sitemap: its URL and the day (YYYY-MM-DD) it last changed."""
    return SITEMAP_POST.findall(sitemap)


def slug(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]


def without_tracking(address: str) -> str:
    """The address without the parameters that track who shared it: utm_*, and r on a Substack."""
    parts = urlsplit(address)
    on_substack = (parts.hostname or "").endswith("substack.com")
    tracks = [
        pair.startswith("utm_") or (on_substack and pair.partition("=")[0] == "r")
        for pair in parts.query.split("&")
    ]
    if not any(tracks):
        return address
    kept = [pair for pair, tracked in zip(parts.query.split("&"), tracks, strict=True) if not tracked]
    return urlunsplit(parts._replace(query="&".join(kept)))


def body_markdown(body_html: str) -> str:
    """Markdown of a post's body without its embeds, its heading levels renumbered from ##. Raises
    UnknownEmbedError for a <div> that isn't one of EMBEDS: Substack puts the author's text in paragraphs,
    headings, lists and quotes, and everything else in a <div>."""
    root = lxml.html.fromstring(f"<div>{body_html}</div>")
    while (embed := root.find(".//div")) is not None:
        if not classes(embed) & EMBEDS:
            raise UnknownEmbedError(" ".join(sorted(classes(embed))) or "no class")
        remove(embed)
    levels = sorted({element.tag for element in root.iter(*HEADINGS)})
    for heading in root.iter(*HEADINGS):
        heading.tag = f"h{levels.index(heading.tag) + 2}"
    for link in root.iter("a"):
        if address := link.get("href"):
            link.set("href", without_tracking(address))
    return html_to_markdown(lxml.html.tostring(root, encoding="unicode"), links=True)


def post_item(publication: Publication, url: str, post: dict) -> Item | str:
    """The API's post as a document, or why it can't be one."""
    if post.get("canonical_url") != url:
        return "no post at this URL"
    if post["audience"] != "everyone":
        return "for paying subscribers"
    if post["type"] != "newsletter":
        return f"a {post['type']}, not a written post"
    published = datetime.fromisoformat(post["post_date"])
    try:
        body = body_markdown(post["body_html"])
    except UnknownEmbedError as unknown:
        return f"an embed of a kind not in EMBEDS: {unknown}"
    return Item(DOMAIN, SOURCE, url, published, publication.terms, post["title"], body, (publication.author,))


def fetch(url: str) -> Item | str:
    publication = next((found for found in PUBLICATIONS if url.startswith(f"{found.site}/p/")), None)
    if publication is None:
        return "not a post of a listed publication"
    api = f"{publication.site}/api/v1/posts/{slug(url)}"
    data = cached_get(api, SOURCE, spacing=REQUEST_PAUSE, missing_ok=True)
    return post_item(publication, url, json.loads(data)) if data else "no post at this URL"


def find(month: str, limit: int) -> Iterator[str]:
    first_day, _ = month_days(month)
    taken = 0
    for publication in PUBLICATIONS:
        sitemap = http_get(f"{publication.site}/sitemap.xml").decode("utf-8")
        changed = [url for url, day in sitemap_posts(sitemap) if day >= first_day]
        for url in sorted(changed, key=url_hash):
            item = fetch(url)
            if reason := item if isinstance(item, str) else check(item, month):
                skip(url, reason)
                continue
            if taken == limit:  # the documents are every post of the month: never a silent cut
                msg = f"{publication.site} has more than {limit} posts in {month}: raise --limit"
                raise ValueError(msg)
            taken += 1
            yield url
