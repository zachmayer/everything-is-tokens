from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import fiction
from everything_is_tokens.collect.sources.fiction import (
    NOT_ORIGINAL_NOTE,
    authors,
    clean,
    fetch,
    is_credit,
    kind,
    ordered,
)


def page(
    *,
    url: str = "http://scp-wiki.wikidot.com/a-tale",
    tags: tuple[str, ...] = ("tale",),
    rating: int | None = 20,
    translation_of: str | None = None,
    roles: tuple[tuple[str, str], ...] = (("SUBMITTER", "Someone"),),
) -> dict:
    return {
        "url": url,
        "wikidotInfo": {
            "title": "A Tale",
            "category": "_default",
            "rating": rating,
            "tags": list(tags),
            "createdAt": "2026-11-03T04:05:06.000Z",
            "createdBy": {"name": "Creator"},
        },
        "attributions": [{"type": role, "user": {"name": name}} for role, name in roles],
        "translationOf": {"url": translation_of} if translation_of else None,
    }


def test_kind_stories_and_articles() -> None:
    assert kind(page()) == "story"
    assert kind(page(tags=("goi-format",))) == "story"
    assert kind(page(tags=("scp", "euclid"))) == "article"
    assert kind(page(url="http://backrooms-wiki.wikidot.com/level-9", tags=("level",))) == "article"
    assert kind(page(url="http://wanderers-library.wikidot.com/x", tags=())) == "story"


def test_kind_rejects_non_originals_and_non_fiction() -> None:
    assert kind(page(translation_of="http://scp-jp.wikidot.com/a-tale")) is None
    assert kind(page(tags=("scp", "international"))) is None
    assert kind(page(tags=("level", "rewritten"))) is None
    assert kind(page(roles=(("AUTHOR", "A"), ("TRANSLATOR", "B")))) is None
    fragment = page()
    fragment["wikidotInfo"]["category"] = "fragment"
    assert kind(fragment) is None
    assert kind(page(tags=("artwork",))) is None
    assert kind(page(url="http://wanderers-library.wikidot.com/hub", tags=("hub",))) is None


def test_authors_prefers_attributions() -> None:
    assert authors(page(roles=(("AUTHOR", "A"), ("AUTHOR", "B")))) == ["A", "B"]
    assert authors(page(roles=())) == ["Creator"]


def test_ordered_puts_survivors_first_and_drops_negative() -> None:
    low = page(url="http://scp-wiki.wikidot.com/low", rating=3)
    high = page(url="http://scp-wiki.wikidot.com/high", rating=12)
    negative = page(url="http://scp-wiki.wikidot.com/neg", rating=-4)
    unrated = page(url="http://scp-wiki.wikidot.com/unrated", rating=None)
    assert [p["url"] for p in ordered([low, negative, high])] == [high["url"], low["url"]]
    assert ordered([unrated]) == [unrated]


HTML = """<html><body><div id="page-content">
<div class="page-rate-widget-box"><span class="number">+22</span></div>
<div class="authorbox"><table><tr><td>By: Someone</td></tr></table></div>
<div style="display: none"><div class="code"><pre>/* Theme By Liryn */</pre></div></div>
<p><em>Word Count: 234 (est. 1 min)</em></p>
<p>The tape recorder clicked on.<sup class="footnoteref"><a href="#footnote-1">1</a></sup></p>
<p>Ten<sup>3</sup> forms.</p>
<p><sup>✎ word count: 10.5k words</sup></p>
<ul><li>{$one}.</li></ul>
<p>Room {$number} was empty.</p>
<p>To: <span class="wiki-email">ten.pcs|erpuaeb.c#ten.pcs|erpuaeb.c</span></p>
<div class="collapsible-block">
<div class="collapsible-block-folded"><a class="collapsible-block-link">+ Open the file</a></div>
<div class="collapsible-block-unfolded" style="display:none">
<div class="collapsible-block-unfolded-link"><a class="collapsible-block-link">- Close the file</a></div>
<div class="collapsible-block-content"><p>Inside the file was a smaller file.</p></div>
</div></div>
<div class="collapsible-block">
<div class="collapsible-block-folded"><a class="collapsible-block-link">+ Author's Notes</a></div>
<div class="collapsible-block-unfolded" style="display:none">
<div class="collapsible-block-content"><p>Thanks to my critics. Original page by Elder.</p></div>
</div></div>
<div class="colmod-block"><ul><li class="folded"><ul><li>_</li></ul>
<div class="colmod-link-top"><a href="javascript:;">+ Proceed to correspondence</a></div>
<div class="colmod-content"><p>From the desk of the director.</p></div>
</li></ul></div>
<p>This tale was written by <span class="printuser"><a href="/user:someone">Someone</a></span>.</p>
<p>Article written by Someone</p>
<p>&laquo; SCP-1 | SCP-2 | SCP-3 &raquo;</p>
<div class="licensebox"><p>Cite this page as: by Someone. Licensed under CC BY-SA.</p>
<div class="footnotes-footer">
<div class="footnote-footer">1. The recorder was older than the site.</div>
</div>
</div>
<hr />
</div></body></html>"""


