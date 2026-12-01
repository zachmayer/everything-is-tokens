import json
from datetime import UTC, datetime
from pathlib import Path

import lxml.html
import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import news

LONG = "<p>" + "Reporting that runs long enough to pass the size check. " * 90 + "</p>"


def blocks_text(fragment: str) -> list[str]:
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    return [b.text_content().strip() for b in news.kept_blocks(root)]


def test_kept_blocks_drops_notes_bios_embeds_and_promos() -> None:
    fragment = (
        "<p><em>This post is part of Global Voices\u2019 Spotlight series.</em></p>"
        '<div class="wp-caption"><img src="x.jpg"><p>Photo by someone. CC BY</p></div>'
        "<p>First real paragraph.</p>"
        '<blockquote class="twitter-tweet"><p>a tweet</p></blockquote>'
        "<blockquote><p>A real quote.</p></blockquote>"
        "<p><strong>Read more: another story</strong></p>"
        "<p><em>This article is part of our State of the Arts series.</em></p>"
        "<p>Last real paragraph.</p>"
        "<p><strong>Jane Doe</strong><em> is a professor.</em></p>"
        "<p>Mollie Simon contributed research.</p>"
    )
    assert blocks_text(fragment) == ["First real paragraph.", "A real quote.", "Last real paragraph."]


def test_kept_blocks_keeps_a_figures_tables_but_not_its_caption() -> None:
    fragment = (
        "<p>Text.</p>"
        '<figure><img src="x.jpg"><figcaption><span class="caption">A map.</span>'
        '<span class="attribution">Credit: Someone</span></figcaption></figure>'
        '<figure class="wp-block-table"><table><tr><td>cell</td></tr></table></figure>'
        "<p>More text.</p>"
    )
    assert blocks_text(fragment) == ["Text.", "cell", "More text."]


def test_formatted_only_tells_notes_from_reporting() -> None:
    note = lxml.html.fromstring("<p><em>Editor\u2019s note:</em> <strong>see below</strong></p>")
    reporting = lxml.html.fromstring("<p>She said <em>no</em>.</p>")
    styled = lxml.html.fromstring('<p><span style="font-weight: 400;">Plain text.</span></p>')
    assert news.formatted_only(note)
    assert not news.formatted_only(reporting)
    assert not news.formatted_only(styled)


def test_republished_looks_only_near_the_ends() -> None:
    middle = "x" * news.NOTE_SPAN
    assert news.republished("This article was originally published by HKFP." + middle * 2)
    assert news.republished(middle * 2 + "This story was originally published by Raiz Climatica.")
    assert not news.republished(middle + "commentary was republished through websites" + middle)


def test_to_markdown_renumbers_headings_and_keeps_typography() -> None:
    typography = "\u201cQuoted\u201d 2026\u20132027 \u2014 it\u2019s\u2026"
    root = lxml.html.fromstring(
        f"<div><h5><strong>Different words</strong></h5><p>{typography}<br>next</p></div>"
    )
    text = news.to_markdown(news.kept_blocks(root))
    assert text.splitlines() == [
        "## Different words",
        "",
        "\u201cQuoted\u201d 2026\u20132027 \u2014 it\u2019s\u2026",
        "next",
    ]


def test_wordpress_item_skips_republished_posts_but_not_360info_license_line() -> None:
    post = {
        "link": "https://360info.org/a/",
        "date_gmt": "2026-11-05T05:25:12",
        "title": {"rendered": "A &#8216;title&#8217;"},
        "content": {
            "rendered": LONG + "<p><i>Originally published under </i><a href='x'><i>Creative Commons "
            "Attribution 4.0</i></a><i> by </i><a href='y'><i>360info</i></a><i>™.</i></p>"
        },
    }
    item = news.wordpress_item(post, "CC-BY-4.0")
    assert isinstance(item, Item)
    assert item.title == "A \u2018title\u2019"
    assert item.published == datetime(2026, 11, 5, 5, 25, 12, tzinfo=UTC)
    assert "360info" not in item.body
    republished = {**post, "content": {"rendered": "<p><em>Originally published by HKFP.</em></p>" + LONG}}
    assert news.wordpress_item(republished, "CC-BY-4.0") == "republished, translated or a newsletter"


def built(url: str, keys: list[str]) -> news.Built:
    item = Item(
        news.DOMAIN, news.SOURCE, url, datetime(2026, 11, 2, tzinfo=UTC), "CC-BY-4.0", "T", "word " * 900
    )
    return item, keys


def test_take_turns_alternates_outlets_within_caps(monkeypatch: pytest.MonkeyPatch) -> None:
    documents = {f"https://a.example/{n}": built(f"https://a.example/{n}", ["a-author"]) for n in range(5)}
    documents |= {f"https://b.example/{n}": built(f"https://b.example/{n}", [f"b-{n}"]) for n in range(5)}
    documents["https://b.example/gone"] = "a podcast"
    monkeypatch.setattr(news, "PER_OUTLET", 3)
    monkeypatch.setattr(news, "document", documents.__getitem__)
    queues = {host: [url for url in documents if host in url] for host in ("a.example", "b.example")}
    urls = list(news.take_turns(queues, "2026-11"))
    hosts = [url.split("/")[2] for url in urls]
    assert hosts == ["a.example", "b.example", "a.example", "b.example", "b.example"]
    assert urls == list(news.take_turns(queues, "2026-11"))


