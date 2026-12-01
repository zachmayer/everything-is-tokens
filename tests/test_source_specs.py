import json
import re
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item, normalize
from everything_is_tokens.collect.sources import specs
from everything_is_tokens.collect.sources.specs import (
    draft_markdown,
    draft_screen,
    drop_contacts,
    drop_metadata,
    drop_sections,
    proposal_markdown,
    text_problem,
    to_markdown,
)

DRAFT = b"""<?xml version='1.0' encoding='utf-8'?>
<!DOCTYPE rfc [ <!ENTITY nbsp "&#160;"> ]>
<rfc docName="draft-doe-tls-example-00" version="3">
  <front>
    <title abbrev="Ex">An   Example
      Extension</title>
    <author fullname="Jane Doe"><address><email>jane@example.com</email></address></author>
    <abstract><t>This document defines an example.</t></abstract>
    <note removeInRFC="true"><name>Discussion Venues</name><t>Discuss on the list.</t></note>
  </front>
  <middle>
    <section anchor="intro"><name>Introduction</name>
      <t>See <xref target="wire"/> and <xref target="RFC8446" section="4.2"/>; also<?line 9?> <eref target="https://example.com/x"/>.</t>
      <section anchor="terms"><name>Terms</name>
        <t>The key word <bcp14>MUST</bcp14>&nbsp;matters.</t></section>
    </section>
    <section anchor="wire"><name>Wire Format</name>
      <figure anchor="fig"><name>The layout</name>
        <artset>
          <artwork type="svg"><svg xmlns="http://www.w3.org/2000/svg"><text>x</text></svg></artwork>
          <artwork type="ascii-art"><![CDATA[
   +------+
   | data |
   +------+
]]></artwork>
        </artset>
      </figure>
      <table><name>Codes</name><thead><tr><th>Code</th><th>Meaning</th></tr></thead>
        <tbody><tr><td><t>1</t></td><td><tt>ok</tt></td></tr></tbody></table>
      <sourcecode type="asn1"><![CDATA[
Foo ::= INTEGER
]]></sourcecode>
    </section>
  </middle>
  <back>
    <references><name>References</name>
      <reference anchor="RFC8446"><front><title>TLS 1.3</title></front></reference>
    </references>
    <section anchor="extra"><name>Extra</name><t>Appendix text, per <xref target="fig"/>.</t></section>
    <section numbered="false"><name>Contributors</name><contact fullname="John Roe"/></section>
  </back>
</rfc>
"""


def test_draft_markdown_keeps_sections_figures_and_rendered_xrefs() -> None:
    title, body = draft_markdown(DRAFT)
    assert title == "An Example Extension"
    assert body.startswith("## Abstract\n\nThis document defines an example.")
    assert "## 1. Introduction" in body
    assert "### 1.1. Terms" in body
    assert "## 2. Wire Format" in body
    assert "## A. Extra" in body
    assert "See Section 2 and Section 4.2 of [RFC8446]; also https://example.com/x." in body
    assert "MUST\u00a0matters" in body
    assert "```ascii-art\n+------+\n| data |\n+------+\n```" in body
    assert "Figure 1: The layout" in body
    assert "| Code | Meaning |" in body
    assert re.search(r"^\| 1 +\| `ok` +\|$", body, re.MULTILINE)
    assert "Table 1: Codes" in body
    assert "``` asn1\nFoo ::= INTEGER\n```" in body
    assert "per Figure 1." in body
    for gone in ("Discussion Venues", "TLS 1.3", "References", "Contributors", "John Roe", "jane@", "svg"):
        assert gone not in body


def test_draft_screen() -> None:
    groups = {"tls", "oauth"}
    assert draft_screen("draft-ietf-tls-thing", groups, 1) is not None
    assert draft_screen("draft-doe-nogroup-thing", groups, 1) == "names no active working group"
    assert draft_screen("draft-doe-oauth-agent-tokens", groups, 1) == "about AI agents or LLMs"
    assert draft_screen("draft-doe-tls-thing", groups, 7) is not None
    assert draft_screen("draft-doe-tls-thing", groups, 1) is None


EIP = (
    "---\neip: 9999\ntitle: Cheaper Widgets\nauthor: Jane Doe (@jdoe)\nstatus: Draft\n---\n\n"
    "## Abstract\n\nWidgets cost less.\n\n## Specification\n\n```solidity\nuint x;\n```\n\n"
    "## Copyright\n\nCopyright and related rights waived via CC0.\n"
)


def test_eip_front_matter_and_copyright() -> None:
    title, body, own_license = proposal_markdown("EIPS/eip-9999.md", EIP, "Add EIP: widgets")
    assert title == "Cheaper Widgets"
    assert own_license == ""
    assert body == "## Abstract\n\nWidgets cost less.\n\n## Specification\n\n```solidity\nuint x;\n```"


