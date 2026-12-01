import itertools
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens.collect import Item
from everything_is_tokens.collect.sources import github
from everything_is_tokens.collect.sources.github import (
    ai_reason,
    body,
    commits_reason,
    content_reason,
    copied_fraction,
    interleave,
    language,
    path_reason,
    pr_reason,
    removed_paths,
    repo_reason,
    windows,
)

SOURCE = "\n".join(
    f"def function_{i}(value: int) -> int:\n    return value * {i} + offset" for i in range(80)
)


def pr(**changes: object) -> dict:
    listing = {
        "title": "Add a parser",
        "author": {"login": "someone", "__typename": "User"},
        "baseRefName": "main",
        "changedFiles": 3,
        "labels": {"nodes": [{"name": "enhancement"}]},
    }
    return {**listing, **changes}


def detail(messages: list[str], dates: list[str], body_text: str = "") -> dict:
    nodes = [
        {"commit": {"message": message, "authoredDate": date}}
        for message, date in zip(messages, dates, strict=True)
    ]
    return {"body": body_text, "commits": {"totalCount": len(nodes), "nodes": nodes}}


def test_repo_reason_needs_a_permissive_license_stars_and_age() -> None:
    info = {
        "licenseInfo": {"spdxId": "MIT"},
        "stargazerCount": 5000,
        "createdAt": "2015-01-01T00:00:00Z",
        "isArchived": False,
        "isFork": False,
    }
    assert repo_reason(info) is None
    assert repo_reason({**info, "licenseInfo": {"spdxId": "NOASSERTION"}}) == "license NOASSERTION"
    assert repo_reason({**info, "stargazerCount": 999}) == "999 stars"
    assert "created" in str(repo_reason({**info, "createdAt": "2024-03-22T00:00:00Z"}))


def test_windows_cover_the_month_without_gaps() -> None:
    spans = windows("2026-11")
    assert spans[0][0] == datetime(2026, 11, 1, tzinfo=UTC)
    assert spans[-1][1] == datetime(2026, 12, 1, tzinfo=UTC)
    assert all(a[1] == b[0] for a, b in itertools.pairwise(spans))


def test_pr_reason_rejects_bots_backports_and_ai_labels() -> None:
    assert pr_reason(pr(), "main") is None
    assert pr_reason(pr(author={"login": "dependabot", "__typename": "Bot"}), "main") == "bot author"
    assert pr_reason(pr(author={"login": "k8s-ci-robot", "__typename": "User"}), "main") == "bot author"
    assert pr_reason(pr(baseRefName="release-1.2"), "main") == "not merged into the default branch"
    assert pr_reason(pr(title='Revert "Add a parser"'), "main") == "revert or backport"
    assert pr_reason(pr(title="[3.x] Backport: fix"), "main") == "revert or backport"
    assert pr_reason(pr(labels={"nodes": [{"name": "AI-generated"}]}), "main") == "AI label"
    assert pr_reason(pr(changedFiles=101), "main") == "over 100 files"
    assert pr_reason(pr(labels={"nodes": [{"name": "llm-assisted"}]}), "main") == "AI label"
    topical = [
        {"name": "AI-Free"},
        {"name": "integration: fritzbox_callmonitor"},
        {"name": "provider:openai"},
    ]
    assert pr_reason(pr(labels={"nodes": topical}), "main") is None


def test_language_maps_extensions_and_headers_by_repo() -> None:
    assert language("src/lib.rs", "Rust") == ("rust", "Rust")
    assert language("R/frollapply.R", "R") == ("r", "Julia/R")
    assert language("src/x.h", "C++") == ("cpp", "C++")
    assert language("src/x.h", "C") == ("c", "C")
    assert language("Cargo.lock", "Rust") is None
    assert language("docs/index.md", "Rust") is None


def test_path_reason_rejects_vendored_generated_and_fixture_paths() -> None:
    assert path_reason("pandas/io/sql/base.py") is None
    assert path_reason("tests/ui/parser.rs") is None
    assert path_reason("third_party/zlib/inflate.c") == "in third_party/"
    assert path_reason("pkg/testdata/case.go") == "in testdata/"
    assert path_reason("api/types.pb.go") == "generated, minified or declaration file name"
    assert path_reason("web/app.min.js") == "generated, minified or declaration file name"
    assert path_reason(".agents/skills/review/fetch.py") == "in .agents/"