def test_fetch_reads_a_post_from_its_outlets_api_by_slug(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    url = "https://360info.org/a-story/"
    post = {
        "id": 1,
        "date_gmt": "2026-11-05T05:25:12",
        "link": url,
        "title": {"rendered": "A &#8216;story&#8217;"},
        "content": {"rendered": LONG},
        "categories": [],
    }
    api = "https://360info.org/wp-json/wp/v2/posts"
    fields = "_fields=id%2Cdate_gmt%2Clink%2Ctitle%2Ccontent%2Ccategories"
    moved = {**post, "link": "https://360info.org/2026/moved/"}
    responses = {
        f"{api}?slug=a-story&{fields}": json.dumps([post]).encode(),
        f"{api}?slug=moved&{fields}": json.dumps([moved]).encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    monkeypatch.setattr(news, "REQUEST_PAUSE", 0.0)
    published = datetime(2026, 11, 5, 5, 25, 12, tzinfo=UTC)
    body = news.body_from_html(LONG)
    title = "A \u2018story\u2019"
    assert news.fetch(url) == Item("news", "news", url, published, "CC-BY-4.0", title, body)
    assert news.fetch("https://360info.org/moved/") == "no post at this URL"
    announcement = "https://globalvoices.org/2026/11/02/global-voices-turns-21/"
    assert news.fetch(announcement) == "an announcement by the outlet"
    other = "not a Global Voices or 360info URL"
    assert news.fetch("https://theconversation.com/what-are-ai-chips-297128") == other
    assert news.fetch("https://www.propublica.org/article/trump-tariff-refunds-corporate-bonuses") == other


GLOBAL_VOICES_POST = (
    "https://globalvoices.org/2026/11/06/venezuela-welcomes-opposition-leader-maria-corina-machado-home/"
)
# That post's page as served, cut to the head's charset, title and author tags.
GLOBAL_VOICES_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta property="og:title" content="Venezuela welcomes opposition leader Mar\u00eda Corina Machado home" />
<meta name="author" content="\u00d3scar Calles" />
</head>
<body></body>
</html>
"""


def serve_global_voices(monkeypatch: pytest.MonkeyPatch, cache: Path, page: str) -> None:
    """Serve GLOBAL_VOICES_POST from Global Voices' API, and page as its article page, into an empty
    cache."""
    url = GLOBAL_VOICES_POST
    post = {
        "id": 1,
        "date_gmt": "2026-11-06T06:00:36",
        "link": url,
        "title": {"rendered": "Venezuela welcomes opposition leader Mar\u00eda Corina Machado home"},
        "content": {"rendered": LONG},
        "author": 7,
    }
    fields = "_fields=id%2Cdate_gmt%2Clink%2Ctitle%2Ccontent%2Cauthor"
    responses = {
        f"{news.GLOBAL_VOICES}?slug={news.slug(url)}&{fields}": json.dumps([post]).encode(),
        url: page.encode(),
    }
    monkeypatch.setattr(collect, "CACHE", cache)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    monkeypatch.setattr(news, "REQUEST_PAUSE", 0.0)


def test_global_voices_credits_the_author_its_page_names(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    serve_global_voices(monkeypatch, tmp_path / "signed", GLOBAL_VOICES_PAGE)
    built = news.document(GLOBAL_VOICES_POST)
    assert not isinstance(built, str)
    item, keys = built
    assert item.authors == ("\u00d3scar Calles",)
    assert item.body == news.body_from_html(LONG)
    assert keys == ["globalvoices-author:7"]
    unsigned = GLOBAL_VOICES_PAGE.replace('<meta name="author" content="\u00d3scar Calles" />\n', "")
    serve_global_voices(monkeypatch, tmp_path / "unsigned", unsigned)
    assert news.fetch(GLOBAL_VOICES_POST) == "no author named on its page"
    credit = "<span class='credit-label'>Translated (English) by</span><a href='#'>Laura</a>"
    serve_global_voices(
        monkeypatch, tmp_path / "translated", GLOBAL_VOICES_PAGE.replace("<body>", f"<body>{credit}")
    )
    assert news.fetch(GLOBAL_VOICES_POST) == "a translation of another Global Voices edition's post"


def test_named_authors_collapses_whitespace_and_skips_empty_tags() -> None:
    tags = '<meta name="author" content=" Jane\n Doe " /><meta name="author" content=" " />'
    assert news.named_authors(f"<html><head>{tags}</head></html>") == ("Jane Doe",)


def test_kept_blocks_keeps_translations_of_quotes_not_originals() -> None:
    fragment = (
        "<p>She said:</p><blockquote><p>Bonjour.</p></blockquote>"
        '<blockquote class="translation"><p>Hello.</p></blockquote><p>Then left.</p>'
    )
    assert blocks_text(fragment) == ["She said:", "Hello.", "Then left."]
