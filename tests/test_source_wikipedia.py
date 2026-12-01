import json
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import lxml.html
import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import wikipedia

ARTICLE = """<div class="mw-content-ltr mw-parser-output" lang="en" dir="ltr">
<div class="shortdescription nomobile noexcerpt noprint searchaux" style="display:none">A thing</div>
<div role="note" class="hatnote navigation-not-searchable">For the other one, see Other.</div>
<table class="infobox"><tr><th>Born</th><td>1900</td></tr></table>
<div class="ambox">This article needs more sources.</div>
<p>The <b>widget</b> is a <a href="/wiki/Tool">tool</a> made in 1668?\u20131708.<sup class="reference">
<a href="#cite_note-1"><span class="cite-bracket">[</span>1<span class="cite-bracket">]</span></a></sup>
It was “quite good” — mostly.&#8203;<sup>[<i><a href="/wiki/WP:V">cita requerida</a></i>]</sup></p>
<figure><img src="x.png"><figcaption>A widget</figcaption></figure>
<div id="toc" class="toc" role="navigation"><ul><li>History</li></ul></div>
<div class="mw-heading mw-heading2"><h2 id="History">History</h2></div>
<p>Energy is <span class="mwe-math-element"><span class="mwe-math-mathml-inline">
<math alttext="{\\displaystyle E=mc^{2}}"><mi>E</mi></math></span></span> in theory.</p>
<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-display">
<math alttext="{\\displaystyle a+b}"><mi>a</mi></math></span></span></dd></dl>
<table class="wikitable sortable" style="x"><caption>Sales</caption>
<tbody><tr><th>Year</th><th>Units</th></tr><tr><td>1901</td><td>3</td></tr></tbody></table>
<table class="wikitable"><tr><th colspan="2">Merged</th></tr><tr><td>1</td><td>2</td></tr></table>
<div class="mw-heading mw-heading2"><h2 id="See_also">See also</h2></div>
<ul><li>Gadget</li></ul>
<div class="mw-heading mw-heading3"><h3 id="Sub">Sub</h3></div>
<p>Still back matter.</p>
<div class="mw-heading mw-heading2"><h2 id="Legacy">Legacy</h2></div>
<p>It lives on, <abbr title="circa">c.</abbr> <small>1950</small>.</p>
<div class="mw-heading mw-heading2"><h2 id="References">References</h2></div>
<div class="reflist"><ol class="references"><li>Smith 1990.</li></ol></div>
<div role="navigation" class="navbox"><table><tr><td>Tools</td></tr></table></div>
</div>"""


def test_clean_keeps_prose_and_drops_the_rest() -> None:
    markdown = wikipedia.clean(ARTICLE)
    assert markdown == (
        "The **widget** is a tool made in 1668?\u20131708. It was “quite good” — mostly.\n\n"
        "## History\n\n"
        "Energy is $E=mc^{2}$ in theory.\n\n"
        "$$a+b$$\n\n"
        "| Year | Units |\n|------|-------|\n| 1901 | 3     |\n\nSales\n\n"
        "## Legacy\n\n"
        "It lives on, c. 1950."
    )


def test_a_table_with_block_content_is_not_plain() -> None:
    plain = '<table class="wikitable"><tr><td>1</td></tr></table>'
    listed = '<table class="wikitable"><tr><td><ul><li>1</li></ul></td></tr></table>'
    assert wikipedia.plain_table(lxml.html.fromstring(plain))
    assert not wikipedia.plain_table(lxml.html.fromstring(listed))


def test_clean_drops_back_matter_in_other_languages() -> None:
    html = (
        '<div class="mw-parser-output"><p>本文。</p>'
        '<div class="mw-heading mw-heading2"><h2 id="x">脚注</h2></div><p>注。</p>'
        '<div class="mw-heading mw-heading2"><h2 id="y">Einzelnachweise</h2></div><p>Beleg.</p></div>'
    )
    assert wikipedia.clean(html) == "本文。"


@pytest.mark.parametrize(
    ("revision", "reason"),
    [
        ({"tags": ["contenttranslation"], "comment": "Created by translating"}, "content translation"),
        ({"tags": [], "comment": "Split from [[Widget]]"}, "first summary 'Split from [[Widget]]'"),
        (
            {"tags": [], "comment": "Traduction de [[:en:Widget]]"},
            "first summary 'Traduction de [[:en:Widget]]'",
        ),
        (
            {"tags": [], "comment": "[[en:Widget]] 20 oldid を翻訳"},
            "first summary '[[en:Widget]] 20 oldid を翻訳'",
        ),
        ({"tags": [], "comment": "Created page with '{{Translated page|de|Widget}} moved'"}, None),
        ({"tags": [], "comment": "new article, see [[WP:N]]"}, None),
        ({"tags": ["visualeditor"]}, None),
        (
            {"tags": ["mw-new-redirect"], "comment": "Redirected page to [[Widget#History]]"},
            "began as a redirect, so likely split from its target",
        ),
    ],
)
def test_borrowed(revision: dict, reason: str | None) -> None:
    assert wikipedia.borrowed(revision) == reason