def test_rust_rfc_metadata_list_and_level_one_headings() -> None:
    text = (
        "- Feature Name: `widgets`\n- Start Date: 2026-11-02\n- RFC PR: [rust-lang/rfcs#1](x)\n\n"
        "# Summary\n\nAdd widgets.\n\n# Motivation\n\nBecause.\n"
    )
    title, body, _ = proposal_markdown("text/0000-widgets.md", text, "RFC: Widgets")
    assert title == "RFC: Widgets"
    assert body == "## Summary\n\nAdd widgets.\n\n## Motivation\n\nBecause."


def test_heading_title_and_owner_list() -> None:
    text = (
        "## Faster scrapes\n\n* **Owners:**\n\n  * Jane Doe @jdoe\n\n* **Implementation Status:** none\n\n"
        "> TL;DR: scrape faster.\n\n## Why\n\nSlow. Authors: are mentioned in prose here.\n"
    )
    title, body, _ = proposal_markdown("proposals/0001-faster.md", text, "proposal: PROM-1")
    assert title == "Faster scrapes"
    assert body == "> TL;DR: scrape faster.\n\n## Why\n\nSlow. Authors: are mentioned in prose here."


def test_pep_header_roles_and_copyright() -> None:
    text = (
        "PEP: 999\nTitle: Widgets for Python\nAuthor: Jane Doe <jane@example.com>\nStatus: Draft\n\n"
        "Abstract\n========\n\nSee :pep:`8` and :class:`~collections.Counter`.\n\n"
        "Copyright\n=========\n\nThis document is placed in the public domain.\n"
    )
    title, body, _ = proposal_markdown("peps/pep-0999.rst", text, "PEP 999")
    assert title == "Widgets for Python"
    assert body == "## Abstract\n\nSee PEP 8 and `collections.Counter`."


def test_bip_preamble_license() -> None:
    text = (
        "```\n  BIP: ?\n  Title: Widget Descriptors\n  Authors: Jane Doe <j@example.com>\n"
        "  License: BSD-2-Clause\n```\n\n## Abstract\n\nWidgets.\n"
    )
    title, body, own_license = proposal_markdown("bip-widgets.md", text, "BIP draft")
    assert (title, body, own_license) == ("Widget Descriptors", "## Abstract\n\nWidgets.", "BSD-2-Clause")


def test_drop_sections_ignores_headings_in_code() -> None:
    markdown = "## A\n\nx\n\n## References\n\n```text\n## B\n```\n\n### Sub\n\ny\n\n## C\n\nz"
    assert drop_sections(markdown) == "## A\n\nx\n\n## C\n\nz"


def test_drop_metadata_keeps_code() -> None:
    assert drop_metadata("```yaml\nAuthor: me\n```\n- Author: me\nText") == "```yaml\nAuthor: me\n```\nText"


def test_to_markdown_fences_bare_pre() -> None:
    assert to_markdown("<p>x</p><pre>a  &lt;div&gt;\n  b</pre>") == "x\n\n```text\na  <div>\n  b\n```\n"


def test_text_problem() -> None:
    assert text_problem("This draft was written with the help of ChatGPT.") == "discloses AI authorship"
    assert text_problem("Portions of this document were generated using an LLM.") is not None
    assert text_problem("## A\n\nTODO Abstract\n\n## B\n\nTODO\n\n## C\n\nTBD.") is not None
    assert text_problem("The agent forwards the request.\n\n## Open Issues\n\nTBD.") is None


def test_drop_contacts() -> None:
    contact = "Contact:\n\n: Jane Doe jane@example.com\n\n"
    markdown = f"Intended usage:\n\n: COMMON\n\n{contact}After.\n\n```\nx@y.org\n```"
    assert normalize(drop_contacts(markdown)) == "Intended usage:\n\n: COMMON\n\nAfter.\n\n```\nx@y.org\n```"


NAME = "draft-doe-tls-example"
API = "https://datatracker.ietf.org/api/v1"
DRAFT_RECORDS = {
    f"{API}/doc/newrevisiondocevent/?doc__name={NAME}&rev=00&format=json": {
        "objects": [{"rev": "00", "time": "2026-11-02T16:50:10Z"}]
    },
    f"{API}/doc/document/{NAME}/?format=json": {
        "name": NAME,
        "title": "An Example Extension",
        "submissions": ["/api/v1/submit/submission/1/"],
    },
    f"{API}/submit/submission/1/?format=json": {"replaces": "", "xml_version": "3"},
    f"{API}/doc/relateddocument/?source__name={NAME}&relationship=replaces&format=json": {"objects": []},
    f"{API}/doc/document/?title=An+Example+Extension&type=draft&format=json": {"objects": [{"name": NAME}]},
}
PULL = "https://github.com/ethereum/EIPs/pull/9999"
PULL_RECORD = {"merged_at": None, "created_at": "2026-11-12T00:12:30Z", "title": "Add EIP: widgets"}
PULL_LISTS = {
    "repos/ethereum/EIPs/pulls/9999/files": [
        {"filename": "assets/eip-9999/diagram.png", "status": "added"},
        {"filename": "EIPS/eip-9999.md", "status": "added"},
    ],
    "repos/ethereum/EIPs/pulls/9999/commits": [
        {
            "sha": "a1",
            "commit": {
                "author": {"date": "2026-11-12T00:10:00Z"},
                "committer": {"date": "2026-11-12T00:10:00Z"},
            },
        },
        {
            "sha": "b2",
            "commit": {
                "author": {"date": "2026-12-03T09:00:00Z"},
                "committer": {"date": "2026-12-03T09:00:00Z"},
            },
        },  # after the month: unread
    ],
}


