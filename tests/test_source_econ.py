import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item, normalize
from everything_is_tokens.collect.sources import econ
from everything_is_tokens.collect.sources.econ import (
    fed_math,
    fetch,
    parse_crs,
    parse_minutes,
    parse_mlr,
    parse_note,
    parse_speech,
    substantive,
)

PROSE_NOTE = (
    "The measure excludes food and energy because their prices are volatile, and the staff estimate "
    "uses a longer sample than the published series, which begins only in the second quarter."
)

SPEECH = f"""<html><body><div id="article">
<div class="heading col-xs-12 col-sm-8 col-md-8"><p class="article__time">November 20, 2026</p>
<h3 class="title"><em>The Outlook</em></h3><p class="speaker">Governor Jane Doe</p></div>
<div class="col-xs-12 col-sm-4 col-md-4"></div>
<div class="col-xs-12 col-sm-8 col-md-8">
<a class="watchLive" href="/live">Watch Live</a>
<p><strong><em>Governor Doe gave identical remarks at a later event held by another group.</em></strong></p>
<p>Thank you for the introduction.<a href="#fn1"><sup>1</sup></a><a name="f1"></a>
Today I discuss inflation.</p>
<p><strong>Inflation</strong><br />Prices rose 3 percent.<a href="#fn2"><sup>2</sup></a></p>
<p><em>Core goods</em><br />Goods prices rose too.</p>
<hr />
<p><a name="fn1"></a>1. The views expressed here are my own. <a href="#f1">Return to text</a></p>
<p><a name="fn2"></a>2. {PROSE_NOTE} <a href="#f2">Return to text</a></p>
<p><a name="fn3"></a>3. See John Roe (2025), "A Paper," Journal. <a href="#f3">Return to text</a></p>
<p><strong>References</strong></p><p>Roe, John (2025). "A Paper."</p>
</div></div></body></html>"""


def test_speech_drops_title_block_and_markers_and_keeps_prose_notes() -> None:
    page = parse_speech(SPEECH.encode())
    assert (page.title, page.published, page.authors) == (
        "The Outlook",
        datetime(2026, 11, 20, tzinfo=UTC),
        ("Governor Jane Doe",),
    )
    assert normalize(page.body) == (
        "Thank you for the introduction. Today I discuss inflation.\n\n## Inflation\n\nPrices rose 3 percent."
        f"\n\n### Core goods\n\nGoods prices rose too.\n\n## Notes\n\n{PROSE_NOTE}"
    )


NOTE = """<html><body><div id="content"><div class="row"><div class="col-xs-12 col-md-8 col-sm-12">
<p>November 20, 2026</p><h3>Rates and Booms</h3>
<p><a href="/econres/a.htm">Ann Lee</a>, and Bo Kim<a href="#fn1"><sup>1</sup></a><a name="f1"></a></p>
<h4>1. Introduction</h4>
<p><strong>1.1 Setup</strong><br />We estimate a VAR.</p>
<div class="panel"><div class="panel-heading"><h5 class="panel-title">Figure 1. Responses</h5></div>
<div class="panel-body"><figure><img src="f.jpg" alt="x" /><figcaption><div class="footnotes">
<p><a href="/acc.htm#fig1">Accessible version</a></p></div></figcaption></figure></div></div>
<table><caption>Table 1. Yields</caption>
<tr><th>Year</th><th>Yield</th></tr><tr><td>2026</td><td>4.1</td></tr></table>
<h4>References</h4><p>Roe, J. 2019. "Paper."</p>
<hr /><div class="footnotes">
<p><a name="fn1"></a>1. We thank Al Smith for comments. <a href="#f1">Return to text</a></p></div>
<div><strong>Please cite this note as:</strong><p>Lee, Ann (2026).</p></div>
</div></div></div></body></html>"""


def test_note_takes_authors_from_byline_and_drops_references() -> None:
    page = parse_note(NOTE.encode())
    assert (page.title, page.published, page.authors) == (
        "Rates and Booms",
        datetime(2026, 11, 20, tzinfo=UTC),
        ("Ann Lee", "Bo Kim"),
    )
    assert normalize(page.body) == (
        "## 1. Introduction\n\n### 1.1 Setup\n\nWe estimate a VAR.\n\nFigure 1. Responses\n\n"
        "Table 1. Yields\n\n"
        "| Year | Yield |\n|------|-------|\n| 2026 | 4.1   |"
    )


