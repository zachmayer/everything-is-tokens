import json
import urllib.error
from datetime import UTC, datetime, timedelta, timezone
from email.message import Message
from pathlib import Path

import click
import pytest

from everything_is_tokens.collect import collect, substack, web
from everything_is_tokens.collect.item import Item, rejection
from everything_is_tokens.collect.substack import body_markdown, without_tracking

SITE = "https://thezvi.substack.com"
SENTENCE = "Commentary that runs long enough to pass the size check. "
LONG = SENTENCE * 90
IMAGE = (
    '<div class="captioned-image-container"><figure>'
    '<a class="image-link" href="https://substackcdn.com/image/x.png"><div class="image2-inset">'
    '<picture><img src="x.png"></picture><div class="image-link-expand"><button><svg></svg></button></div>'
    '</div></a><figcaption class="image-caption">A chart.</figcaption></figure></div>'
)
VIDEO = '<div class="youtube-wrap"><div class="youtube-inner"><iframe src="https://example.com/v"></iframe></div></div>'


def api_post(slug: str, **changes: str) -> dict[str, object]:
    """A post as Substack's API gives it, with the fields the collector reads."""
    post: dict[str, object] = {
        "canonical_url": f"{SITE}/p/{slug}",
        "audience": "everyone",
        "type": "newsletter",
        "post_date": "2026-11-26T15:01:21.417Z",
        "title": "AI #196: The Return ",
        "body_html": f"<p>{LONG}</p>",
        "publishedBylines": [{"name": "Zvi Mowshowitz"}],
    }
    return post | changes


def serve(
    monkeypatch: pytest.MonkeyPatch,
    folder: Path,
    changed: dict[str, str],
    posts: dict[str, dict[str, object]],
) -> list[str]:
    """Collect into folder, from a Substack whose sitemap lists each slug with the day it last changed and
    whose API has a post for each slug in posts. Returns the list the slugs the API is asked for go in."""
    listed = "".join(
        f"<url><loc>{SITE}/p/{s}</loc><lastmod>{day}</lastmod></url>" for s, day in changed.items()
    )
    asked: list[str] = []

    def get(url: str) -> bytes:
        if url == f"{SITE}/sitemap.xml":
            return f"<urlset><url><loc>{SITE}/about</loc></url>{listed}</urlset>".encode()
        slug = url.removeprefix(f"{SITE}/api/v1/posts/")
        asked.append(slug)
        if slug not in posts:
            raise urllib.error.HTTPError(url, 404, "Not Found", Message(), None)
        return json.dumps(posts[slug]).encode()

    monkeypatch.chdir(folder)
    Path("inputs").mkdir()
    monkeypatch.setattr(web, "get", get)
    monkeypatch.setattr(substack, "REQUEST_PAUSE", 0.0)
    return asked


def test_collect_writes_and_lists_the_months_posts(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    changed = {
        "october": "2026-10-30",  # unchanged since before the month: never read
        "november": "2026-11-26",
        "edited": "2026-11-13",  # an older post, edited in the month
        "december": "2026-12-03",
    }
    posts = {
        "november": api_post("november"),
        "edited": api_post("edited", post_date="2023-12-13T12:44:55.863Z"),
        "december": api_post("december", post_date="2026-12-03T15:29:32.638Z"),
    }
    asked = serve(monkeypatch, tmp_path, changed, posts)
    collect("2026-11")
    assert sorted(asked) == ["december", "edited", "november"]
    file = "commentary_substack_4be12be3d263.md"  # from the URL: its scores are kept under this name
    assert Path("inputs/documents.csv").read_text() == (
        f"domain,source,url,file\ncommentary,substack,{SITE}/p/november,{file}\n"
    )
    assert [document.name for document in Path("inputs/documents").iterdir()] == [file]
    assert Path("inputs/documents", file).read_text() == (
        f"---\nurl: {SITE}/p/november\npublished: 2026-11-26T15:01:21.417000+00:00\nsource: substack\n"
        f"domain: commentary\nlicense: {SITE}/about\nauthors: Zvi Mowshowitz\n---\n\n"
        f"# AI #196: The Return\n\n{LONG.strip()}\n"
    )


def test_a_sponsors_blurb_goes_with_the_line_that_introduces_it() -> None:
    blurb = '<div class="sponsorship-campaign-embed" data-attrs="{}"></div>'
    line = "<p>The following is sponsored, but the opinions are my own:</p>"
    assert substack.body_markdown(f"<p>Before.</p>{line}{blurb}<p>After.</p>").strip() == "Before.\n\nAfter."
    assert substack.body_markdown(f"<p>Before.</p>{blurb}<p>After.</p>").strip() == "Before.\n\nAfter."


def test_a_rerun_downloads_no_post_again_and_keeps_the_documents_written(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    asked = serve(monkeypatch, tmp_path, {"november": "2026-11-26"}, {"november": api_post("november")})
    collect("2026-11")
    (document,) = Path("inputs/documents").iterdir()
    document.write_text("kept")
    collect("2026-11")
    assert asked == ["november"]
    assert document.read_text() == "kept"
    assert document.name in Path("inputs/documents.csv").read_text()


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"audience": "only_paid"}, "for paying subscribers"),
        ({"type": "podcast"}, "a podcast, not a written post"),
        ({"canonical_url": f"{SITE}/p/elsewhere"}, "no post at this URL"),
        ({"body_html": f'<div class="poll"></div><p>{LONG}</p>'}, "an embed of a kind not in EMBEDS: poll"),
        ({"body_html": "<p>Short.</p>"}, "6 bytes, outside [4000, 256000]"),
    ],
)
def test_collect_says_why_it_skips_a_post(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    changes: dict[str, str],
    reason: str,
) -> None:
    serve(monkeypatch, tmp_path, {"a-post": "2026-11-26"}, {"a-post": api_post("a-post", **changes)})
    collect("2026-11")
    assert capsys.readouterr().err == f"skip {SITE}/p/a-post: {reason}\n"
    assert list(Path("inputs/documents").iterdir()) == []


