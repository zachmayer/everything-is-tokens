import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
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


OPINION = "https://www.govinfo.gov/content/pkg/USCOURTS-ca1-25-01366/pdf/USCOURTS-ca1-25-01366-0.pdf"
RECORD = b"""<?xml version="1.0" encoding="UTF-8"?><mods xmlns:xlink="http://www.w3.org/1999/xlink"
 xmlns="http://www.loc.gov/mods/v3" version="3.3">
<originInfo><dateIssued encoding="w3cdtf">2026-11-19</dateIssued></originInfo>
<titleInfo><title>US v. Bayron-Ramos</title><partNumber>25-01366</partNumber></titleInfo>
<relatedItem type="constituent" ID="id-USCOURTS-ca1-25-01366-0"
 xlink:href="https://www.govinfo.gov/metadata/granule/USCOURTS-ca1-25-01366/USCOURTS-ca1-25-01366-0/mods.xml">
  <titleInfo><title>US v. Bayron-Ramos</title><subTitle>OPINION issued by David J. Barron, Chief Appellate
   Judge. Per Curiam. Published. [25-1366]</subTitle><partNumber>0</partNumber></titleInfo>
  <originInfo><dateIssued>2026-11-10</dateIssued></originInfo>
  <relatedItem type="otherFormat"
   xlink:href="https://www.govinfo.gov/content/pkg/USCOURTS-ca1-25-01366/pdf/USCOURTS-ca1-25-01366-0.pdf"/>
</relatedItem>
<relatedItem type="constituent" ID="id-USCOURTS-ca1-25-01366-1"
 xlink:href="https://www.govinfo.gov/metadata/granule/USCOURTS-ca1-25-01366/USCOURTS-ca1-25-01366-1/mods.xml">
  <titleInfo><title>US v. Bayron-Ramos</title><subTitle>ERRATA issued by court to opinion (published)
   [6858981-2]. [25-1366]</subTitle><partNumber>1</partNumber></titleInfo>
  <originInfo><dateIssued>2026-11-19</dateIssued></originInfo>
  <relatedItem type="otherFormat"
   xlink:href="https://www.govinfo.gov/content/pkg/USCOURTS-ca1-25-01366/pdf/USCOURTS-ca1-25-01366-1.pdf"/>
</relatedItem>
</mods>"""  # GovInfo's record for granule -0, as saved and trimmed: the whole case, every granule
RULE = (
    "https://www.federalregister.gov/documents/2026/11/05/2026-22590/medical-devices-neurological-devices"
    "-classification-of-the-prognostic-assessment-software-of-mild"
)
RULE_TITLE = (
    "Medical Devices; Neurological Devices; Classification of the Prognostic Assessment Software of Mild"
    " Cognitive Impairment"
)
RULE_JSON = {  # the Federal Register API's answer for document 2026-22590, as saved, agencies trimmed
    "title": RULE_TITLE,
    "action": "Final amendment; final order.",
    "agencies": [
        {"name": "Food and Drug Administration", "parent_id": 221, "slug": "food-and-drug-administration"}
    ],
    "publication_date": "2026-11-05",
    "html_url": RULE,
    "body_html_url": "https://www.federalregister.gov/documents/full_text/html/2026/11/05/2026-22590.html",
}
PDF_ROWS = {
    b"opinion": [
        row("BARRON, Chief Judge.", y1=200),
        row("Carlos Bayron-Ramos appeals his sentence. We", y1=228),
        row("affirm.", x1=200, y1=256),
    ],
    b"amended": [row("AMENDED OPINION", y1=200), row("BARRON, Chief Judge.", y1=228)],
}


def offline(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, pdf: bytes) -> None:
    """law's downloads answered from the saved responses (query strings aside), cached under tmp_path;
    pdf is the opinion's PDF, whose printed lines PDF_ROWS gives."""
    granule = (
        "https://www.govinfo.gov/metadata/granule/USCOURTS-ca1-25-01366/USCOURTS-ca1-25-01366-{}/mods.xml"
    )
    pages = {
        granule.format(0): RECORD,
        granule.format(2): RECORD,
        OPINION: pdf,
        OPINION.replace("-0.pdf", "-2.pdf"): pdf,
        "https://www.federalregister.gov/api/v1/documents/2026-22590.json": json.dumps(RULE_JSON).encode(),
        RULE_JSON["body_html_url"]: FR_HTML.encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", lambda url: pages[url.split("?")[0]])
    monkeypatch.setattr(law, "pdf_rows", lambda data: [PDF_ROWS[data]])


def test_fetch_dates_an_opinion_by_its_granule(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    offline(monkeypatch, tmp_path, b"opinion")
    assert law.fetch(OPINION) == Item(
        "law",
        "law",
        OPINION,
        datetime(2026, 11, 10, tzinfo=UTC),
        "public-domain",
        "US v. Bayron-Ramos",
        "Carlos Bayron-Ramos appeals his sentence. We affirm.",
    )
    assert law.fetch(OPINION.replace("-0.pdf", "-2.pdf")) == "not in its GovInfo record"
    assert law.fetch("https://www.govinfo.gov/app/details/USCOURTS-ca1-25-01366") == (
        "not a GovInfo opinion PDF or a Federal Register document"
    )


def test_fetch_refuses_an_amended_opinion(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    offline(monkeypatch, tmp_path, b"amended")
    assert law.fetch(OPINION) == "an amended or reissued opinion"


def test_fetch_reads_a_rule_through_the_federal_register_api(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    offline(monkeypatch, tmp_path, b"opinion")
    assert law.fetch(RULE) == Item(
        "law",
        "law",
        RULE,
        datetime(2026, 11, 5, tzinfo=UTC),
        "public-domain",
        RULE_TITLE,
        "## Summary\n\nThe Board amends its rule.\n\n## I. Background\n\nThe rule began in 2011.\n",
    )


def test_find_takes_three_fifths_opinions_then_rules(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(law, "rules", lambda _month: iter(["r1", "r2", "r3", "r4", "r5"]))
    monkeypatch.setattr(law, "opinions", lambda _month: iter(["o1", "o2", "o3", "o4"]))
    assert list(law.find("2026-11", 5)) == ["o1", "o2", "o3", "r1", "r2"]
    monkeypatch.setattr(law, "opinions", lambda _month: iter(["o1"]))
    assert list(law.find("2026-11", 5)) == ["o1", "r1", "r2", "r3", "r4"]


def test_an_fcc_summary_of_an_earlier_release_is_not_new() -> None:
    match = law.SUMMARY_OF.search(
        "This is a summary of the Commission's Report and Order, in MB Docket No. 17-318, FCC 26-53,"
        " adopted on August 6, 2026, and released on October 1, 2026. The complete text is available."
    )
    assert match is not None
    assert match[1] == "October 1, 2026"
