from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect.sources import law
from everything_is_tokens.collect.sources.law import (
    Row,
    author,
    clean_rule,
    footnotes_start,
    granules,
    join_lines,
    opinion_rows,
    precedential,
    reissued,
    render_rows,
)

MODS = b"""<mods xmlns="http://www.loc.gov/mods/v3" xmlns:xlink="http://www.w3.org/1999/xlink">
<relatedItem type="constituent">
  <titleInfo>
    <title>USA v. Doe</title><subTitle>PRECEDENTIAL OPINION. Authoring Judge: Bibas</subTitle>
  </titleInfo>
  <originInfo><dateIssued>2026-11-06</dateIssued></originInfo>
  <relatedItem type="otherFormat" xlink:href="https://www.govinfo.gov/content/pkg/X/pdf/X-0.pdf"/>
</relatedItem>
</mods>"""


def row(text: str, x0: float = 144, x1: float = 468, y1: float = 100, page: int = 0) -> Row:
    return Row(page, 792, x0, x1, y1, 18.1, text, note=False)


def test_granules() -> None:
    assert granules(MODS) == [
        {
            "pdf": "https://www.govinfo.gov/content/pkg/X/pdf/X-0.pdf",
            "title": "USA v. Doe",
            "subtitle": "PRECEDENTIAL OPINION. Authoring Judge: Bibas",
            "date": "2026-11-06",
        }
    ]


def test_precedential() -> None:
    assert precedential("PRECEDENTIAL OPINION. Coram: KRAUSE")
    assert precedential("OPINION and JUDGMENT filed : AFFIRMED. Decision for publication.")
    assert precedential("Filed opinion of the court by Judge St. Eve. AFFIRMED.")
    assert precedential("OPINION [2203682] filed (Pages: 18) for the Court by Judge Pan.")
    assert not precedential("NOT PRECEDENTIAL OPINION Coram: SHWARTZ")
    assert not precedential("Opinion issued by court. Opinion type: Non-Published.")
    assert not precedential("OPINION and JUDGMENT filed : AFFIRMED. Decision not for publication.")
    assert not precedential("ERRATA issued by court to opinion (published)")
    assert not precedential("PER CURIAM JUDGMENT filed (without memorandum)")


def test_author() -> None:
    assert author("AUTHORING JUDGE: Steven M. Colloton [5708625]") == "COLLOTON"
    assert author("Eugene E. Siler, Jr. (AUTHORING), John B. Nalbandian") == "SILER"
    assert author("Judges Bacharach, Phillips, author; and Rossman.") == "PHILLIPS"
    assert author("Filed opinion of the court by Judge St. Eve. AFFIRMED.") == "EVE"
    assert author("OPINION issued by David J. Barron, Chief Appellate Judge. Published.") == ""


def test_reissued() -> None:
    assert reissued("AMENDED OPINION")
    assert reissued("We withdraw our prior opinion and substitute the following.")
    assert not reissued("The amended complaint alleged fraud.")


def test_opinion_rows_drop_caption_and_author_lines() -> None:
    rows = [
        row("Before REYNA, HUGHES, and STARK, Circuit Judges."),
        row("REYNA, Circuit Judge."),
        row("We affirm."),
        row("United States Court of Appeals"),
        row("GOOGLE LLC,"),
        row("Kurt D. Engelhardt, Circuit Judge, concurring in part and dissenting"),
        row("in part:"),
        row("I agree in part."),
        row("FREEMAN, Circuit Judge. At sentencing, he argued"),
    ]
    assert opinion_rows(rows) == [
        rows[2],
        "## Concurring in part and dissenting in part",
        rows[7],
        rows[8]._replace(text="At sentencing, he argued"),
    ]


def test_render_rows_paragraphs_headings_quotes() -> None:
    rows: list[Row | str] = [
        row("The court considered the matter and found it", x0=166, y1=100),
        row("wanting in sev-", y1=114),
        row("eral respects.", x1=300, y1=128),
        row("I.", x0=302, x1=310, y1=149),
        row("The statute provides:", x0=166, x1=300, y1=170),
        row("No person shall do the thing described in", x0=180, x1=432, y1=184),
        row("this section.", x0=180, x1=260, y1=198),
        row("That is the rule.", x1=250, y1=212),
    ]
    assert render_rows(rows, pitch=14) == (
        "The court considered the matter and found it wanting in several respects.\n\n## I.\n\n"
        "The statute provides:\n\n> No person shall do the thing described in this section.\n\n"
        "That is the rule."
    )


