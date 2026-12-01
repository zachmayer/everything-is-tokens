import base64
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources.dialogue import (
    GOVINFO,
    OPEN_PARLIAMENT,
    Turn,
    committee_turns,
    crec_granules,
    crec_turns,
    fetch,
    hansard_times,
    hansard_turns,
    render,
    speakers,
)

COMMITTEE = """<html><body><div>
<p><span>Oral evidence: Children's TV, HC 142</span></p>
<p><span>Members present:</span><span> Dame Caroline Dinenage (Chair); Jo Stevens.</span></p>
<p><span>Examination of witnesses</span></p>
<p><span>Witnesses: Ian Murray MP and Robert Specterman-Green.</span></p>
<ol start="573"><li><span>&#xa0;&#xa0; </span><span style="font-weight:bold">Chair:</span>
<span> Welcome. What is your view?</span></li></ol>
<p><span style="font-weight:bold">Ian Murray:</span><span> It is challenging.</span><a name="_ftnref1"></a><a
 href="#_ftn1"><span>[1]</span></a><span> Very.</span></p>
<p><span>The economics are difficult.</span></p>
<p><span>Examination of witness</span></p>
<p><span>Robert Specterman-Green.</span></p>
<ol start="574"><li><span>Q574</span><span><span>Jo Stevens:</span></span><span> Robert?</span></li></ol>
<p><span>Robert Specterman-Green:</span><span>\u200b</span><span> Two regimes.</span></p>
</div><hr><div id="_ftn1"><p><a href="#_ftnref1"><span>[1]</span></a><span> A correction.</span></p></div>
</body></html>"""


def test_committee_turns_drop_cover_headings_witness_lists_and_footnotes() -> None:
    assert committee_turns(COMMITTEE) == [
        ("Chair", ["Welcome. What is your view?"]),
        ("Ian Murray", ["It is challenging. Very.", "The economics are difficult."]),
        ("Jo Stevens", ["Robert?"]),
        ("Robert Specterman-Green", ["Two regimes."]),
    ]


def entry(
    value: str, tag: str | None = "hs_Para", speaker: str | None = None, **extra: object
) -> dict[str, Any]:
    return {
        "ItemType": "Contribution",
        "HRSTag": tag,
        "AttributedTo": speaker,
        "Value": value,
        "Timecode": None,
        **extra,
    }


def debate(title: str, items: list[dict[str, Any]], children: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "Overview": {"Title": title, "Date": "2026-11-24T00:00:00"},
        "Items": items,
        "ChildDebates": children,
    }


HANSARD = debate(
    "Interest Rates",
    [
        entry('<span class="column-number column-only" data-column-number="116"></span>', "hs_ColumnNumber"),
        entry("Asked by", "hs_TabledBy"),
        entry("To ask His Majesty's Government about rates.", "hs_TabledBy", "Baroness Neville-Rolfe"),
        entry("12:44:00", None, "", ItemType="Timestamp"),
        entry(
            'This is <span class="column-number" data-column-number="117"></span>important.\r\n\r\nSecond.',
            "hs_para",
            "The Parliamentary Secretary (Lord Pitt-Watson) (Lab)",
            Timecode="2026-11-24T15:10:00",
        ),
        entry("<em>Question agreed to.</em>"),
        entry("“The House divided.”", "hs_brev"),
        entry("Continued in <em>Hansard</em>.", "hs_para"),
        entry("134|17:56|299|87", None, ItemType="Division"),
        entry("<em>indicated assent.</em>", "hs_para", "Lord Fox (LD)"),
        entry("Clause 38", "hs_8Clause"),
    ],
    [debate("Topical Questions", [entry("Will the Minister act?", "Question", "Lord Fox (LD)")], [])],
)


def test_hansard_turns_keep_speech_and_quotes_and_drop_procedure() -> None:
    assert hansard_turns(HANSARD) == [
        ("Baroness Neville-Rolfe", ["To ask His Majesty's Government about rates."]),
        (
            "The Parliamentary Secretary (Lord Pitt-Watson) (Lab)",
            ["This is important.", "Second.", "> “The House divided.”", "Continued in Hansard."],
        ),
        (None, ["Topical Questions"]),
        ("Lord Fox (LD)", ["Will the Minister act?"]),
    ]


def test_hansard_times_read_commons_timecodes_and_lords_timestamps() -> None:
    assert sorted(hansard_times(HANSARD)) == ["2026-11-24T12:44:00", "2026-11-24T15:10:00"]


CREC = (
    """<html><body><pre>
[Congressional Record Volume 172, Number 175 (Wednesday, November 18, 2026)]
[House]
[Pages H6262-H6266]
From the Congressional Record Online through the Government Publishing Office [<a href="https://www.gpo.gov">www.gpo.gov</a>]


                 DISMANTLE FOREIGN SCAM SYNDICATES ACT

  Mr. MAST. Mr. Speaker, I move to suspend the rules and pass the bill
(H.R. 5490), the ``Scam Act''.
  The Clerk read the title of the bill.
  The text of the bill is as follows:

                               H.R. 5490

       Be it enacted by the Senate and House of Representatives of
     the United States of America in Congress assembled,

     SECTION 1. SHORT TITLE.
"""
    + "       This Act may be cited as the Scam Act, and it is long.\n" * 12
    + """

  The SPEAKER pro tempore (Mr. Fong). Pursuant to the rule, the
gentleman from Florida and the gentlewoman from New York (Ms. Meng)
each will control 20 minutes.

[[Page H6263]]

  Ms. MENG of New York. Mr. Speaker, this whole-of-
government effort matters. As was said:

       I alone can fix
     it.

  We know that is not true.
                              {time}  1215
  Mr. VAN DREW. I agree.
  ____________________
</pre></body></html>"""
)


