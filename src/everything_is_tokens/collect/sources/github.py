"""Code: whole source files newly added by pull requests merged in the month, from a fixed pool of
mature (1,000+ stars, created before 2024), permissively licensed GitHub repositories.

Every merged PR of every pool repo is listed through the GraphQL search API. A file is a candidate
when the PR added it, its extension names a language below, its path isn't vendored, generated, a
fixture, snapshot, data or translation, and the PR merged into the default branch, wasn't authored
by a bot, isn't a revert or backport, has no AI label, and touched at most 100 files.

Candidates are taken in sha1(url) order within each language group, one group at a time in turn.
Each is then checked: no commit before the month, no AI co-author trailer or AI disclosure, the path
absent at the PR's base, no generated header, minified or data-like text, and at most half its lines
taken from files the PR deleted or cut down.

At most 3 files per repo, 2 per PR author, 1 per PR and 10 per language. The URL is the file's blob at
the merge commit. fetch(url) reads the rest from GitHub: published is the mergedAt of the PR merged as
that commit, which must have added the file; the license is the repo's SPDX id, one of LICENSES.
GraphQL responses are cached under outputs/cache/github/.
"""

import hashlib
import itertools
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from functools import cache
from pathlib import PurePosixPath

import click
from tenacity import retry, stop_after_attempt, wait_exponential

from everything_is_tokens.collect import CACHE as CACHE_ROOT
from everything_is_tokens.collect import USER_AGENT, Item, check, in_month, month_bounds, skip, url_hash