@pytest.mark.parametrize(
    ("title", "templated"),
    [
        ("List of widgets", True),
        ("2026\u201327 FC Example season", True),
        ("2026 Ruritanian general election", True),
        ("Liste der Baudenkmäler in Beispielstadt", True),
        ("第51回衆議院議員総選挙", True),
        ("2026\u201327 NC State Wolfpack men's basketball team", True),
        ("2028 Massachusetts ballot measures", True),
        ("2026 Example earthquake", False),
        ("Martha Washington's Booke of Cookery", False),
    ],
)
def test_templated_title(title: str, *, templated: bool) -> None:
    assert bool(wikipedia.TEMPLATED_TITLE.search(title)) is templated


def test_flagged() -> None:
    clean_page = {
        "categories": [{"category": "Voter_suppression"}],
        "templates": [{"title": "Template:Cite web"}],
    }
    ai = {"categories": [{"category": "Articles_containing_suspected_AI-generated_texts", "hidden": True}]}
    afd = {"categories": [{"category": "Articles_for_deletion", "hidden": True}]}
    assert wikipedia.flagged(clean_page) is None
    assert wikipedia.flagged({**ai, "templates": []}) is not None
    assert wikipedia.flagged({**afd, "templates": []}) is not None


def test_prose_share() -> None:
    assert wikipedia.prose_share("Some prose here.\n\n| a | b |\n|---|---|") == pytest.approx(16 / 34)
    assert wikipedia.prose_share("") == 0.0


def test_article_url() -> None:
    assert (
        wikipedia.article_url("de", "Straße in Köln", 42)
        == "https://de.wikipedia.org/w/index.php?title=Stra%C3%9Fe_in_K%C3%B6ln&oldid=42"
    )


def test_find_interleaves_wikis(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake(lang: str, _month: str, quota: int) -> Iterator[str]:
        yield from (f"{lang}{n}" for n in range(quota if lang == "en" else min(quota, 1)))

    monkeypatch.setattr(wikipedia, "articles", fake)
    urls = list(wikipedia.find("2026-11", 5))
    assert urls == ["en0", "fr0", "en1", "de0", "en2", "es0", "en3", "ja0", "en4", "zh0"]


# The Action API's answer for a page's first revision (rvdir=newer), as saved in the cache.
FIRST_REVISION = (
    '{"batchcomplete":true,"query":{"pages":[{"pageid":42,"ns":0,"title":"Widget","revisions":[{"revid":1001,'
    '"parentid":0,"timestamp":"2026-11-17T10:56:27Z","comment":"Creation of Page","tags":["wikieditor"]}]}]}}'
)


def saved_answers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, categories: list[dict]) -> list[str]:
    """Serve the Action API from saved answers (a parse of ARTICLE in the given categories, and
    FIRST_REVISION) into an empty cache; returns the URLs requested."""
    parse = {"title": "Widget", "pageid": 42, "revid": 1002, "text": ARTICLE, "categories": categories}
    requested: list[str] = []

    def saved(url: str) -> bytes:
        requested.append(url)
        if "action=parse" in url:
            return json.dumps({"parse": {**parse, "templates": []}}).encode()
        return FIRST_REVISION.encode()

    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "pace", lambda *_: None)
    monkeypatch.setattr(collect, "http_get", saved)
    return requested


def test_fetch_reads_a_permanent_link(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    requested = saved_answers(monkeypatch, tmp_path, [])
    url = "https://en.wikipedia.org/w/index.php?title=Widget&oldid=1002"
    published = datetime(2026, 11, 17, 10, 56, 27, tzinfo=UTC)
    item = Item("reference", "wikipedia", url, published, "CC-BY-SA-4.0", "Widget", wikipedia.clean(ARTICLE))
    assert wikipedia.fetch(url) == item
    assert wikipedia.fetch("https://en.wikipedia.org/w/index.php?oldid=1002") == item
    assert ["action=parse" in request for request in requested] == [True, False]  # each fetched once


def test_fetch_says_why_a_url_is_not_a_document(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    saved_answers(monkeypatch, tmp_path, [{"category": "Articles_containing_suspected_AI-generated_texts"}])
    flagged = wikipedia.fetch("https://de.wikipedia.org/w/index.php?title=Widget&oldid=1002")
    assert "AI-generated" in str(flagged)
    assert "permanent link" in str(wikipedia.fetch("https://en.wikipedia.org/wiki/Widget"))
    assert "permanent link" in str(wikipedia.fetch("https://it.wikipedia.org/w/index.php?oldid=1002"))


def test_drop_empty_headings() -> None:
    markdown = (
        "Intro.\n\n## Career\n\n### Early\n\nText.\n\n### Late\n\n"
        "## Results\n\n### Senior\n\n```\n# code\n```"
    )
    assert wikipedia.drop_empty_headings(markdown) == (
        "Intro.\n\n## Career\n\n### Early\n\nText.\n\n## Results\n\n### Senior\n\n```\n# code\n```"
    )
    assert wikipedia.drop_empty_headings("Intro.\n\n## Results\n\n### Senior") == "Intro."
