import json
from datetime import UTC, datetime
from pathlib import Path

import lxml.html
import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import news

LONG = "<p>" + "Reporting that runs long enough to pass the size check. " * 90 + "</p>"


def blocks_text(fragment: str, caption_xpath: str = "") -> list[str]:
    root = lxml.html.fromstring(f"<div>{fragment}</div>")
    return [b.text_content().strip() for b in news.kept_blocks(root, caption_xpath)]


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


def test_kept_blocks_turns_figure_captions_into_paragraphs_without_credits() -> None:
    fragment = (
        "<p>Text.</p>"
        '<figure><img src="x.jpg"><figcaption><span class="caption">A map.</span>'
        '<span class="attribution">Credit: Someone</span></figcaption></figure>'
        '<figure class="wp-block-table"><table><tr><td>cell</td></tr></table></figure>'
        "<p>More text.</p>"
    )
    assert blocks_text(fragment, './/span[@class="caption"]') == ["Text.", "A map.", "cell", "More text."]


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
    text = news.to_markdown(news.kept_blocks(root, ""))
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
    item = news.wordpress_item(post, "CC-BY-4.0", "")
    assert isinstance(item, Item)
    assert item.title == "A \u2018title\u2019"
    assert item.published == datetime(2026, 11, 5, 5, 25, 12, tzinfo=UTC)
    assert "360info" not in item.body
    republished = {**post, "content": {"rendered": "<p><em>Originally published by HKFP.</em></p>" + LONG}}
    assert news.wordpress_item(republished, "CC-BY-4.0", "") == "republished, translated or a newsletter"


def conversation_page(canonical: str, lang: str = "en-US") -> str:
    return (
        f'<html lang="{lang}"><head><link rel="canonical" href="{canonical}" />'
        '<meta property="og:title" content="What are AI chips?" /><meta name="author" content="Ann Lee" />'
        '</head><body><time itemprop="datePublished" datetime="2026-11-24T20:08:14Z"></time>'
        f'<div itemprop="articleBody">{LONG}<div class="slot">ad</div></div></body></html>'
    )


def test_conversation_item_reads_the_article_page() -> None:
    url = "https://theconversation.com/what-are-ai-chips-297128"
    built = news.conversation_item(url, conversation_page(url))
    assert not isinstance(built, str)
    item, keys = built
    assert item.title == "What are AI chips?"
    assert item.published == datetime(2026, 11, 24, 20, 8, 14, tzinfo=UTC)
    assert item.license == "CC-BY-ND-4.0"
    assert "ad" not in item.body.split()
    assert keys == ["conversation-author:Ann Lee"]
    assert news.conversation_item(url, conversation_page(url, "fr")) == "not English"
    elsewhere = conversation_page("https://theconversation.com/other-1")
    assert news.conversation_item(url, elsewhere) == "canonical URL elsewhere"


def test_conversation_urls_keeps_the_months_entries() -> None:
    sitemap = (
        '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        "<url><loc>https://theconversation.com/a-1</loc><lastmod>2026-11-25T13:39:48Z</lastmod></url>"
        "<url><loc>https://theconversation.com/b-2</loc><lastmod>2026-10-31T23:59:59Z</lastmod></url>"
        "</urlset>"
    )
    assert news.conversation_urls(sitemap, "2026-11") == ["https://theconversation.com/a-1"]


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
    article = "https://theconversation.com/what-are-ai-chips-297128"
    responses = {
        f"{api}?slug=a-story&{fields}": json.dumps([post]).encode(),
        f"{api}?slug=moved&{fields}": json.dumps([moved]).encode(),
        article: conversation_page(article).encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    monkeypatch.setattr(news, "REQUEST_PAUSE", 0.0)
    published = datetime(2026, 11, 5, 5, 25, 12, tzinfo=UTC)
    body = news.body_from_html(LONG, "")
    title = "A \u2018story\u2019"
    assert news.fetch(url) == Item("news", "news", url, published, "CC-BY-4.0", title, body)
    assert news.fetch("https://360info.org/moved/") == "no post at this URL"
    conversation = news.fetch(article)
    assert isinstance(conversation, Item)
    assert conversation.title == "What are AI chips?"
    announcement = "https://globalvoices.org/2026/11/02/global-voices-turns-21/"
    assert news.fetch(announcement) == "an announcement by the outlet"
    other = "not a Global Voices, Conversation, ProPublica or 360info URL"
    assert news.fetch("https://example.org/a-story/") == other


def test_narrative_in_graphics_tells_stories_from_chart_notes() -> None:
    chart = '<figure class="graphics-embed"><style>.g{}</style><p>Note: one. Source: two. Three.</p></figure>'
    story = '<figure class="graphics-embed"><p>' + "He arrived. " * 8 + "</p></figure>"
    assert not news.narrative_in_graphics("<p>Text.</p>" + chart)
    assert news.narrative_in_graphics("<p>Text.</p>" + story)


def test_kept_blocks_keeps_translations_of_quotes_not_originals() -> None:
    fragment = (
        "<p>She said:</p><blockquote><p>Bonjour.</p></blockquote>"
        '<blockquote class="translation"><p>Hello.</p></blockquote><p>Then left.</p>'
    )
    assert blocks_text(fragment) == ["She said:", "Hello.", "Then left."]
