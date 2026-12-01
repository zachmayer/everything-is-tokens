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
    other = "not a Global Voices, 360info or EFF Deeplinks URL"
    assert news.fetch("https://theconversation.com/what-are-ai-chips-297128") == other
    assert news.fetch("https://www.propublica.org/article/trump-tariff-refunds-corporate-bonuses") == other
    event = "https://www.eff.org/event/navigating-our-digital-future-technology-trust-and-connection"
    assert news.fetch(event) == other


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
# That post's header credits as served, without avatars.
OWN_CREDITS = """<div class="postmeta post-header-credit" id="post-header-credit">\
<div class="avatar-credits-container"><div class="contributor"><div class="contributor-name">\
<span class="credit-label">Written by</span>\
<a href="https://globalvoices.org/author/oscar-calles/" class="user-link">\u00d3scar Calles</a>\
</div></div></div></div>"""
# The header credits of a post translated from Global Voices' French edition, as served, without avatars.
TRANSLATED_CREDITS = """<div class="postmeta post-header-credit" id="post-header-credit">\
<div class="avatar-credits-container"><div class="contributor"><div class="contributor-name">\
<span class="credit-label">Written (Fran\u00e7ais) by</span>\
<a href="https://fr.globalvoices.org/author/jean-sovon/" class="user-link">Jean Sovon</a></div></div>\
<div class="contributor"><div class="contributor-name">\
<span class="credit-label">Translated (English) by</span>\
<a href="https://globalvoices.org/author/laura-dunne/" class="user-link">Laura</a></div></div></div></div>"""
# A card promoting another translated post, as served on November's article pages, without its image.
TRANSLATED_CARD = """<div class="gv-promo-card-container">\
<article class="gv-promo-card-dense gv-promo-card gv-post-promo-card"><div class="gv-promo-card-text">\
<h3 class="post-title"><a href="https://globalvoices.org/2026/11/29/\
justice-reforms-advance-in-courts-but-stall-at-the-top-in-senegal/" rel="bookmark">\
Justice reforms advance in courts, but stall at the top in Senegal</a></h3>\
<div class="postmeta gv-promo-meta post-promo-credits"><div class="text-credits-container">\
<div class="text-credits-section"><span class="credit-label">Written by</span> \
<a href="https://fr.globalvoices.org/author/jean-sovon/" class="user-link">Jean Sovon</a></div>\
<div class="text-credits-section"><span class="credit-label">Translated by</span> \
<a href="https://globalvoices.org/author/laura-dunne/" class="user-link">Laura</a></div></div></div>\
<div class="gv-promo-meta"><span class="datestamp" title="29 _11 2026">2 days ago</span></div></div>\
</article></div>"""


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
    translated = GLOBAL_VOICES_PAGE.replace("<body>", f"<body>{TRANSLATED_CREDITS}")
    serve_global_voices(monkeypatch, tmp_path / "translated", translated)
    assert news.fetch(GLOBAL_VOICES_POST) == "a translation of another Global Voices edition's post"