def test_ai_reason_reads_trailers_disclosures_but_not_unchecked_template_boxes() -> None:
    human = ["Add a parser\n\nSigned-off-by: A Person <a@example.org>"]
    assert ai_reason("Adds a parser.", human) is None
    trailer = ["Add a parser\n\nCo-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"]
    assert ai_reason("", trailer) == "AI co-author trailer"
    assert (
        ai_reason("", ["Add a parser\n\nCo-authored-by: Copilot <copilot@github.com>"])
        == "AI co-author trailer"
    )
    assert ai_reason("", ["Generated with Claude Code"]) == "AI disclosure in a commit"
    assert ai_reason("", ["Backport of #1.\n\nGenerated-by: Claude Code"]) == "AI co-author trailer"
    assert ai_reason("", ["Add a parser\n\nAssisted-by: Codex"]) == "AI co-author trailer"
    assert ai_reason("Generated-by: [Tool Name] following [the guidelines]", human) is None
    assert ai_reason("Most of this was written with the help of Cursor.", human) == "AI disclosure in the PR"
    template = "- [ ] This PR was AI-generated\n- [x] Tests pass"
    assert ai_reason(template, human) is None
    assert ai_reason("- [x] This PR was AI-generated", human) == "AI disclosure in the PR"


def test_commits_reason_rejects_old_commits_and_truncated_lists() -> None:
    assert commits_reason(detail(["Add"], ["2026-11-02T00:00:00Z"]), "2026-11") is None
    old = detail(["Add", "Fix"], ["2026-11-10T00:00:00Z", "2026-10-31T23:00:00Z"])
    assert commits_reason(old, "2026-11") == "a commit from before the month"
    revert = detail(["Restore X\n\nThis reverts commit cc50889."], ["2026-11-02T00:00:00Z"])
    assert commits_reason(revert, "2026-11") == "a revert commit"
    assert (
        commits_reason(detail(["Revert the parser"], ["2026-11-02T00:00:00Z"]), "2026-11")
        == "a revert commit"
    )
    truncated = {**detail(["Add"], ["2026-11-02T00:00:00Z"]), "commits": {"totalCount": 150, "nodes": []}}
    assert commits_reason(truncated, "2026-11") == "over 100 commits"


def test_content_reason_rejects_generated_minified_data_and_fences() -> None:
    assert content_reason(SOURCE) is None
    assert content_reason("// Code generated by protoc-gen-go. DO NOT EDIT.\n" + SOURCE) == "generated header"
    assert content_reason("var a=1;" * 500) == "minified"
    table = "static const int t[] = {\n" + "\n".join(
        "  0x1f, 0x2e, 0x3d, 0x4c, 123, 456," for _ in range(300)
    )
    assert content_reason(table + "\n};") == "numeric data"
    assert (
        content_reason('"""Example:\n\n```python\nx = 1\n```\n"""\n' + SOURCE)
        == "a Markdown fence line inside"
    )
    assert content_reason("/// ```\n/// let x = 1;\n/// ```\n" + SOURCE) is None


def test_copied_fraction_finds_code_moved_out_of_removed_files() -> None:
    assert copied_fraction(SOURCE, []) == 0.0
    assert copied_fraction(SOURCE, ["unrelated = True\n" * 10]) == 0.0
    halves = SOURCE.split("\n")
    assert copied_fraction(SOURCE, ["\n".join(halves[:80]), "\n".join(halves[80:])]) == 1.0


def test_removed_paths_picks_files_that_lost_enough_lines() -> None:
    files = [
        {"path": "pkg/sql/base.py", "changeType": "ADDED", "additions": 400, "deletions": 0},
        {"path": "pkg/sql.py", "changeType": "DELETED", "additions": 0, "deletions": 2000},
        {"path": "pkg/io.py", "changeType": "MODIFIED", "additions": 5, "deletions": 150},
        {"path": "pkg/util.py", "changeType": "MODIFIED", "additions": 3, "deletions": 4},
    ]
    assert removed_paths(files, "pkg/sql/base.py") == ["pkg/sql.py", "pkg/io.py"]


def test_body_is_one_fenced_block() -> None:
    assert body("\nfn main() {}\n\n", "rust") == "```rust\nfn main() {}\n```"