def test_collect_skips_a_post_the_api_no_longer_has(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    serve(monkeypatch, tmp_path, {"gone": "2026-11-26"}, {})
    collect("2026-11")
    assert capsys.readouterr().err == f"skip {SITE}/p/gone: no post at this URL\n"


def test_collect_fails_over_a_lost_table_once_the_other_posts_are_written(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    table = f"<table><tr><td><ul><li>A list</li></ul></td></tr></table><p>{LONG}</p>"
    posts = {"table": api_post("table", body_html=table), "other": api_post("other")}
    serve(monkeypatch, tmp_path, {"table": "2026-11-25", "other": "2026-11-26"}, posts)
    with pytest.raises(click.ClickException, match=f"pandoc lost a table in {SITE}/p/table:"):
        collect("2026-11")
    assert f"{SITE}/p/other" in Path("inputs/documents.csv").read_text()
    assert len(list(Path("inputs/documents").iterdir())) == 1


def item(body: str = LONG, published: datetime = datetime(2026, 11, 15, tzinfo=UTC)) -> Item:
    return Item(
        domain="commentary",
        source="substack",
        url=f"{SITE}/p/example",
        published=published,
        license=f"{SITE}/about",
        title="Example",
        body=body,
        author="Zvi Mowshowitz",
    )


def test_a_document_is_first_published_in_the_month_in_utc() -> None:
    november_30 = datetime(2026, 11, 30, 23, 59, tzinfo=UTC)
    assert rejection(item(published=november_30), "2026-11") is None
    assert rejection(item(published=november_30.astimezone(timezone(timedelta(hours=9)))), "2026-11") is None
    assert "outside 2026-11" in str(rejection(item(published=november_30 + timedelta(minutes=1)), "2026-11"))
    assert "timezone" in str(rejection(item(published=november_30.replace(tzinfo=None)), "2026-11"))


def test_a_document_has_no_images_or_html_outside_code_and_math() -> None:
    assert "image" in str(rejection(item(LONG + "![x](y.png)"), "2026-11"))
    assert rejection(item(LONG + "\n```rust\nlet v = vec![1];\n```"), "2026-11") is None
    assert rejection(item(LONG + " for $1<p$ and $$[\\![x]\\!]$$"), "2026-11") is None


def test_a_document_doesnt_repeat_itself() -> None:
    unique = "\n\n".join(f"Paragraph {i}: {SENTENCE * 5}" for i in range(20))
    assert rejection(item(unique), "2026-11") is None
    doubled = item(f"{unique}\n\n{unique}")
    assert rejection(doubled, "2026-11") == "over 25% of its text repeats an earlier paragraph verbatim"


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
    assert body_markdown(body).splitlines() == [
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
    assert body_markdown("<h3>Part</h3><h4>Section</h4><p>Text.</p>").splitlines() == [
        "## Part",
        "",
        "### Section",
        "",
        "Text.",
    ]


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
    assert without_tracking(address) == expected
