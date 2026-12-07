import json
import urllib.error
from datetime import UTC, datetime
from email.message import Message
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import substack

SITE = "https://thezvi.substack.com"
POST = f"{SITE}/p/ai-196-the-return"
LONG = "<p>" + "Commentary that runs long enough to pass the size check. " * 90 + "</p>"
IMAGE = (
    '<div class="captioned-image-container"><figure>'
    '<a class="image-link" href="https://substackcdn.com/image/x.png"><div class="image2-inset">'
    '<picture><img src="x.png"></picture><div class="image-link-expand"><button><svg></svg></button></div>'
    '</div></a><figcaption class="image-caption">A chart.</figcaption></figure></div>'
)
VIDEO = '<div class="youtube-wrap"><div class="youtube-inner"><iframe src="https://example.com/v"></iframe></div></div>'


def api_post(**changes: str) -> dict[str, str]:
    """A post as Substack's API gives it, with the fields the collector reads."""
    post = {
        "canonical_url": POST,
        "audience": "everyone",
        "type": "newsletter",
        "post_date": "2026-11-26T15:01:21.417Z",
        "title": "AI #196: The Return ",
        "body_html": LONG,
    }
    return post | changes


def serve(monkeypatch: pytest.MonkeyPatch, cache: Path, posts: dict[str, dict[str, str]]) -> list[str]:
    """Answer the post API from posts, by slug, with a 404 for any other slug. Returns the list the
    slugs asked for are added to."""
    asked: list[str] = []

    def get(url: str) -> bytes:
        slug = url.removeprefix(f"{SITE}/api/v1/posts/")
        asked.append(slug)
        if slug not in posts:
            raise urllib.error.HTTPError(url, 404, "Not Found", Message(), None)
        return json.dumps(posts[slug]).encode()

    monkeypatch.setattr(collect, "CACHE", cache)
    monkeypatch.setattr(collect, "http_get", get)
    monkeypatch.setattr(substack, "REQUEST_PAUSE", 0.0)
    return asked


def test_body_markdown_keeps_headings_lists_quotes_and_links_and_drops_embeds() -> None:
    body = (
        f'<p>Opening, with <a href="{SITE}/p/earlier?r=67wny">an earlier post</a> and '
        '<a href="https://example.com/story?utm_source=substack&amp;id=7&amp;utm_medium=email">a story</a>'
        f".</p>{IMAGE}<h4>Table of Contents</h4>"
        f'<ol><li><p><a href="{SITE}/i/1/first">First.</a> A summary.</p></li></ol>'
        "<h4>First</h4>"
        '<blockquote><p><a href="https://x.com/someone/status/1">Someone</a>: A claim.<br>Its second line.'
        "</p><p>More.</p></blockquote>"
        f"<ul><li><p>A point.</p><ul><li><p>A sub-point.</p></li></ul></li></ul>{VIDEO}<p>Closing.</p>"
    )
    assert substack.body_markdown(body).splitlines() == [
        f"Opening, with [an earlier post]({SITE}/p/earlier) and [a story](https://example.com/story?id=7).",
        "",
        "## Table of Contents",
        "",
        f"1.  [First.]({SITE}/i/1/first) A summary.",
        "",
        "## First",
        "",
        "> [Someone](https://x.com/someone/status/1): A claim.",
        "> Its second line.",
        ">",
        "> More.",
        "",
        "- A point.",
        "",
        "  - A sub-point.",
        "",
        "Closing.",
    ]


def test_body_markdown_renumbers_two_heading_levels_from_the_second() -> None:
    assert substack.body_markdown("<h3>Part</h3><h4>Section</h4><p>Text.</p>").splitlines() == [
        "## Part",
        "",
        "### Section",
        "",
        "Text.",
    ]


def test_body_markdown_refuses_an_embed_it_doesnt_know() -> None:
    with pytest.raises(substack.UnknownEmbedError, match="pullquote"):
        substack.body_markdown('<p>Text.</p><div class="pullquote"><p>Text again.</p></div>')


