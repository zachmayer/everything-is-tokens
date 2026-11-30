from typing import Any

from blackbox_bpb.sources.dialogue import (
    BUDGET,
    Turn,
    committee_turns,
    crec_turns,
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
    half = "word " * (BUDGET // 12)
    body = render([("A", [half]), ("B", [half]), (None, ["Later"]), ("C", [half])])
    assert body.startswith("**A:**")
    assert "**B:**" in body
    assert "**C:**" not in body
    assert not body.endswith("Later")


def test_speakers_count_a_member_once_with_or_without_seat() -> None:
    turns: list[Turn] = [
        ("Mr Clive Betts (Sheffield South East) (Lab)", ["a"]),
        ("Mr Clive Betts", ["b"]),
        (None, ["h"]),
    ]
    assert speakers(turns) == 1