def test_interleave_takes_languages_in_turn() -> None:
    found = [
        {"url": f"https://github.com/o/r/blob/x/{i}.{ext}", "lang": (ext, group)}
        for i in range(3)
        for ext, group in (("py", "Python"), ("rs", "Rust"))
    ] + [{"url": "https://github.com/o/r/blob/x/a.hs", "lang": ("haskell", "Haskell/OCaml")}]
    groups = [candidate["lang"][1] for candidate in interleave(found)]
    assert groups[:3] == ["Haskell/OCaml", "Python", "Rust"]
    assert groups[3:] == ["Python", "Rust", "Python", "Rust"]
    assert interleave(list(reversed(found))) == interleave(found)


def offline(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, answers: list[dict]) -> None:
    """github's requests answered in turn from answers, cached under tmp_path."""
    replies = iter(answers)
    monkeypatch.setattr(github, "CACHE", tmp_path)
    monkeypatch.setattr(github, "_request", lambda _url, _payload: next(replies))
    monkeypatch.setattr(github.time, "sleep", lambda _seconds: None)


def test_a_new_month_asks_for_repo_metadata_again(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    info = {
        "licenseInfo": {"spdxId": "MIT"},
        "stargazerCount": 5000,
        "createdAt": "2015-01-01T00:00:00Z",
        "isArchived": False,
        "isFork": False,
    }
    answers = [
        {"data": {f"r{i}": {**info, "isArchived": archived} for i in range(len(github.REPOS))}}
        for archived in (False, True)
    ]
    offline(monkeypatch, tmp_path, answers)
    assert len(github.repos("2026-11")) == len(github.repos("2026-11")) == len(github.REPOS)
    assert github.repos("2026-12") == {}


def test_a_new_month_searches_for_namesakes_again(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    offline(monkeypatch, tmp_path, [{"items": [{"path": f"{month}/parser.py"}]} for month in ("nov", "dec")])
    assert github.namesakes("o/r", "src/parser.py", "2026-11") == ["nov/parser.py"]
    assert github.namesakes("o/r", "src/parser.py", "2026-11") == ["nov/parser.py"]
    assert github.namesakes("o/r", "src/parser.py", "2026-12") == ["dec/parser.py"]


URL = "https://github.com/FreeRDP/FreeRDP/blob/52075207e3fb114caa441f22afe12d0b94d30565/server/shadow/shadow_autodetect.c"
RUST_URL = "https://github.com/rust-lang/rust/blob/e231e211e55651a30bebb1f34101a0d6c59b92b3/library/alloc/src/collections/retain.rs"


def merged_pr(number: int, merged_at: str, base: str, merge: str, *paths: str) -> dict:
    """A PR as GitHub's search for a commit names it (PR_FIELDS): by a person, into the default branch,
    adding paths."""
    added = [{"path": path, "changeType": "ADDED", "additions": 60, "deletions": 0} for path in paths]
    return {
        "number": number,
        "url": f"https://github.com/o/r/pull/{number}",
        "title": "Add a module",
        "mergedAt": merged_at,
        "baseRefName": "main",
        "baseRefOid": base,
        "changedFiles": len(paths),
        "author": {"login": "someone", "__typename": "User"},
        "labels": {"nodes": []},
        "mergeCommit": {"oid": merge},
        "files": {"nodes": added},
    }


FREERDP_SHA = "52075207e3fb114caa441f22afe12d0b94d30565"
RUST_SHA = "e231e211e55651a30bebb1f34101a0d6c59b92b3"
# FreeRDP/FreeRDP#14125, merged as URL's commit
FREERDP_PR = merged_pr(
    14125,
    "2026-11-10T18:49:29Z",
    "7e8f117206c268b7c366beeb0b8cd6b4c7a2b65b",
    FREERDP_SHA,
    "server/shadow/shadow_autodetect.c",
)
# rust-lang/rust#166588, the rollup that merged RUST_URL's commit
ROLLUP_PR = merged_pr(
    166588,
    "2026-11-26T17:46:20Z",
    "86e8c946f12c16ad26be9e4813cec57232290d99",
    "b3d5b3ffa10b2a162f2a2b001378d46e32ec3980",
)
# rust-lang/rust#164252, merged as RUST_URL's commit
RETAIN_PR = merged_pr(
    164252,
    "2026-11-26T17:46:21Z",
    "137d1d49458b73b7b85d2c1599d8730886d65e47",
    RUST_SHA,
    "library/alloc/src/collections/retain.rs",
)


def merged(language: str, *prs: dict, spdx: str = "Apache-2.0") -> dict:
    """GitHub's answer to MERGED: the repo's license and language, and the PRs the search found."""
    repository = {
        "licenseInfo": {"spdxId": spdx},
        "primaryLanguage": {"name": language},
        "defaultBranchRef": {"name": "main"},
    }
    return {"data": {"repository": repository, "search": {"nodes": list(prs)}}}


def detail_answer(authored: str = "2026-11-09T10:00:00Z") -> dict:
    """GitHub's answer to DETAIL: the PR's description and its one commit."""
    return {"data": {"repository": {"pullRequest": detail(["Add the file"], [authored])}}}


NO_NAMESAKES = {"items": []}  # the code search for files of the same name


def blob_pair(before: dict | None = None) -> dict:
    """GitHub's answer for the file at the merge commit and at the PR's base."""
    new = {"text": SOURCE + "\n", "isBinary": False, "byteSize": len(SOURCE) + 1}
    return {"data": {"repository": {"b0": new, "b1": before}}}


def test_fetch_reads_the_pr_merged_as_the_commit(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    answers = [
        *(merged("C", FREERDP_PR), detail_answer(), blob_pair(), NO_NAMESAKES),
        *(merged("Rust", ROLLUP_PR, RETAIN_PR), detail_answer(), blob_pair(), NO_NAMESAKES),
    ]
    offline(monkeypatch, tmp_path, answers)
    assert github.fetch(URL) == Item(
        "code",
        "github",
        URL,
        datetime(2026, 11, 10, 18, 49, 29, tzinfo=UTC),
        "Apache-2.0",
        "FreeRDP/FreeRDP:server/shadow/shadow_autodetect.c",
        f"```c\n{SOURCE}\n```",
    )
    rust = github.fetch(RUST_URL)
    assert not isinstance(rust, str)
    assert rust.published == datetime(2026, 11, 26, 17, 46, 21, tzinfo=UTC)


def test_fetch_refuses_files_it_cannot_date_or_license(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    assert github.fetch("https://github.com/FreeRDP/FreeRDP/blob/main/server/x.c") == (
        "not a file at a commit on GitHub"
    )
    offline(monkeypatch, tmp_path / "gpl", [merged("C", FREERDP_PR, spdx="GPL-3.0")])
    assert github.fetch(URL) == "license GPL-3.0"
    offline(monkeypatch, tmp_path / "rollup", [merged("Rust", ROLLUP_PR)])
    assert github.fetch(RUST_URL) == "no pull request merged as this commit"
    offline(
        monkeypatch,
        tmp_path / "base",
        [merged("C", FREERDP_PR), detail_answer(), blob_pair({"text": "old", "isBinary": False})],
    )
    assert github.fetch(URL) == "already at the PR's base"
    # a URL added by hand meets the checks find() makes: here, a commit written in October
    offline(
        monkeypatch, tmp_path / "october", [merged("C", FREERDP_PR), detail_answer("2026-10-27T09:00:00Z")]
    )
    assert github.fetch(URL) == "a commit from before the month"
    # and the listing's checks: the PR's author, the file's place in the PR, its path
    bot = {**FREERDP_PR, "author": {"login": "renovate", "__typename": "Bot"}}
    offline(monkeypatch, tmp_path / "bot", [merged("C", bot)])
    assert github.fetch(URL) == "bot author"
    unlisted = {**FREERDP_PR, "files": {"nodes": []}}
    offline(monkeypatch, tmp_path / "unlisted", [merged("C", unlisted)])
    assert github.fetch(URL) == "not a file of 60 or more lines that the PR added"
    vendored = f"https://github.com/FreeRDP/FreeRDP/blob/{FREERDP_SHA}/vendor/dep/impl.c"
    vendor_pr = merged_pr(
        1,
        "2026-11-10T18:49:29Z",
        "7e8f117206c268b7c366beeb0b8cd6b4c7a2b65b",
        FREERDP_SHA,
        "vendor/dep/impl.c",
    )
    offline(monkeypatch, tmp_path / "vendored", [merged("C", vendor_pr)])
    assert github.fetch(vendored) == "in vendor/"