def serve(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, state: str) -> None:
    """The raw answers fetch() reads, cached under tmp_path: Datatracker's records of NAME and its -00
    source; gh's records of the pull request, in the given state, and its file at the month's last commit."""
    answers = {url: json.dumps(record).encode() for url, record in DRAFT_RECORDS.items()}
    answers[f"https://www.ietf.org/archive/id/{NAME}-00.xml"] = DRAFT
    answers["https://raw.githubusercontent.com/ethereum/EIPs/a1/EIPS/eip-9999.md"] = EIP.encode()
    records = {**PULL_LISTS, "repos/ethereum/EIPs/pulls/9999": {**PULL_RECORD, "state": state}}
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", lambda url: answers[url])
    monkeypatch.setattr(specs, "gh", lambda path, **_params: json.dumps(records[path]))


def offline(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(collect, "http_get", lambda url: pytest.fail(f"fetched {url} again"))
    monkeypatch.setattr(specs, "gh", lambda path, **_params: pytest.fail(f"asked gh for {path} again"))


def test_fetch_builds_a_draft_from_its_records_and_reruns_offline(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    serve(monkeypatch, tmp_path, "open")
    url = f"https://datatracker.ietf.org/doc/{NAME}/00/"
    posted = datetime(2026, 11, 2, 16, 50, 10, tzinfo=UTC)
    item = specs.fetch(url)
    assert item == Item("specs", "specs", url, posted, "IETF-Trust-unmodified", *draft_markdown(DRAFT))
    offline(monkeypatch)
    assert specs.fetch(url) == item


def test_fetch_builds_a_proposal_from_its_pull_request_and_reruns_offline(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    serve(monkeypatch, tmp_path, "open")
    item = specs.fetch(PULL)
    title, body, _ = proposal_markdown("EIPS/eip-9999.md", EIP, "Add EIP: widgets")
    assert item == Item(
        "specs", "specs", PULL, datetime(2026, 11, 12, 0, 12, 30, tzinfo=UTC), "CC0-1.0", title, body
    )
    offline(monkeypatch)
    assert specs.fetch(PULL) == item


def test_fetch_says_why_a_url_cant_be_a_document(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    serve(monkeypatch, tmp_path, "closed")
    assert specs.fetch(PULL) == "closed without merging"
    elsewhere = "neither a Datatracker -00 URL nor a pull request in one of PROJECTS"
    assert specs.fetch("https://github.com/someone/else/pull/1") == elsewhere
    assert specs.fetch(f"https://datatracker.ietf.org/doc/{NAME}/01/") == elsewhere


def test_project_of_reads_each_projects_search() -> None:
    repos = ("w3c/event-timing", "WICG/fenced-frame", "ethereum/eips", "rust-lang/rfcs", "someone/else")
    projects = [specs.project_of(repo) for repo in repos]
    assert [project and project.key for project in projects] == ["w3c", "w3c", "eips", "rust-rfcs", None]


def test_find_gives_proposals_their_share_and_drafts_the_rest(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(specs, "proposal_urls", lambda _month, _used: (f"p{i}" for i in range(100)))
    monkeypatch.setattr(specs, "draft_urls", lambda _month, _used: (f"d{i}" for i in range(100)))
    assert list(specs.find("2026-11", 3)) == ["p0", "p1", "d0"]
    assert [url[0] for url in specs.find("2026-11", 50)] == ["p"] * 20 + ["d"] * 30
    monkeypatch.setattr(specs, "proposal_urls", lambda _month, _used: iter(["p0"]))
    assert list(specs.find("2026-11", 3)) == ["p0", "d0", "d1"]


def test_a_commit_from_before_the_month_means_an_earlier_draft(monkeypatch: pytest.MonkeyPatch) -> None:
    pr = {"state": "open", "merged_at": None, "created_at": "2026-11-22T17:04:33Z"}
    dates = iter([["2026-11-22T10:00:00Z"], ["2026-10-27T09:00:00Z", "2026-11-22T10:00:00Z"]])

    def commits(_path: str, **_params: str) -> str:
        return json.dumps([{"commit": {"author": {"date": date}}} for date in next(dates)])

    monkeypatch.setattr(specs, "pull_request", commits)
    assert specs.pr_problem(pr, "bitcoin/bips", 2360) is None
    assert specs.pr_problem(pr, "bitcoin/bips", 2360) == "a commit from before the month: an earlier draft"