def test_global_voices_ignores_translators_credited_on_other_posts_cards(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Every article page carries cards promoting other posts, translations among them; their credits
    aren't the post's."""
    page = GLOBAL_VOICES_PAGE.replace("<body>", f"<body>{OWN_CREDITS}{TRANSLATED_CARD}")
    serve_global_voices(monkeypatch, tmp_path, page)
    built = news.document(GLOBAL_VOICES_POST)
    assert not isinstance(built, str)
    assert built[0].authors == ("\u00d3scar Calles",)


def test_named_authors_collapses_whitespace_and_skips_empty_tags() -> None:
    tags = '<meta name="author" content=" Jane\n Doe " /><meta name="author" content=" " />'
    assert news.named_authors(f"<html><head>{tags}</head></html>") == ("Jane Doe",)


def test_kept_blocks_keeps_translations_of_quotes_not_originals() -> None:
    fragment = (
        "<p>She said:</p><blockquote><p>Bonjour.</p></blockquote>"
        '<blockquote class="translation"><p>Hello.</p></blockquote><p>Then left.</p>'
    )
    assert blocks_text(fragment) == ["She said:", "Hello.", "Then left."]


EFF_POST = "https://www.eff.org/deeplinks/2026/11/justice-department-wants-give-patent-trolls-more-power"
# That post's page as served, cut to the head's charset, author, canonical link, title and time; the
# byline; three of the body's paragraphs (shortened), a heading and a quote; the closing series note
# and link to the previous post; and, after the post, its issues and a related post's teaser.
EFF_PAGE = """<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8" />
<meta name="author" content="Joe Mullin" />
<link rel="canonical"
href="https://www.eff.org/deeplinks/2026/11/justice-department-wants-give-patent-trolls-more-power" />
<meta property="og:title" content="The Justice Department Wants To Give Patent Trolls More Power\u00a0" />
<meta property="article:published_time" content="2026-11-17T13:08:00-08:00" />
</head>
<body>
<div class="panel-pane pane-page-title">
<h1>The Justice Department Wants To Give Patent Trolls More Power\u00a0</h1></div>
<div class="panel-pane pane-eff-author">
<div class="byline">By <a href="/about/staff/joe-mullin">Joe Mullin</a></div>\
<div class="date">November 17, 2026</div>
</div>
<article role="article" class="node node--blog node--promoted node--full node--blog--full">
<div class="node__content">
<div class="eff-translation-links"></div><div class="field field--name-body field--type-text-with-summary \
field--label-hidden"><div class="field__items"><div class="field__item even">\
<p><span>A patent on one feature of a smartphone shouldn\u2019t give the patent owner the power to threaten
the existence of the entire product line. But that is exactly the leverage patent trolls want\u2014and the
current administration is helping them to get it. </span></p>
<h3><b>Protection Against Patent Trolls</b></h3>
<p><span>At EFF, we </span><a href="https://www.eff.org/press/archives/2006/05/16"><span>celebrated</span></a>
<i><span>eBay v. MercExchange</span></i><span> as a major win for internet users. As EFF explained in its
</span><a href="https://www.eff.org/files/filenode/ebay_v_mercexchange/eff_amicus_brief.pdf"><span>brief</span></a>\
<span>: </span></p>
<blockquote><p>The United States Patent and Trademark Office has issued patents on methods for sending email
messages<span> and even online fundraising methods.</span></p></blockquote>
<p><span>The Justice Department should defend the eBay safeguard. Instead, this administration is helping
patent owners find ways around it.</span></p>
<p><i><span>This post is the second of a three-part series about how the current administration is using its
power to give patent holders more power at the public\u2019s expense. See our previous post:</span></i></p>
<p><i><span></span></i></p>
<ul>
<li><a href="https://www.eff.org/deeplinks/2026/11/why-fewer-people-are-challenging-bad-patents">How the USPTO
is undermining patent reviews</a></li>
</ul>
</div></div></div></div>
</article>
<div class="panel-pane pane-entity-field pane-node-field-issue"><h2 class="pane-title">Related Issues</h2>
<div class="field field--name-field-issue"><div class="field__items"><div class="field__item even">\
<a href="/issues/patents">Patents</a></div></div></div></div>
<div class="panel-pane pane-views-panes pane-blog-related-content-panel-pane-1">
<h2 class="pane-title">Related Updates</h2>
<article role="article" class="node node--blog node--promoted node-teaser node--teaser node--blog--teaser">
<header><div class="node-content-type-byline blog"><a href="/updates?type=blog">Deeplinks Blog</a>
<span class="node-author"> by <a href="/about/staff/joe-mullin">Joe Mullin</a></span>
<span class="node-date"> | November 9, 2026</span></div>
<h3 class="node__title"><a href="/deeplinks/2026/11/why-fewer-people-are-challenging-bad-patents"
rel="bookmark">How the USPTO is Undermining Patent Reviews</a></h3></header>
<div class="node__content"><div class="field field--name-body"><div class="field__items">\
<div class="field__item even">Software patents are often vague and overbroad.</div></div></div></div>
</article>
</div>
</body>
</html>
"""
EFF_BODY = (
    "A patent on one feature of a smartphone shouldn\u2019t give the patent owner the power to threaten the "
    "existence of the entire product line. But that is exactly the leverage patent trolls want\u2014and the "
    "current administration is helping them to get it.\n\n"
    "## Protection Against Patent Trolls\n\n"
    "At EFF, we celebrated *eBay v. MercExchange* as a major win for internet users. As EFF explained in "
    "its brief:\n\n"
    "> The United States Patent and Trademark Office has issued patents on methods for sending email "
    "messages and even online fundraising methods.\n\n"
    "The Justice Department should defend the eBay safeguard. Instead, this administration is helping "
    "patent owners find ways around it.\n"
)


def serve_eff(monkeypatch: pytest.MonkeyPatch, cache: Path, pages: dict[str, str]) -> None:
    """Serve each URL's page from eff.org into an empty cache."""
    monkeypatch.setattr(collect, "CACHE", cache)
    monkeypatch.setattr(collect, "http_get", {url: page.encode() for url, page in pages.items()}.__getitem__)
    monkeypatch.setattr(news, "EFF_PAUSE", 0.0)


def eff_page_with(paragraph: str) -> str:
    """EFF_PAGE with a paragraph put first in the post's body."""
    start = '<div class="field__item even">'
    return EFF_PAGE.replace(start, start + paragraph, 1)


def test_eff_reads_a_post_from_its_page(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    serve_eff(monkeypatch, tmp_path, {EFF_POST: EFF_PAGE})
    built = news.document(EFF_POST)
    assert not isinstance(built, str)
    item, keys = built
    title = "The Justice Department Wants To Give Patent Trolls More Power"
    published = datetime(2026, 11, 17, 21, 8, tzinfo=UTC)
    assert item == Item("news", "news", EFF_POST, published, "CC-BY-4.0", title, EFF_BODY)
    assert keys == ["eff-author:Joe Mullin"]


BYLINE = '<div class="byline">By <a href="/about/staff/joe-mullin">Joe Mullin</a></div>'
# The byline of a comic by a cartoonist, edited at EFF, as served.
GUEST_BYLINE = (
    '<div class="byline">By <a href="/about/staff/dave-maass">Dave Maass</a> and Guest Author</div>'
)


@pytest.mark.parametrize(
    ("page", "reason"),
    [
        (EFF_PAGE.replace(BYLINE, GUEST_BYLINE), "a guest post, which EFF's license doesn't cover"),
        (
            eff_page_with("<p><em>This op-ed first appeared in Wired.</em></p>"),
            "republished, translated or a newsletter",
        ),
        (
            eff_page_with("<p>This comic is published under a Creative Commons Noncommercial license.</p>"),
            "notes other terms for some of its material",
        ),
        (
            eff_page_with(
                '<p class="take-action"><a href="https://supporters.eff.org/donate/pu--DL">Give</a></p>'
            ),
            "an announcement by the outlet",
        ),
    ],
)
def test_eff_refuses_what_its_license_may_not_cover_and_announcements(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, page: str, reason: str
) -> None:
    serve_eff(monkeypatch, tmp_path, {EFF_POST: page})
    assert news.fetch(EFF_POST) == reason


def test_eff_keeps_posts_that_ask_for_action_and_refuses_other_pages(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    action = '<p class="take-action"><a href="https://act.eff.org/action/stop-the-bill">Take Action</a></p>'
    serve_eff(monkeypatch, tmp_path / "action", {EFF_POST: eff_page_with(action)})
    assert isinstance(news.fetch(EFF_POST), Item)
    moved = EFF_POST.replace("2026/11", "2026/10")
    serve_eff(monkeypatch, tmp_path / "moved", {moved: EFF_PAGE})
    assert news.fetch(moved) == "no post at this URL"


def test_eff_body_drops_calls_to_action_pull_quotes_and_related_posts() -> None:
    body = lxml.html.fromstring(
        "<div><p>First paragraph.</p>"
        '<p class="take-action"><a href="https://act.eff.org/">Take Action</a></p>'
        '<p class="take-explainer">Tell Congress to vote no</p>'
        '<p class="pull-quote"><span>A line repeated from the text.</span></p>'
        "<ul><li>A point, <a href='#'>linked</a>.</li></ul>"
        "<p>Last paragraph.</p>"
        "<p><i>This post is part of a series. See our other posts:</i></p>"
        "<ul><li><a href='https://www.eff.org/deeplinks/1'>One</a></li>"
        "<li><a href='https://www.eff.org/deeplinks/2'>Two</a></li></ul><p></p>"
        "<p>*Apple is an EFF donor. EFF donors do not influence our agenda or our positions.</p></div>"
    )
    assert news.eff_body(body) == "First paragraph.\n\n- A point, linked.\n\nLast paragraph.\n"


def test_eff_authors_splits_the_byline() -> None:
    byline = 'By Devanshi Nishar, <a href="/x">Andrew Crocker</a> and <a href="/y">Tori Noble</a>'
    root = lxml.html.fromstring(f'<html><body><div class="byline">{byline}</div></body></html>')
    assert news.eff_authors(root) == ["Devanshi Nishar", "Andrew Crocker", "Tori Noble"]


# Teasers from EFF's updates listing as served, without their images and summaries, made into two
# pages: the second begins with the first's last post, as when EFF posts while we page, and ends past
# the month.
FOUR_THINGS = """<article role="article" \
class="node node--blog node--promoted node-teaser node--teaser node--blog--teaser">
<header><div class="node-content-type-byline blog"><a href="/updates?type=blog">Deeplinks Blog</a>
<span class="node-author"> by <a href="/about/staff/dr-matthew-guariglia-0">Matthew Guariglia</a></span>
<span class="node-date"> | November 30, 2026</span>
</div><h3 class="node__title">\
<a href="/deeplinks/2026/11/four-things-bill-prohibiting-weaponized-police-drones-and-robots-must-do"
rel="bookmark">Four Things a Bill Prohibiting Weaponized Police Drones and Robots Must Do </a></h3>
</header></article>
"""
EFF_LISTING_PAGES = [
    """<article role="article" \
class="node node--blog node--promoted node-teaser node--teaser node--blog--teaser">
<header><div class="node-content-type-byline blog"><a href="/updates?type=blog">Deeplinks Blog</a>
<span class="node-author"> by <a href="/about/staff/aaron-jue">Aaron Jue</a></span>
<span class="node-date"> | December 1, 2026</span>
</div><h3 class="node__title"><a href="/deeplinks/2026/11/get-amped-your-donation-gets-free-match"
rel="bookmark">\U0001f50c Get Amped\u26a1 Your Donation Gets a Free Match!</a></h3>
</header></article>
<article role="article" class="node node--event node-teaser node--teaser node--event--teaser">
<header><div class="node-content-type-byline event"><a href="/updates?type=event">Event</a>
<span class="node-date"> | December 15, 2026</span>
</div><h3 class="node__title"><a href="/event/navigating-our-digital-future-technology-trust-and-connection"
rel="bookmark">Navigating Our Digital Future: Technology, Trust, and Connection</a></h3>
</header></article>
"""
    + FOUR_THINGS,
    FOUR_THINGS
    + """<article role="article" \
class="node node--blog node--promoted node-teaser node--teaser node--blog--teaser">
<header><div class="node-content-type-byline blog"><a href="/updates?type=blog">Deeplinks Blog</a>
<span class="node-author"> by <a href="/about/staff/hudson-hongo">Hudson Hongo</a></span>
<span class="node-date"> | November 11, 2026</span>
</div><h3 class="node__title"><a href="/deeplinks/2026/11/medicares-ai-experiment-effector-3820"
rel="bookmark">\U0001f915 Medicare's AI Experiment | EFFector 38.20</a></h3>
</header></article>
<article role="article" \
class="node node--blog node--promoted node-teaser node--teaser node--blog--teaser">
<header><div class="node-content-type-byline blog"><a href="/updates?type=blog">Deeplinks Blog</a>
<span class="node-author"> by Devanshi Nishar, <a href="/about/staff/andrew-crocker">Andrew Crocker</a></span>
<span class="node-date"> | October 13, 2026</span>
</div><h3 class="node__title">\
<a href="/deeplinks/2026/10/federal-court-rules-alprs-are-mass-surveillance-eff-gets-disappointing-ruling"
rel="bookmark">As Federal Court Rules ALPRs are Mass Surveillance, EFF Gets Disappointing Ruling</a></h3>
</header></article>
""",
]


def test_eff_links_lists_the_months_posts_and_stops_past_it(monkeypatch: pytest.MonkeyPatch) -> None:
    pages = {f"{news.EFF_UPDATES}?page={n}": page.encode() for n, page in enumerate(EFF_LISTING_PAGES)}
    monkeypatch.setattr(news, "http_get", pages.__getitem__)  # no page 2: the second passes the month
    monkeypatch.setattr(news, "EFF_PAUSE", 0.0)
    assert news.eff_links("2026-11") == [
        "https://www.eff.org/deeplinks/2026/11/get-amped-your-donation-gets-free-match",
        "https://www.eff.org/deeplinks/2026/11/four-things-bill-prohibiting-weaponized-police-drones-and-robots-must-do",
        "https://www.eff.org/deeplinks/2026/11/medicares-ai-experiment-effector-3820",
    ]