@pytest.mark.parametrize(
    ("address", "expected"),
    [
        (f"{SITE}/p/x?r=67wny", f"{SITE}/p/x"),
        ("https://other.substack.com/p/x?r=1&utm_source=y&keep=2", "https://other.substack.com/p/x?keep=2"),
        ("https://example.com/a?utm_source=x#part", "https://example.com/a#part"),
        (
            "https://example.com/?r=1&utm_medium=email",
            "https://example.com/?r=1",
        ),  # r tracks only on Substack
        ("https://example.com/watch?v=abc&t=1s", "https://example.com/watch?v=abc&t=1s"),
    ],
)
def test_without_tracking_cuts_only_the_parameters_that_track(address: str, expected: str) -> None:
    assert substack.without_tracking(address) == expected


def test_fetch_reads_a_post_from_the_api_by_its_slug(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    serve(monkeypatch, tmp_path, {"ai-196-the-return": api_post()})
    item = substack.fetch(POST)
    assert isinstance(item, Item)
    assert (item.domain, item.source, item.url) == ("commentary", "substack", POST)
    assert item.published == datetime(2026, 11, 26, 15, 1, 21, 417000, tzinfo=UTC)
    assert (item.license, item.authors) == (f"{SITE}/about", ("Zvi Mowshowitz",))
    assert collect.check(item, "2026-11") is None
    rendered = collect.render(item)
    assert "\nauthors: Zvi Mowshowitz\n---\n\n# AI #196: The Return\n\nCommentary that runs" in rendered


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"audience": "only_paid"}, "for paying subscribers"),
        ({"type": "podcast"}, "a podcast, not a written post"),
        ({"canonical_url": f"{SITE}/p/moved"}, "no post at this URL"),
        (
            {"body_html": '<div class="poll-embed"></div>' + LONG},
            "an embed of a kind not in EMBEDS: poll-embed",
        ),
    ],
)
def test_fetch_says_why_a_post_cant_be_a_document(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, changes: dict[str, str], reason: str
) -> None:
    serve(monkeypatch, tmp_path, {"ai-196-the-return": api_post(**changes)})
    assert substack.fetch(POST) == reason


def test_fetch_refuses_other_sites_and_missing_posts(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    serve(monkeypatch, tmp_path, {})
    assert substack.fetch("https://example.substack.com/p/a-post") == "not a post of a listed publication"
    assert substack.fetch(f"{SITE}/p/never-written") == "no post at this URL"


def test_find_takes_the_posts_changed_since_the_month_began_that_were_published_in_it(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def entry(slug: str, day: str) -> str:
        return f"<url><loc>{SITE}/p/{slug}</loc><lastmod>{day}</lastmod></url>"

    sitemap = (
        f"<urlset><url><loc>{SITE}/about</loc></url>"
        + entry("october", "2026-10-30")  # unchanged since before the month: never read
        + entry("november", "2026-11-26")
        + entry("edited", "2026-11-13")  # an older post, edited in the month
        + entry("december", "2026-12-03")
        + "</urlset>"
    )
    posts = {
        "november": api_post(canonical_url=f"{SITE}/p/november"),
        "edited": api_post(canonical_url=f"{SITE}/p/edited", post_date="2023-12-13T12:44:55.863Z"),
        "december": api_post(canonical_url=f"{SITE}/p/december", post_date="2026-12-03T15:29:32.638Z"),
    }
    asked = serve(monkeypatch, tmp_path, posts)
    monkeypatch.setattr(substack, "http_get", {f"{SITE}/sitemap.xml": sitemap.encode()}.__getitem__)
    assert list(substack.find("2026-11", 50)) == [f"{SITE}/p/november"]
    assert sorted(asked) == ["december", "edited", "november"]
    assert list(substack.find("2026-12", 50)) == [f"{SITE}/p/december"]
    with pytest.raises(ValueError, match="more than 0 posts in 2026-11"):  # never a silent cut
        list(substack.find("2026-11", 0))