def test_footnotes_start_after_gap_or_small_type() -> None:
    body = [row(f"line {i}", y1=100 + 14 * i) for i in range(10)]
    footnote = row("1 See id.", y1=700)
    assert footnotes_start([*body, footnote], body_height=18.1, pitch=14) == len(body)
    small = Row(0, 792, 144, 468, 240, 12.0, "small note text", note=False)
    caps = Row(0, 792, 144, 468, 240, 12.0, "PER CURIAM.", note=False)
    assert footnotes_start([*body, small], body_height=18.1, pitch=14) == len(body)
    assert footnotes_start([*body, caps], body_height=18.1, pitch=14) == len(body) + 1


def test_join_lines_dehyphenates_before_lowercase_only() -> None:
    assert (
        join_lines(["a touch-", "sensitive screen and non-", "Party"])
        == "a touchsensitive screen and non- Party"
    )


FR_HTML = """
<div class="preamble"><div class="content-block"><h6 class="agency">Agency</h6></div>
<div id="agency"><h1>AGENCY:</h1><p>The Board.</p></div>
<div id="summary"><h1>SUMMARY:</h1><p>The Board amends its rule.<sup>[<a class="footnote-reference"
 href="#f1">1</a>] </sup></p></div>
<div id="for-further-information-contact"><h1>FOR FURTHER INFORMATION CONTACT:</h1><p>Jane Roe</p></div>
</div>
<div class="supplemental-info"><h1 id="h-6">SUPPLEMENTARY INFORMATION:</h1>
<h2 id="h-7">I. Background</h2><p id="p-1">The rule began in 2011.<span class="unprinted-element">
(printed page 1)</span></p>
<p>Dated: November 12, 2026.</p>
<div class="list-of-subjects"><h1>List of Subjects</h1><ul><li>Credit</li></ul></div>
<div class="regtext"><p>Amend paragraph (b).</p></div>
<div class="signature"><p class="signature-name">John Doe,</p></div>
</div>
<h1 id="footnotes">Footnotes</h1><div class="footnotes"><p>1. 12 U.S.C. 1.</p></div>
"""


def test_clean_rule_keeps_summary_and_discussion_only() -> None:
    assert clean_rule(FR_HTML) == (
        "## Summary\n\nThe Board amends its rule.\n\n## I. Background\n\nThe rule began in 2011.\n"
    )


def test_author_line_skips_unfinished_panel_list() -> None:
    rows = [
        row("Before: MILLETT and WALKER, Circuit Judges, and"),
        row("EDWARDS, Senior Circuit Judge."),
        row("Opinion for the Court filed by Circuit Judge WALKER."),
        row("WALKER, Circuit Judge:"),
        row("Not long after the dust had settled."),
    ]
    assert opinion_rows(rows) == [rows[4]]


def test_render_rows_ragged_right_and_headings() -> None:
    rows: list[Row | str] = [
        row("A. Factual Background", x0=180, x1=300, y1=100),
        row("The informant told agents about a man", x0=180, x1=440, y1=128),
        row("named Fox, who sold drugs on May 3\u2013", x1=400, y1=156),
        row("4, 2024.", x1=200, y1=184),
        row("A. Yes", x0=180, x1=220, y1=212),
    ]
    assert render_rows(rows, pitch=28) == (
        "## A. Factual Background\n\n"
        "The informant told agents about a man named Fox, who sold drugs on May 3\u20134, 2024.\n\nA. Yes"
    )


def test_a_new_month_fetches_a_cases_record_again(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    december = MODS.replace(
        b"</mods>",
        b"""<relatedItem type="constituent">
  <titleInfo><title>USA v. Doe</title><subTitle>PRECEDENTIAL OPINION. Authoring Judge: Hardiman</subTitle>
  </titleInfo>
  <originInfo><dateIssued>2026-12-03</dateIssued></originInfo>
  <relatedItem type="otherFormat" xlink:href="https://www.govinfo.gov/content/pkg/X/pdf/X-1.pdf"/>
</relatedItem>
</mods>""",
    )
    records = iter([MODS, december])
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", lambda _url: next(records))
    monkeypatch.setattr(law, "sitemap_packages", lambda court, _month: ["X"] if court == "ca3" else [])
    for month, pdf in (("2026-11", "X-0.pdf"), ("2026-11", "X-0.pdf"), ("2026-12", "X-1.pdf")):
        assert [url.rsplit("/", 1)[-1] for url, _ in law.opinion_candidates(month)] == [pdf]