def test_clean_keeps_story_and_drops_boilerplate() -> None:
    markdown, removed = clean(HTML, ["Someone"])
    for kept in (
        "The tape recorder clicked on.\n",
        "Ten\u00b3 forms.\n\nRoom  was empty.\n\nTo: c.beaupre@scp.net\n",
        "Inside the file was a smaller file.\n\nFrom the desk of the director.\n",
        "The recorder was older than the site.",
    ):
        assert kept in markdown
    for gone in (
        "+22",
        "Someone",
        "Liryn",
        "Word Count",
        "Open the file",
        "Close the file",
        "Notes",
        "SCP-2",
        "Proceed",
        "word count",
        "{$",
        "\\_",
    ):
        assert gone not in markdown
    assert not markdown.endswith("-")
    assert NOT_ORIGINAL_NOTE.search(removed)


def test_is_credit_needs_a_name_and_a_credit_word() -> None:
    assert is_credit("Written by Heck Tech", ["Heck_Tech"])
    assert not is_credit("Dr Kostring: Y'alright?", ["Dr Kostring"])
    assert not is_credit("Written by someone else", ["Heck_Tech"])
    assert not is_credit("by Heck_Tech " + "story " * 100, ["Heck_Tech"])


def test_not_original_note() -> None:
    assert NOT_ORIGINAL_NOTE.search("Rewritten by XRaggiX")
    assert NOT_ORIGINAL_NOTE.search("French-to-English checked by a friend")
    assert not NOT_ORIGINAL_NOTE.search("The contract is rewritten nightly.")


# Crom's answer for one page, as served.
CROM_PAGE = (
    '{"data":{"page":{"url":"http://scp-wiki.wikidot.com/a-tale","wikidotInfo":{"title":"A Tale",'
    '"category":"_default","rating":22,"tags":["tale"],"createdAt":"2026-11-03T04:05:06.000Z",'
    '"createdBy":{"name":"Someone"}},"attributions":[{"type":"AUTHOR","user":{"name":"Someone"}}],'
    '"translationOf":null}}}'
)
CROM_UNKNOWN = (
    '{"data":{"page":{"url":"http://scp-wiki.wikidot.com/a-tale","wikidotInfo":null,"attributions":[],'
    '"translationOf":null}}}'
)
# The same page with no one to credit: no attributions, no creator on record.
CROM_UNSIGNED = CROM_PAGE.replace('"createdBy":{"name":"Someone"}', '"createdBy":null').replace(
    '"attributions":[{"type":"AUTHOR","user":{"name":"Someone"}}]', '"attributions":[]'
)


def saved_answers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, crom: str, html: str) -> list[str]:
    """Serve Crom's answer and the Wikidot page from saved copies, into an empty cache; returns the
    pages requested."""
    requested: list[str] = []

    def wikidot(url: str) -> bytes:
        requested.append(url)
        return html.encode()

    monkeypatch.setattr(fiction, "http_get", lambda _url, _headers: crom.encode())
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "pace", lambda *_: None)
    monkeypatch.setattr(collect, "http_get", wikidot)
    return requested


def test_fetch_builds_the_page_crom_describes(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    story = HTML.replace(" Original page by Elder.", "")
    requested = saved_answers(monkeypatch, tmp_path, CROM_PAGE, story)
    url = "https://scp-wiki.wikidot.com/a-tale"
    published = datetime(2026, 11, 3, 4, 5, 6, tzinfo=UTC)
    body = clean(story, ["Someone"])[0]
    item = Item("fiction", "fiction", url, published, "CC-BY-SA-3.0", "A Tale", body, authors=("Someone",))
    assert fetch(url) == item
    assert fetch("http://scp-wiki.wikidot.com/a-tale") == fetch(url)
    assert requested == [url]  # the page is fetched once, then read from the cache


def test_fetch_says_why_a_url_is_not_a_document(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    saved_answers(monkeypatch, tmp_path, CROM_PAGE, HTML)
    assert fetch("https://scp-wiki.wikidot.com/a-tale") == "credits name a rewrite or translation"
    assert "not a page on" in str(fetch("https://scp-jp.wikidot.com/a-tale"))
    saved_answers(monkeypatch, tmp_path, CROM_UNKNOWN, HTML)
    assert fetch("https://scp-wiki.wikidot.com/a-tale") == "a page Crom doesn't know"
    saved_answers(monkeypatch, tmp_path, CROM_UNSIGNED, HTML)
    assert fetch("https://scp-wiki.wikidot.com/a-tale") == "no author to credit"