def test_crec_turns_keep_speech_and_short_quotes_and_drop_bill_text() -> None:
    assert crec_turns(CREC) == [
        (
            "Mr. MAST",
            [
                "Mr. Speaker, I move to suspend the rules and pass the bill (H.R. 5490), the “Scam Act”.",
                "The Clerk read the title of the bill.",
                "The text of the bill is as follows:",
            ],
        ),
        (
            "The SPEAKER pro tempore (Mr. Fong)",
            [
                "Pursuant to the rule, the gentleman from Florida and the gentlewoman from "
                "New York (Ms. Meng) each will control 20 minutes."
            ],
        ),
        (
            "Ms. MENG of New York",
            [
                "Mr. Speaker, this whole-of-government effort matters. As was said:",
                "> I alone can fix it.",
                "We know that is not true.",
            ],
        ),
        ("Mr. VAN DREW", ["I agree."]),
    ]


def test_render_labels_turns_and_stops_at_a_turn_boundary() -> None:
    assert render([(None, ["Questions"]), ("Chair", ["Hello.", "Next."]), ("", ["Narration."])]) == (
        "## Questions\n\n**Chair:** Hello.\n\nNext.\n\nNarration."
    )
    assert render([("A", ["One."]), (None, ["Later"])]) == "**A:** One."


def test_speakers_count_a_member_once_with_or_without_seat() -> None:
    turns: list[Turn] = [
        ("Mr Clive Betts (Sheffield South East) (Lab)", ["a"]),
        ("Mr Clive Betts", ["b"]),
        (None, ["h"]),
    ]
    assert speakers(turns) == 1


MODS = b"""<mods xmlns="http://www.loc.gov/mods/v3">
<extension><dateIngested>2026-11-19</dateIngested></extension>
<relatedItem type="constituent"><titleInfo><title>DISMANTLE  FOREIGN SCAM SYNDICATES ACT</title></titleInfo>
<extension><granuleClass>HOUSE</granuleClass><accessId>CREC-2026-11-18-pt1-PgH6262</accessId>
<congMember role="SPEAKING"/><congMember role="SPEAKING"/></extension></relatedItem>
<relatedItem type="constituent"><titleInfo><title>RECESS</title></titleInfo>
<extension><granuleClass>HOUSE</granuleClass><accessId>CREC-2026-11-18-pt1-PgH6267</accessId>
<congMember role="SPEAKING"/></extension></relatedItem>
</mods>"""


def test_a_congressional_record_keeps_its_calendar_day(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    summer = MODS.replace(b"2026-11-19", b"2027-06-01")  # London is on summer time, an hour ahead of UTC
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(
        collect, "http_get", {f"{GOVINFO}/metadata/pkg/CREC-2027-05-28/mods.xml": summer}.__getitem__
    )
    granules = crec_granules("CREC-2027-05-28")
    assert {published for _, published in granules.values()} == {datetime(2027, 6, 1, tzinfo=UTC)}


def test_fetch_reads_each_kind_of_record_from_its_api(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    committee = "https://committees.parliament.uk/oralevidence/18233/html/"
    hansard = "https://hansard.parliament.uk/Lords/2026-11-24/debates/5E1A-B2/InterestRates"
    alone = "https://hansard.parliament.uk/Lords/2026-11-24/debates/5E1A-B3/Statement"
    crec = "https://www.govinfo.gov/content/pkg/CREC-2026-11-18/html/CREC-2026-11-18-pt1-PgH6262.htm"
    session = {
        "id": 18233,
        "publicationDate": "2026-11-20T11:34:23",
        "document": {"documentId": 316296},
        "committees": [{"id": 378, "name": "Culture, Media and Sport Committee"}],
        "committeeBusinesses": [{"title": "Children's TV"}],
    }
    transcript = {"data": base64.b64encode(COMMITTEE.encode("utf-8-sig")).decode()}
    statement = debate("Statement", [entry("I beg to move.", "hs_Para", "Lord Fox (LD)")], [])
    evidence = "https://committees-api.parliament.uk/api/OralEvidence/18233"
    debates = "https://hansard-api.parliament.uk/debates/debate"
    responses = {
        evidence: json.dumps(session).encode(),
        f"{evidence}/Document/Html": json.dumps(transcript).encode(),
        f"{debates}/5E1A-B2.json": json.dumps(HANSARD).encode(),
        f"{debates}/5E1A-B3.json": json.dumps(statement).encode(),
        "https://www.govinfo.gov/metadata/pkg/CREC-2026-11-18/mods.xml": MODS,
        crec: CREC.encode(),
    }
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", responses.__getitem__)
    title = "Culture, Media and Sport Committee, oral evidence: Children's TV"
    published = datetime(2026, 11, 20, 11, 34, 23, tzinfo=UTC)
    body = render(committee_turns(COMMITTEE))
    assert fetch(committee) == Item(
        "dialogue", "dialogue", committee, published, OPEN_PARLIAMENT, title, body
    )
    lords = fetch(hansard)
    assert isinstance(lords, Item)
    assert (lords.title, lords.published) == ("Interest Rates", datetime(2026, 11, 24, 15, 10, tzinfo=UTC))
    assert fetch(alone) == "1 speakers"
    house = fetch(crec)
    assert isinstance(house, Item)
    assert (house.title, house.published) == (
        "DISMANTLE FOREIGN SCAM SYNDICATES ACT",
        datetime(2026, 11, 19, tzinfo=UTC),
    )
    assert house.body == render(crec_turns(CREC))
    assert (
        fetch(crec.replace("PgH6262", "PgH6267"))
        == "not a House or Senate debate with two or more Members speaking"
    )
    assert (
        fetch("https://example.org/")
        == "not a committee oral evidence, Hansard debate or Congressional Record URL"
    )