CACHE = CACHE_ROOT / "github"
GRAPHQL = "https://api.github.com/graphql"
CODE_SEARCH = "https://api.github.com/search/code"  # 10 requests a minute
REPOS = (
    # Python
    "pandas-dev/pandas", "scikit-learn/scikit-learn", "scipy/scipy", "home-assistant/core",
    "huggingface/transformers", "apache/airflow", "pydantic/pydantic",
    # Rust
    "rust-lang/rust", "servo/servo", "pola-rs/polars", "apache/datafusion", "bevyengine/bevy",
    "tokio-rs/tokio",
    # Go
    "kubernetes/kubernetes", "prometheus/prometheus", "containerd/containerd", "gohugoio/hugo",
    "traefik/traefik",
    # TypeScript / JavaScript
    "microsoft/vscode", "vercel/next.js", "sveltejs/svelte", "vitejs/vite", "supabase/supabase",
    # C
    "zephyrproject-rtos/zephyr", "fluent/fluent-bit", "FreeRDP/FreeRDP", "nginx/nginx", "libuv/libuv",
    # C++
    "duckdb/duckdb", "ClickHouse/ClickHouse", "godotengine/godot", "opencv/opencv", "ggml-org/llama.cpp",
    # Java / Kotlin
    "apache/kafka", "trinodb/trino", "apache/iceberg", "ktorio/ktor", "detekt/detekt",
    # Swift
    "swiftlang/swift", "vapor/vapor", "apple/swift-nio",
    # Haskell / OCaml
    "PostgREST/postgrest", "haskell/haskell-language-server", "ocaml/dune", "ocaml/merlin",
    # Julia / R
    "JuliaLang/julia", "MakieOrg/Makie.jl", "Rdatatable/data.table",
    # Shell
    "ohmyzsh/ohmyzsh", "nvm-sh/nvm",
)  # fmt: skip
LICENSES = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "MPL-2.0"}
MIN_STARS = 1_000
CREATED_BEFORE = datetime(2024, 1, 1, tzinfo=UTC)
PER_REPO, PER_AUTHOR, PER_LANGUAGE = 3, 2, 10
MAX_PR_FILES = 100  # the files connection's page; bigger PRs are mass moves, vendoring or codegen
MIN_ADDED_LINES = 60  # fewer lines can't make 4,000 bytes
WINDOW_DAYS = 3  # search returns at most 1,000 PRs per query
COPIED = 0.5  # share of a file's lines found in code the PR removed
# extension: (fence tag, language group for the per-language cap); ".h" follows the repo's language
LANGUAGES = {
    ".py": ("python", "Python"), ".rs": ("rust", "Rust"), ".go": ("go", "Go"),
    ".ts": ("typescript", "TS/JS"), ".tsx": ("tsx", "TS/JS"), ".mts": ("typescript", "TS/JS"),
    ".js": ("javascript", "TS/JS"), ".jsx": ("jsx", "TS/JS"), ".mjs": ("javascript", "TS/JS"),
    ".c": ("c", "C"), ".cc": ("cpp", "C++"), ".cpp": ("cpp", "C++"), ".cxx": ("cpp", "C++"),
    ".hpp": ("cpp", "C++"), ".hh": ("cpp", "C++"), ".java": ("java", "Java/Kotlin"),
    ".kt": ("kotlin", "Java/Kotlin"), ".swift": ("swift", "Swift"), ".hs": ("haskell", "Haskell/OCaml"),
    ".ml": ("ocaml", "Haskell/OCaml"), ".mli": ("ocaml", "Haskell/OCaml"), ".jl": ("julia", "Julia/R"),
    ".r": ("r", "Julia/R"), ".sql": ("sql", "SQL"), ".sh": ("bash", "Shell"), ".bash": ("bash", "Shell"),
    ".zsh": ("zsh", "Shell"),
}  # fmt: skip
EXCLUDED_DIRS = {
    "vendor", "vendored", "third_party", "third-party", "thirdparty", "external", "extern", "deps",
    "node_modules", "fixtures", "fixture", "testdata", "test-data", "test_data", "__snapshots__",
    "snapshots", "snapshot", "golden", "goldens", "data", "locale", "locales", "i18n", "l10n",
    "translations", "generated", "gen", "dist", "build", "out", "site-packages", "subprojects",
    ".agents", ".claude", ".cursor", ".codex", ".gemini", ".github",
}  # fmt: skip
EXCLUDED_NAMES = re.compile(
    r"\.min\.|_pb2|\.pb\.|\.pb-c\.|generated|\.gen\.|_gen\.|\.d\.ts$|\.g\.dart$", re.I
)
GENERATED = re.compile(
    r"code generated|do not edit|@generated|auto-?generated|automatically generated"
    r"|generated (?:by|from|with|using)|this file (?:is|was) generated",
    re.I,
)
AI_TOOLS = (
    r"claude|anthropic|copilot|cursor|codex|chatgpt|openai|gpt-?\d|gemini|devin|aider|jules|windsurf"
    r"|codeium|ampcode|junie|kiro|tabnine|qwen|deepseek|grok|opencode|llm"
)
AI_TRAILER = re.compile(
    rf"^\s*(?:co-authored|generated|assisted|made-with)(?:-by)?:.*\b(?:{AI_TOOLS}|amp)\b", re.I | re.M
)
AI_DISCLOSURE = re.compile(
    rf"(?:generated|written|authored|created|assisted|co-?authored)\s+(?:\w+\s+){{0,3}}(?:with|by|using)"
    rf"\s+(?:\w+\s+){{0,3}}(?:ai\b|an? llm|{AI_TOOLS})|\bai[- ](?:generated|assisted|written)\b|🤖",
    re.I,
)
AI_LABEL = re.compile(
    r"\b(?:ai|llm|gpt|copilot|claude|codex|cursor|gemini)[- _:]?"
    r"(?:assisted|generated|written|authored|agent|coded)\b",
    re.I,
)
UNCHECKED_BOX = re.compile(r"^\s*[-*]\s*\[ \].*$", re.M)
BOT_LOGIN = re.compile(r"bot$|\[bot\]$", re.I)
NOT_ORIGINAL = re.compile(r"^\s*(?:\[[^\]]*\]\s*)*(?:revert|backport|cherry[- ]pick)|\(backport", re.I)
REVERT = re.compile(r"^revert\b|this reverts commit", re.I | re.M)
FENCE_LINE = re.compile(r"^ {0,3}```", re.M)