MINUTES = """<html><body><div id="article"><h3>Minutes of the Federal Open Market Committee</h3>
<p><strong>October 27-28, 2026</strong><br />A joint meeting was held.</p>
<p><strong>Committee Policy Actions</strong><br />Members agreed.</p>
<p><strong>Voting for this action: </strong>Ann Lee and Bo Kim.</p>
<p><strong>Attendance</strong><br />Ann Lee, Chair</p><p>Bo Kim</p>
<hr /></div><div class="lastUpdate" id="lastUpdate">Last Update:
November 18, 2026</div></body></html>"""


def test_minutes_drop_date_and_attendance() -> None:
    page = parse_minutes(MINUTES.encode(), datetime(2026, 11, 18, 19, tzinfo=UTC))
    assert page.title == "Minutes of the Federal Open Market Committee, October 27-28, 2026"
    assert page.published == datetime(2026, 11, 18, 19, tzinfo=UTC)
    assert normalize(page.body) == (
        "A joint meeting was held.\n\n## Committee Policy Actions\n\nMembers agreed.\n\n"
        "**Voting for this action:** Ann Lee and Bo Kim."
    )


CRS_IN_FOCUS = f"""<div><div>AI Investment</div><div>
<div>November 12, 2026
            (IF13346)
          </div></div><div>
<p>AI has grown.<sup><a href="#fn1">1</a></sup> It is the <sup>th</sup>ing.</p>
<table><tr><td><p>Figure 1. Investment</p></td></tr><tr><td><p>Source: BEA.</p></td></tr></table>
<h2>Footnotes</h2><div><table><tbody>
<tr><td><a href="#ifn1">1</a>.</td><td><p> {PROSE_NOTE}</p></td></tr>
<tr><td><a href="#ifn2">2</a>.</td>
<td><p> GAO, <em>Credit Cards</em>, GAO-23-1, September 2023, p. 4.</p></td></tr>
</tbody></table></div></div></div>"""


def test_crs_drops_title_and_date_and_unwraps_figure_tables() -> None:
    assert normalize(parse_crs(CRS_IN_FOCUS.encode())) == (
        f"AI has grown. It is the thing.\n\nFigure 1. Investment\n\nSource: BEA.\n\n## Notes\n\n{PROSE_NOTE}"
    )


MLR = f"""<html><body><div id="mlr-right-side"><a class="author-name-link" href="/a">Ann Lee</a></div>
<div id="mlr-main-article"><span class="date">11/16/2026</span><h1>Retail jobs</h1>
<p>Retail fell.<a href="#_edn1"><span class="MsoEndnoteReference">1</span></a></p>
<div id="chart1"></div>
<table class="regular" id="BLStable_1" style="width: 618px;"><caption><span>Chart 1. Jobs</span></caption>
<tr><th>Year</th><th>Jobs</th></tr><tr><td>2025</td><td>-47</td></tr>
<tr class="footnotes"><td colspan="2">Source: BLS.</td></tr></table>
<div class="citation">Suggested citation: Ann Lee, "Retail jobs."</div>
<div class="notes"><p class="MsoEndnoteText">
<a href="#_ednref1"><span class="MsoEndnoteReference">1</span></a>
{PROSE_NOTE}</p></div></div></body></html>"""


def test_mlr_moves_captions_and_sources_out_of_tables() -> None:
    page = parse_mlr(MLR.encode())
    assert (page.title, page.published, page.authors) == (
        "Retail jobs",
        datetime(2026, 11, 16, tzinfo=UTC),
        ("Ann Lee",),
    )
    assert normalize(page.body) == (
        "Retail fell.\n\nChart 1. Jobs\n\n| Year | Jobs |\n|------|------|\n| 2025 | -47  |\n\nSource: BLS."
        f"\n\n## Notes\n\n{PROSE_NOTE}"
    )


def test_substantive_rejects_citations_disclaimers_and_short_notes() -> None:
    assert substantive(PROSE_NOTE)
    assert not substantive(
        "See Roe (2025) for details on the estimation of the model and its many extensions."
    )
    assert not substantive("12 U.S.C. §5493(d)(1). " + PROSE_NOTE)
    assert not substantive("The views expressed here are my own. " + PROSE_NOTE)
    assert not substantive("This section was authored by Ann Lee. " + PROSE_NOTE)
    assert not substantive("Too short to be a note.")
    assert not substantive('Sen. Ann Lee, "AI For America," https://example.gov/ai.pdf. ' + PROSE_NOTE)
    assert not substantive(
        "CRS Report R48848, *The R&D Tax Credit*, by Ann Lee, reviews the studies. " + PROSE_NOTE
    )


