import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import Item, normalize
from everything_is_tokens.collect.sources import specs
from everything_is_tokens.collect.sources.specs import (
    drop_contacts,
    drop_metadata,
    drop_sections,
    proposal_markdown,
    text_problem,
    to_markdown,
)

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
    """The raw answers fetch() reads, cached under tmp_path: gh's records of the pull request, in the
    given state, and its file at the month's last commit."""
    answers = {"https://raw.githubusercontent.com/ethereum/EIPs/a1/EIPS/eip-9999.md": EIP.encode()}
    records = {**PULL_LISTS, "repos/ethereum/EIPs/pulls/9999": {**PULL_RECORD, "state": state}}
    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", lambda url: answers[url])
    monkeypatch.setattr(specs, "gh", lambda path, **_params: json.dumps(records[path]))


def offline(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(collect, "http_get", lambda url: pytest.fail(f"fetched {url} again"))
    monkeypatch.setattr(specs, "gh", lambda path, **_params: pytest.fail(f"asked gh for {path} again"))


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
    elsewhere = "not a pull request in one of PROJECTS"
    assert specs.fetch("https://github.com/someone/else/pull/1") == elsewhere
    assert specs.fetch("https://datatracker.ietf.org/doc/draft-doe-tls-example/00/") == elsewhere


def test_project_of_reads_each_projects_search() -> None:
    repos = ("w3c/event-timing", "WICG/fenced-frame", "ethereum/eips", "rust-lang/rfcs", "someone/else")
    projects = [specs.project_of(repo) for repo in repos]
    assert [project and project.key for project in projects] == ["w3c", "w3c", "eips", "rust-rfcs", None]


def test_find_fills_the_limit_with_proposals(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(specs, "proposal_urls", lambda _month: (f"p{i}" for i in range(100)))
    assert list(specs.find("2026-11", 50)) == [f"p{i}" for i in range(50)]
    monkeypatch.setattr(specs, "proposal_urls", lambda _month: iter(["p0"]))
    assert list(specs.find("2026-11", 3)) == ["p0"]


def test_a_commit_from_before_the_month_means_an_earlier_draft() -> None:
    pr = {"state": "open", "merged_at": None, "created_at": "2026-11-22T17:04:33Z"}

    def commits(*dates: str) -> list[dict]:
        return [{"commit": {"author": {"date": date}}} for date in dates]

    assert specs.pr_problem(pr, commits("2026-11-22T10:00:00Z")) is None
    earlier = commits("2026-10-27T09:00:00Z", "2026-11-22T10:00:00Z")
    assert specs.pr_problem(pr, earlier) == "a commit from before the month: an earlier draft"
    assert specs.pr_problem(pr, commits(*["2026-11-22T10:00:00Z"] * 100)) == "100 or more commits"


def test_level_one_headings_shift_down_outside_code_only() -> None:
    body = "# Summary\n\nRun:\n\n```sh\n# a comment\nmake\n```\n\n## Details"
    shifted = "## Summary\n\nRun:\n\n```sh\n# a comment\nmake\n```\n\n### Details"
    assert specs.shift_headings(body) == shifted