REPO_FIELDS = """
  nameWithOwner stargazerCount createdAt isArchived isFork licenseInfo { spdxId }
  primaryLanguage { name } defaultBranchRef { name }
"""
PR_FIELDS = """
  number url title mergedAt baseRefName baseRefOid changedFiles
  author { login __typename }
  labels(first: 20) { nodes { name } }
  mergeCommit { oid }
  files(first: 100) { nodes { path changeType additions deletions } }
"""
SEARCH = f"""
query($q: String!, $after: String) {{
  search(query: $q, type: ISSUE, first: 50, after: $after) {{
    issueCount
    pageInfo {{ hasNextPage endCursor }}
    nodes {{ ... on PullRequest {{ {PR_FIELDS} }} }}
  }}
}}
"""
DETAIL = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) { pullRequest(number: $number) {
    body
    commits(first: 100) { totalCount nodes { commit { message authoredDate } } }
  } }
}
"""
# The repo's license and language, and the PRs search finds for a commit. (A commit's
# associatedPullRequests won't do: for a PR merged in a rollup, as in rust-lang/rust, it's the rollup.)
MERGED = f"""
query($owner: String!, $name: String!, $q: String!) {{
  repository(owner: $owner, name: $name) {{
    licenseInfo {{ spdxId }} primaryLanguage {{ name }} defaultBranchRef {{ name }}
  }}
  search(query: $q, type: ISSUE, first: 100) {{
    nodes {{ ... on PullRequest {{ {PR_FIELDS} }} }}
  }}
}}
"""
BLOB_URL = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/blob/([0-9a-f]{40})/(.+)")


@cache
def _token() -> str:
    return subprocess.run(
        ["gh", "auth", "token"],  # noqa: S607 -- gh from PATH is the logged-in gh CLI
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


@retry(stop=stop_after_attempt(5), wait=wait_exponential(min=10, max=120), reraise=True)
def _request(url: str, payload: bytes | None) -> dict:
    """JSON from the GitHub API: a GET, or a POST of payload."""
    headers = {"Authorization": f"bearer {_token()}", "User-Agent": USER_AGENT}
    request = urllib.request.Request(url, data=payload, headers=headers)  # noqa: S310 -- https API URLs only
    with urllib.request.urlopen(request, timeout=120) as response:  # noqa: S310 -- https API URLs only
        answer = json.load(response)
    if answer.get("errors"):
        msg = f"GitHub API errors: {answer['errors']}"
        raise RuntimeError(msg)
    return answer


def cached(url: str, payload: bytes | None, spacing: float, month: str = "") -> dict:
    """_request, cached on disk by its payload (a POST) or URL (a GET); an answer that changes over
    time names the month whose run it serves, and is kept in that month's folder. spacing is the
    pause after a real request."""
    key = hashlib.sha1(payload or url.encode()).hexdigest()  # noqa: S324 -- a cache key, not security
    path = CACHE / month / f"{key}.json"
    if path.exists():
        return json.loads(path.read_text())
    answer = _request(url, payload)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(answer))
    time.sleep(spacing)
    return answer


def graphql(query: str, variables: dict, month: str = "") -> dict:
    payload = json.dumps({"query": query, "variables": variables}, sort_keys=True).encode()
    return cached(GRAPHQL, payload, 0.5, month)["data"]


def namesakes(repo: str, path: str, month: str) -> list[str]:
    """Other paths in the repo's default branch with the same file name, by code search in the
    month's run."""
    name = PurePosixPath(path).name
    query = urllib.parse.quote(f"filename:{name} repo:{repo}")
    found = cached(f"{CODE_SEARCH}?q={query}&per_page=100", None, 6.5, month)["items"]
    return sorted({hit["path"] for hit in found if PurePosixPath(hit["path"]).name == name} - {path})[:10]


def repo_reason(info: dict | None) -> str | None:
    """Why a pool repo can't supply documents, or None."""
    if info is None:
        return "not found"
    spdx = (info["licenseInfo"] or {}).get("spdxId")
    if spdx not in LICENSES:
        return f"license {spdx}"
    if info["stargazerCount"] < MIN_STARS:
        return f"{info['stargazerCount']} stars"
    if datetime.fromisoformat(info["createdAt"]) >= CREATED_BEFORE:
        return f"created {info['createdAt']}"
    if info["isArchived"] or info["isFork"]:
        return "archived or a fork"
    return None


def repos(month: str) -> dict[str, dict]:
    """The pool's eligible repos by owner/name, with their metadata as of the month's run."""
    parts = []
    for i, full in enumerate(REPOS):
        owner, name = full.split("/")
        parts.append(f'r{i}: repository(owner: "{owner}", name: "{name}") {{{REPO_FIELDS}}}')
    data = graphql("{" + "\n".join(parts) + "}", {}, month)
    eligible = {}
    for i, full in enumerate(REPOS):
        info = data[f"r{i}"]
        if (reason := repo_reason(info)) is not None:
            click.echo(f"skip repo {full}: {reason}", err=True)
            continue
        eligible[full] = info
    return eligible


def windows(month: str) -> list[tuple[datetime, datetime]]:
    """[start, end) spans of WINDOW_DAYS covering the month."""
    start, end = month_bounds(month)
    spans = []
    while start < end:
        spans.append((start, min(start + timedelta(days=WINDOW_DAYS), end)))
        start += timedelta(days=WINDOW_DAYS)
    return spans