def test_fed_math_becomes_standard_tex() -> None:
    assert fed_math("<p>trade $$i$$ at</p><p>$$$$h=1$$$$</p>") == "<p>trade $i$ at</p><p>$$h=1$$</p>"


def test_fetch_reads_crs_reports_from_everycrsreport_and_fed_pages_from_their_url(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    version = {
        "date": "2026-11-12",
        "title": "AI  Investment",
        "sourceLink": "https://www.congress.gov/crs-product/IF13346",
        "formats": [
            {"format": "PDF", "filename": "files/2026-11-12_IF13346_60d7.pdf"},
            {"format": "HTML", "filename": "files/2026-11-12_IF13346_e7f6.html"},
        ],
    }
    report = {"number": "IF13346", "topics": ["Economic Policy"], "versions": [version]}
    treaty = {
        "number": "IF13347",
        "topics": ["Foreign Affairs"],
        "versions": [{**version, "title": "Treaties"}],
    }
    revised = {**report, "number": "IF13348", "versions": [version, version]}
    responses = {
        "https://www.everycrsreport.com/reports/IF13346.json": json.dumps(report).encode(),
        "https://www.everycrsreport.com/files/2026-11-12_IF13346_e7f6.html": CRS_IN_FOCUS.encode(),
        "https://www.everycrsreport.com/reports/IF13347.json": json.dumps(treaty).encode(),
        "https://www.everycrsreport.com/reports/IF13348.json": json.dumps(revised).encode(),
        "https://www.federalreserve.gov/newsevents/speech/doe20261120a.htm": SPEECH.encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    crs = "https://www.congress.gov/crs-product/IF13346"
    published = datetime(2026, 11, 12, tzinfo=UTC)
    body = parse_crs(CRS_IN_FOCUS.encode())
    assert fetch(crs) == Item("finance", "econ", crs, published, "public-domain", "AI Investment", body)
    speech = fetch("https://www.federalreserve.gov/newsevents/speech/doe20261120a.htm")
    assert isinstance(speech, Item)
    assert (speech.title, speech.published) == ("The Outlook", datetime(2026, 11, 20, tzinfo=UTC))
    assert (
        fetch("https://www.congress.gov/crs-product/IF13347")
        == "not on an economic, fiscal or agricultural topic"
    )
    assert fetch("https://www.congress.gov/crs-product/IF13348") == "revised since it was first published"
    assert fetch("https://www.congress.gov/crs-product/LSB11500") == "a legal sidebar"
    assert fetch("https://www.federalreserve.gov/newsevents/pressreleases/monetary20261118a.htm") == (
        "not a Fed speech, FEDS Note or FOMC minutes, a CRS report or an MLR article"
    )


PRESS_FEED = """<rss><channel>
<item><title>Minutes of the Federal Open Market Committee, October 27-28, 2026</title>
<link>https://www.federalreserve.gov/newsevents/pressreleases/monetary20261118a.htm</link>
<pubDate>Wed, 18 Nov 2026 19:00:00 GMT</pubDate></item>
<item><title>Minutes of the Board's discount rate meetings on October 19 and October 28, 2026</title>
<link>https://www.federalreserve.gov/newsevents/pressreleases/monetary20261124a.htm</link>
<pubDate>Tue, 24 Nov 2026 19:00:00 GMT</pubDate></item>
</channel></rss>"""


def test_minutes_are_dated_by_the_press_release_that_published_them(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    minutes = "https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm"
    release = '<html><body><a href="/monetarypolicy/fomcminutes20261028.htm">HTML</a></body></html>'
    responses = {
        "https://www.federalreserve.gov/feeds/press_all.xml": PRESS_FEED.encode(),
        "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261118a.htm": release.encode(),
        minutes: MINUTES.encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    monkeypatch.setattr(econ, "http_get", responses.__getitem__)
    econ.minutes_releases.cache_clear()
    item = econ.fetch(minutes)
    assert isinstance(item, Item)
    assert item.published == datetime(2026, 11, 18, 19, tzinfo=UTC)
    assert econ.fetch("https://www.federalreserve.gov/monetarypolicy/fomcminutes20260917.htm") == (
        "FOMC minutes that no press release in the Board's feed published"
    )
    econ.minutes_releases.cache_clear()
