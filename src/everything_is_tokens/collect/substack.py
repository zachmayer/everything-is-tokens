"""The posts on Don't Worry About the Vase, Zvi Mowshowitz's Substack: long posts on AI and policy that quote
and link heavily. Its About page lets anyone republish a post who names him as the author and links back to
it; a document's front matter does both.

Kept as written: headings, lists and their sub-items, quotes, and links with their addresses, less
the parameters that track who shared a link (utm_*, and Substack's r). Dropped: images with their
captions, embedded videos and prediction markets, and sponsors' blurbs. Skipped: posts for paying subscribers;
podcasts, threads and videos; and a post with a kind of embed not listed in EMBEDS, until someone
decides whether that kind holds the author's text.
"""

import json
import re
import time
import urllib.error
from datetime import datetime
from http import HTTPStatus
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import lxml.html

from everything_is_tokens import atomic
from everything_is_tokens.collect import web
from everything_is_tokens.collect.item import Item, url_hash
from everything_is_tokens.collect.markdown import html_to_markdown

SITE = "https://thezvi.substack.com"
DOWNLOADS = Path("outputs/downloads/substack")  # each post as Substack's API gave it; not in git
REQUEST_PAUSE = 1.0  # seconds before each post's download
SITEMAP_POST = re.compile(r"<loc>([^<]+/p/[^<]+)</loc><lastmod>(\d{4}-\d{2}-\d{2})</lastmod>")
HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")
# The classes of the <div>s Substack wraps around what isn't the author's text: an image with its
# caption and buttons, a video, a prediction market's widget, a sponsor's blurb (which the author writes, but
# Zach leaves out: 2027-01-01).
EMBEDS = {"captioned-image-container", "youtube-wrap", "polymarket-embed", "sponsorship-campaign-embed"}
SPONSORED = "The following is sponsored"  # how the line that introduces a sponsor's blurb begins


class UnknownEmbedError(ValueError):
    """A post's body has a <div> whose classes aren't in EMBEDS."""


def changed_since(month: str) -> list[str]:
    """The URLs of the posts that changed since the month began, all its own among them. The sitemap lists
    every post with the day it last changed; it moves as he posts, so it is read live."""
    sitemap = web.get(f"{SITE}/sitemap.xml").decode("utf-8")
    return [url for url, day in SITEMAP_POST.findall(sitemap) if day >= f"{month}-01"]


def fetch(url: str) -> Item | str:
    """The post at a URL, or why it can't be a document."""
    slug = url.rsplit("/", 1)[-1]
    try:
        post = json.loads(download(f"{SITE}/api/v1/posts/{slug}"))
    except urllib.error.HTTPError as error:
        if error.code != HTTPStatus.NOT_FOUND:
            raise
        return "no post at this URL"
    if post.get("canonical_url") != url:
        return "no post at this URL"
    if post["audience"] != "everyone":
        return "for paying subscribers"
    if post["type"] != "newsletter":
        return f"a {post['type']}, not a written post"
    try:
        body = body_markdown(post["body_html"])
    except UnknownEmbedError as unknown:
        return f"an embed of a kind not in EMBEDS: {unknown}"
    return Item(
        domain="commentary",
        source="substack",
        url=url,
        published=datetime.fromisoformat(post["post_date"]),
        license=f"{SITE}/about",
        title=post["title"],
        body=body,
        author=", ".join(byline["name"] for byline in post["publishedBylines"]),
    )


def download(url: str) -> bytes:
    """What's at a URL, kept in outputs/downloads/ so that a rerun reads the same."""
    path = DOWNLOADS / url_hash(url)
    if not path.exists():
        time.sleep(REQUEST_PAUSE)
        atomic.write(path, web.get(url))
    return path.read_bytes()


def body_markdown(body_html: str) -> str:
    """Markdown of a post's body without its embeds, its heading levels renumbered from ##. Raises
    UnknownEmbedError for a <div> that isn't one of EMBEDS: Substack puts the author's text in paragraphs,
    headings, lists and quotes, and everything else in a <div>."""
    root: lxml.html.HtmlElement = lxml.html.fromstring(f"<div>{body_html}</div>")
    while (embed := root.find(".//div")) is not None:
        if embed.classes.isdisjoint(EMBEDS):
            raise UnknownEmbedError(" ".join(sorted(embed.classes)) or "no class")
        line = embed.getprevious()
        if (
            "sponsorship-campaign-embed" in embed.classes
            and line is not None
            and line.text_content().startswith(SPONSORED)
        ):
            line.drop_tree()  # left in, it would call the next section sponsored
        embed.drop_tree()
    levels = sorted({element.tag for element in root.iter(*HEADINGS)})
    for heading in root.iter(*HEADINGS):
        heading.tag = f"h{levels.index(heading.tag) + 2}"
    for link in root.iter("a"):
        if address := link.get("href"):
            link.set("href", without_tracking(address))
    return html_to_markdown(lxml.html.tostring(root, encoding="unicode"))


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