def merged_prs(repo: str, month: str) -> list[dict]:
    """Every PR of the repo merged in the month."""
    prs = []
    for start, end in windows(month):
        last = (end - timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        query = f"repo:{repo} is:pr is:merged merged:{start.strftime('%Y-%m-%dT%H:%M:%SZ')}..{last}"
        after = None
        while True:
            result = graphql(SEARCH, {"q": query, "after": after})["search"]
            if result["issueCount"] > 1000:  # noqa: PLR2004 -- GitHub search's result cap
                click.echo(f"warning: {query} has {result['issueCount']} PRs; search returns 1,000", err=True)
            prs += [node for node in result["nodes"] if node]
            if not result["pageInfo"]["hasNextPage"]:
                break
            after = result["pageInfo"]["endCursor"]
    return [pr for pr in prs if in_month(datetime.fromisoformat(pr["mergedAt"]), month)]


def pr_reason(pr: dict, default_branch: str) -> str | None:
    """Why none of the PR's files can be a document, judging by its listing, or None."""
    author = pr["author"] or {"login": "ghost", "__typename": "User"}
    if author["__typename"] == "Bot" or BOT_LOGIN.search(author["login"]):
        return "bot author"
    if pr["baseRefName"] != default_branch:
        return "not merged into the default branch"
    if NOT_ORIGINAL.search(pr["title"]):
        return "revert or backport"
    if pr["changedFiles"] > MAX_PR_FILES:
        return f"over {MAX_PR_FILES} files"
    if any(AI_LABEL.search(label["name"]) for label in pr["labels"]["nodes"]):
        return "AI label"
    return None


def language(path: str, repo_language: str | None) -> tuple[str, str] | None:
    """(fence tag, language group) of a source file, or None for other files."""
    suffix = PurePosixPath(path).suffix
    if suffix == ".h":
        return ("cpp", "C++") if repo_language in {"C++", "Swift"} else ("c", "C")
    return LANGUAGES.get(".r" if suffix == ".R" else suffix)


def path_reason(path: str) -> str | None:
    """Why a path names a file that isn't hand-written source, or None."""
    parts = PurePosixPath(path).parts
    if excluded := EXCLUDED_DIRS.intersection(part.lower() for part in parts[:-1]):
        return f"in {sorted(excluded)[0]}/"
    if EXCLUDED_NAMES.search(parts[-1]):
        return "generated, minified or declaration file name"
    return None


def ai_reason(body: str, messages: list[str]) -> str | None:
    """Why a PR's description or commit messages say AI wrote it, or None."""
    if any(AI_TRAILER.search(message) for message in messages):
        return "AI co-author trailer"
    if any(AI_DISCLOSURE.search(message) for message in messages):
        return "AI disclosure in a commit"
    if AI_DISCLOSURE.search(UNCHECKED_BOX.sub("", body)):
        return "AI disclosure in the PR"
    return None


def content_reason(text: str) -> str | None:
    """Why a file's text isn't hand-written source to score, or None."""
    lines = text.split("\n")
    if GENERATED.search("\n".join(lines[:40])):
        return "generated header"
    if FENCE_LINE.search(text):
        return "a Markdown fence line inside"
    if max(map(len, lines)) > 1000 or len(text) / len(lines) > 120:  # noqa: PLR2004 -- minified or one-line data
        return "minified"
    visible = re.sub(r"\s", "", text)
    if len(re.findall(r"[0-9,]|0x", visible)) > 0.4 * len(visible):
        return "numeric data"
    return None


def significant_lines(text: str) -> set[str]:
    """Stripped lines long enough to mean something on their own."""
    return {line.strip() for line in text.split("\n") if len(line.strip()) >= 12}  # noqa: PLR2004 -- skips braces and short boilerplate


def copied_fraction(text: str, removed: list[str]) -> float:
    """Share of the file's significant lines that appear in code the PR deleted or cut."""
    mine = significant_lines(text)
    if not mine or not removed:
        return 0.0
    theirs = set().union(*(significant_lines(old) for old in removed))
    return len(mine & theirs) / len(mine)


def blobs(repo: str, expressions: list[str]) -> list[dict | None]:
    """The git objects "<oid>:<path>" of the repo, None for those missing."""
    if not expressions:
        return []
    owner, name = repo.split("/")
    variables: dict = {f"e{i}": expression for i, expression in enumerate(expressions)}
    declared = ", ".join(f"$e{i}: String!" for i in range(len(expressions)))
    fields = "\n".join(
        f"b{i}: object(expression: $e{i}) {{ ... on Blob {{ text isBinary byteSize }} }}"
        for i in range(len(expressions))
    )
    query = f'query({declared}) {{ repository(owner: "{owner}", name: "{name}") {{ {fields} }} }}'
    data = graphql(query, variables)["repository"]
    return [data[f"b{i}"] for i in range(len(expressions))]


def body(text: str, tag: str) -> str:
    return f"```{tag}\n{text.strip(chr(10))}\n```"


def candidates(repo: str, info: dict, month: str, rejected: Counter) -> list[dict]:
    """The repo's added source files from PRs merged in the month, before the per-file checks."""
    found = []
    repo_language = (info["primaryLanguage"] or {}).get("name")
    for pr in merged_prs(repo, month):
        if pr["files"] is None or pr["mergeCommit"] is None:
            rejected["PR: no file list or merge commit from GitHub"] += 1
            continue
        added = [
            (changed["path"], lang)
            for changed in pr["files"]["nodes"]
            if changed is not None
            and changed["changeType"] == "ADDED"
            and changed["additions"] >= MIN_ADDED_LINES
            and (lang := language(changed["path"], repo_language)) is not None
        ]
        if added and (reason := pr_reason(pr, info["defaultBranchRef"]["name"])) is not None:
            rejected[f"PR: {reason}"] += len(added)
            continue
        for path, lang in added:
            if (reason := path_reason(path)) is not None:
                rejected[f"path: {reason}"] += 1
                continue
            url = f"https://github.com/{repo}/blob/{pr['mergeCommit']['oid']}/{path}"
            found.append({"repo": repo, "pr": pr, "path": path, "url": url, "lang": lang})
    return found


def commits_reason(detail: dict, month: str) -> str | None:
    """Why a PR's commits or description rule its files out, or None."""
    commits = detail["commits"]
    if commits["totalCount"] > len(commits["nodes"]):
        return "over 100 commits"
    first = min(datetime.fromisoformat(node["commit"]["authoredDate"]) for node in commits["nodes"])
    if first < month_bounds(month)[0]:
        return "a commit from before the month"
    if any(REVERT.search(node["commit"]["message"]) for node in commits["nodes"]):
        return "a revert commit"
    return ai_reason(detail["body"], [node["commit"]["message"] for node in commits["nodes"]])


def removed_paths(files: list[dict], path: str) -> list[str]:
    """The PR's other files that lost enough lines to be where the added file came from, biggest first."""
    added = next(f for f in files if f["path"] == path)
    floor = max(20, 0.3 * added["additions"])
    cut = [f for f in files if f["changeType"] != "ADDED" and f["deletions"] >= floor]
    return [f["path"] for f in sorted(cut, key=lambda f: -f["deletions"])[:10]]


def copy_reason(candidate: dict, text: str, month: str) -> str | None:
    """Why the file looks copied from one already in the repo, or None: most of its lines are in the
    files the PR deleted or cut, or in one file of the same name."""
    repo, pr, path = candidate["repo"], candidate["pr"], candidate["path"]
    files = [f for f in pr["files"]["nodes"] if f is not None]
    removed = blobs(repo, [f"{pr['baseRefOid']}:{other}" for other in removed_paths(files, path)])
    if copied_fraction(text, [old["text"] for old in removed if old and old["text"]]) > COPIED:
        return "copied from code the PR removed"
    same_name = blobs(repo, [f"{pr['baseRefOid']}:{other}" for other in namesakes(repo, path, month)])
    if any(copied_fraction(text, [old["text"]]) > COPIED for old in same_name if old and old["text"]):
        return "copied from a file of the same name"
    return None


def added(repo: str, merge: str, base: str, path: str) -> tuple[str | None, str]:
    """(why the file isn't text added by the PR merged as commit `merge`, or None; its text)."""
    new, before = blobs(repo, [f"{merge}:{path}", f"{base}:{path}"])
    if new is None or new["isBinary"] or new["text"] is None:
        return "missing or binary at the merge commit", ""
    if before is not None:
        return "already at the PR's base", ""
    return None, new["text"]


def file_reason(repo: str, pr: dict, default_branch: str, path: str, month: str) -> str | None:
    """Why a file a PR merged in the month can't be a document, or None: the PR's listing (author,
    branch, title, size, labels), not a file of enough lines the PR added, a vendored or generated path, a
    commit from before the month, AI help, a file that isn't new text, or one copied from code already in
    the repo. fetch() asks this of every URL, listed or added by hand."""
    if (reason := pr_reason(pr, default_branch)) is not None:
        return reason
    files = [f for f in (pr["files"] or {"nodes": []})["nodes"] if f is not None]
    entry = next((f for f in files if f["path"] == path), None)
    if entry is None or entry["changeType"] != "ADDED" or entry["additions"] < MIN_ADDED_LINES:
        return f"not a file of {MIN_ADDED_LINES} or more lines that the PR added"
    if (reason := path_reason(path)) is not None:
        return reason
    owner, name = repo.split("/")
    detail = graphql(DETAIL, {"owner": owner, "name": name, "number": pr["number"]})
    if (reason := commits_reason(detail["repository"]["pullRequest"], month)) is not None:
        return reason
    reason, text = added(repo, pr["mergeCommit"]["oid"], pr["baseRefOid"], path)
    return reason or content_reason(text) or copy_reason({"repo": repo, "pr": pr, "path": path}, text, month)


def interleave(found: list[dict]) -> list[dict]:
    """Candidates in sha1(url) order within each language group, taking one group at a time in turn,
    so every language gets its share before any reaches its cap."""
    groups: dict[str, list[dict]] = {}
    for candidate in sorted(found, key=lambda c: url_hash(c["url"])):
        groups.setdefault(candidate["lang"][1], []).append(candidate)
    rounds = itertools.zip_longest(*(groups[name] for name in sorted(groups)))
    return [candidate for round_ in rounds for candidate in round_ if candidate is not None]


def fetch(url: str) -> Item | str:
    """The file at a blob URL, as one fenced block."""
    match = BLOB_URL.fullmatch(url)
    if match is None:
        return "not a file at a commit on GitHub"
    repo, oid, path = match.groups()
    owner, name = repo.split("/")
    query = {"owner": owner, "name": name, "q": f"repo:{repo} is:pr is:merged {oid}"}
    answer = graphql(MERGED, query)
    spdx = (answer["repository"]["licenseInfo"] or {}).get("spdxId")
    lang = language(path, (answer["repository"]["primaryLanguage"] or {}).get("name"))
    merged = [pr for pr in answer["search"]["nodes"] if pr and pr["mergeCommit"] == {"oid": oid}]
    if spdx not in LICENSES:
        return f"license {spdx}"
    if lang is None:
        return "not a source file in one of the languages"
    if not merged:
        return "no pull request merged as this commit"
    pr = merged[0]
    published = datetime.fromisoformat(pr["mergedAt"])
    default_branch = answer["repository"]["defaultBranchRef"]["name"]
    if (reason := file_reason(repo, pr, default_branch, path, f"{published:%Y-%m}")) is not None:
        return reason
    _, text = added(repo, oid, pr["baseRefOid"], path)
    return Item("code", "github", url, published, spdx, f"{repo}:{path}", body(text, lang[0]))


def refusal(url: str, month: str) -> str | None:
    """Why fetch(url) gives no document for the month, or None."""
    item = fetch(url)
    return item if isinstance(item, str) else check(item, month)


def find(month: str, limit: int) -> Iterator[str]:
    eligible = repos(month)
    rejected: Counter = Counter()
    pool = interleave([c for repo, info in eligible.items() for c in candidates(repo, info, month, rejected)])
    per_repo: Counter = Counter()
    per_author: Counter = Counter()
    per_language: Counter = Counter()
    used_prs: set[str] = set()
    found = 0
    click.echo(f"github: {len(pool)} candidate files from {len(eligible)} repos", err=True)
    try:
        for candidate in pool:
            pr, group = candidate["pr"], candidate["lang"][1]
            author = (pr["author"] or {"login": "ghost"})["login"]
            if pr["url"] in used_prs or per_repo[candidate["repo"]] >= PER_REPO:
                continue
            if per_author[author] >= PER_AUTHOR or per_language[group] >= PER_LANGUAGE:
                continue
            reason = refusal(candidate["url"], month)
            if reason is not None:
                rejected["size out of bounds" if "bytes" in reason else reason] += 1
                skip(candidate["url"], reason)
                continue
            used_prs.add(pr["url"])
            per_repo[candidate["repo"]] += 1
            per_author[author] += 1
            per_language[group] += 1
            found += 1
            yield candidate["url"]
            if found == limit:
                return
    finally:
        click.echo(f"github rejections: {dict(rejected.most_common())}", err=True)
        click.echo(f"github per language: {dict(per_language.most_common())}", err=True)
