"""specs: design proposals from open-source projects, first posted in the month.

A document is the new proposal file that a pull request opened in the month adds to one of PROJECTS
(PEPs, Rust RFCs, KEPs, Swift Evolution, EIPs, ...), as of the PR's last commit before that month
ended. Skipped: PRs closed without merging, and bots'. At most PER_KEY documents share a project.

find() lists a proposal by its pull request URL. It screens pull requests by author and applies the
cap; fetch() makes every other check from the document's own records. fetch() keeps each answer it
reads under outputs/cache/specs/ as first given, so a rerun is offline; find()'s month-wide lists are
always refetched.
"""

import json
import re
import subprocess
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from itertools import islice

import lxml.etree
import lxml.html
import pypandoc

from everything_is_tokens import collect
from everything_is_tokens.collect import (
    Item,
    cached_get,
    html_to_markdown,
    month_bounds,
    month_days,
    normalize,
    refusal,
    skip,
    url_hash,
)

DOMAIN = "specs"
SOURCE = "specs"
PER_KEY = 2
PULL_URL = re.compile(r"https://github\.com/([^/]+/[^/]+)/pull/(\d+)")
GITHUB_API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
W3C_LICENSE = "https://www.w3.org/copyright/software-license-2023/"
BIP_LICENSES = {"BSD-2-Clause", "BSD-3-Clause", "CC0-1.0", "MIT", "PD", "CC-BY-4.0", "CC-BY-SA-4.0"}
DROP_SECTIONS = re.compile(
    r"(?:\d+\.|[A-Z]\.)?\s*(?:(?:normative |informative )?references|copyright|footnotes|"
    r"table of contents|release signoff checklist|implementation history|"
    r"authors?'? addresses|contributors)\s*",
    re.IGNORECASE,
)
AI_DISCLOSURE = re.compile(
    r"\b(?:generated|written|drafted|authored|prepared|produced|created|assisted|edited)\b[^.\n]{0,60}"
    r"\b(?:AI|LLMs?|large language models?|ChatGPT|Claude|Gemini|GPT-?\d|Copilot)\b"
    r"|\b(?:with the (?:help|assistance) of|using) (?:an? )?(?:AI|LLM|ChatGPT|Claude|Gemini|Copilot)\b",
    re.IGNORECASE,
)
PLACEHOLDER = re.compile(r"^(?:TODO|TBD)\b[^.\n]{0,40}\.?$", re.MULTILINE)
STUB_PLACEHOLDERS = 3
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
SECTION_NAMES = re.compile(r"summary|abstract|introduction|motivation|overview|background", re.IGNORECASE)
METADATA_LINE = re.compile(r"(?:[-*] +)?(?:\*\*)?[A-Z][\w ()'/-]{0,40}(?::\*\*|\*\*:|:)(?: |$)")
AUTHOR_LINE = re.compile(
    r"(?:[-*] +)?(?:\*\*)?(?:authors?|author\(s\)|owners?|champions?|sponsors?|reviewers?|approvers?|"
    r"review managers?|editors?|shepherds?)(?:\*\*)?:",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Project:
    key: str  # counts toward PER_KEY
    query: str  # GitHub search qualifiers naming the repositories
    path: str  # a regex matching the whole path of the proposal file a pull request adds
    license: str  # empty: read from the file's own "License:" header


PROJECTS = [
    # Languages
    # 81xx PEPs are the steering council elections, copied from a template each year.
    Project("peps", "repo:python/peps", r"peps/pep-(?!81\d\d)\d+\.rst", "CC0-1.0"),
    Project("rust-rfcs", "repo:rust-lang/rfcs", r"text/\d+-[^/]+\.md", "MIT OR Apache-2.0"),
    Project("swift", "repo:swiftlang/swift-evolution", r"proposals/(?:[^/]+/)?[^/]+\.md", "Apache-2.0"),
    Project("dart", "repo:dart-lang/language", r"(?:working|accepted)/.+\.md", "BSD-3-Clause"),
    # Infrastructure
    Project("keps", "repo:kubernetes/enhancements", r"keps/[^/]+/\d+-[^/]+/README\.md", "Apache-2.0"),
    Project("gateway-api", "repo:kubernetes-sigs/gateway-api", r"geps/gep-\d+/index\.md", "Apache-2.0"),
    Project("prometheus", "repo:prometheus/proposals", r"proposals/\d+-[^/]+\.md", "Apache-2.0"),
    Project("otel", "repo:open-telemetry/opentelemetry-specification", r"oteps/.+\.md", "Apache-2.0"),
    Project("tekton", "repo:tektoncd/community", r"teps/\d+-[^/]+\.md", "Apache-2.0"),
    Project("cilium", "repo:cilium/design-cfps", r"[^/]+/CFP-[^/]+\.md", "Apache-2.0"),
    # Applications and the web
    Project("matrix", "repo:matrix-org/matrix-spec-proposals", r"proposals/\d+-[^/]+\.md", "Apache-2.0"),
    Project("jupyter", "repo:jupyter/enhancement-proposals", r"[^/]+/[^/]+\.md", "BSD-3-Clause"),
    Project("w3c", "org:WICG org:w3c explainer", r"(?i)(?:.*/)?[^/]*explainer[^/]*\.md", W3C_LICENSE),
    Project(
        "edge-explainers", "repo:MicrosoftEdge/MSEdgeExplainers", r"(?i)(?:.*/)?explainer\.md", "CC-BY-4.0"
    ),
    # Ledgers
    Project("eips", "repo:ethereum/EIPs", r"EIPS/eip-[^/]+\.md", "CC0-1.0"),
    Project("bips", "repo:bitcoin/bips", r"bip-[^/]+\.md", ""),
]


def find(month: str, limit: int) -> Iterator[str]:
    yield from islice(proposal_urls(month), limit)


def fetch(url: str) -> Item | str:
    """The proposal a pull request URL adds, or why it can't be a document."""
    if (pull := PULL_URL.fullmatch(url)) and (project := project_of(pull[1])):
        return proposal_item(url, project, pull[1], int(pull[2]))
    return "not a pull request in one of PROJECTS"


def accepted(url: str, month: str) -> bool:
    """Whether fetch() makes the URL a document that passes check(); if not, say why."""
    if (reason := refusal(fetch(url), month)) is not None:
        skip(url, reason)
    return reason is None


def text_problem(body: str) -> str | None:
    """Why a converted text can't be a document, or None: an AI disclosure, or a stub whose sections
    are mostly placeholders."""
    if AI_DISCLOSURE.search(body):
        return "discloses AI authorship"
    if (placeholders := len(PLACEHOLDER.findall(outside_code(body)))) >= STUB_PLACEHOLDERS:
        return f"a stub with {placeholders} TODO or TBD placeholders"
    return None


def to_markdown(html: str) -> str:
    """html_to_markdown with every <pre> a fenced code block: pandoc indents one without a language,
    and reads a <pre> without <code> as a paragraph."""
    tree = lxml.html.fromstring(f"<html><body>{html}</body></html>")
    for pre in tree.iter("pre"):
        inner = pre.find("code")
        classes = f"{pre.get('class', '')} {inner.get('class', '') if inner is not None else ''}".split()
        language = next((name.removeprefix("language-") for name in classes if name != "sourceCode"), "text")
        text = lxml.etree.tostring(pre, method="text", encoding="unicode", with_tail=False)
        tail = pre.tail  # the text after the block, which clear() drops too
        pre.clear()
        pre.tail = tail
        code = lxml.html.Element("code", {"class": f"language-{language}"})
        code.text = text
        pre.append(code)
    return html_to_markdown(lxml.html.tostring(tree, encoding="unicode"))


def gh(path: str, **params: str) -> str:
    """GitHub's JSON answer to a GET, through the user's logged-in gh CLI."""
    args = [arg for key, value in params.items() for arg in ("-f", f"{key}={value}")]
    result = subprocess.run(  # noqa: S603 -- fixed gh command; the arguments are API paths and fields
        ["gh", "api", "-X", "GET", path, *args],  # noqa: S607 -- gh from PATH, the user's logged-in CLI
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def pull_request(path: str, **params: str) -> str:
    """gh()'s answer about one pull request, kept in outputs/cache/specs/ as first given."""
    kept = collect.CACHE / SOURCE / url_hash(f"{GITHUB_API}/{path}?{urllib.parse.urlencode(params)}")
    if not kept.exists():
        kept.parent.mkdir(parents=True, exist_ok=True)
        kept.write_text(gh(path, **params))
    return kept.read_text()


def pull_requests(query: str, month: str) -> list[dict]:
    first, last = month_days(month)
    created = f"{first}..{last}"
    found: list[dict] = []
    page = 1
    while True:
        result = json.loads(
            gh("search/issues", q=f"{query} is:pr created:{created}", per_page="100", page=str(page))
        )
        found += result["items"]
        if len(found) >= result["total_count"] or not result["items"]:
            return found
        page += 1


def proposal_candidates(month: str) -> list[tuple[str, Project, dict]]:
    """The month's pull requests in PROJECTS, each once, ordered by sha1(url)."""
    candidates = {
        pr["html_url"]: (pr["html_url"], project, pr)
        for project in PROJECTS
        for pr in pull_requests(project.query, month)
    }
    return sorted(candidates.values(), key=lambda candidate: url_hash(candidate[0]))


def proposal_urls(month: str) -> Iterator[str]:
    used: Counter[str] = Counter()
    for url, project, pr in proposal_candidates(month):
        if used[project.key] >= PER_KEY or pr["user"]["type"] == "Bot":
            continue
        repo = pr["repository_url"].removeprefix(f"{GITHUB_API}/repos/")
        if proposal_file(repo, pr["number"], project) is None:
            continue
        if accepted(url, month):
            used[project.key] += 1
            yield url


def project_of(repo: str) -> Project | None:
    """The project whose search names the repository or its owner."""
    names = {f"repo:{repo}".lower(), f"org:{repo.partition('/')[0]}".lower()}
    return next((project for project in PROJECTS if names & set(project.query.lower().split())), None)


def proposal_file(repo: str, number: int, project: Project) -> str | None:
    """The first file the pull request adds whose whole path matches the project's, or None."""
    files = json.loads(pull_request(f"repos/{repo}/pulls/{number}/files", per_page="100"))
    added = [f for f in files if f["status"] == "added" and re.fullmatch(project.path, f["filename"])]
    return added[0]["filename"] if added else None


def proposal_item(url: str, project: Project, repo: str, number: int) -> Item | str:
    """The proposal file a pull request adds, or why it can't be a document."""
    if (filename := proposal_file(repo, number, project)) is None:
        return "adds no proposal file"
    pr = json.loads(pull_request(f"repos/{repo}/pulls/{number}"))
    commits = json.loads(pull_request(f"repos/{repo}/pulls/{number}/commits", per_page="100"))
    if (problem := pr_problem(pr, commits)) is not None:
        return problem
    posted = datetime.fromisoformat(pr["created_at"])
    if (text := text_in_month(repo, commits, filename, f"{posted:%Y-%m}")) is None:
        return "no commit of the file before the month ended"
    title, body, own_license = proposal_markdown(filename, text, pr["title"])
    if not project.license and own_license not in BIP_LICENSES:
        return f"license {own_license or 'missing'}"
    if (problem := text_problem(body)) is not None:
        return problem
    return Item(DOMAIN, SOURCE, url, posted, project.license or own_license, title, body)


def pr_problem(pr: dict, commits: list[dict]) -> str | None:
    """Why the pull request can't carry a document of the month it was opened in, or None. A commit
    written before that month means the proposal existed before it was posted, as the code source
    also asks."""
    if pr["state"] == "closed" and not pr["merged_at"]:
        return "closed without merging"
    if len(commits) >= 100:  # noqa: PLR2004 -- one page of the commit list: any later commits go unread
        return "100 or more commits"
    start = month_bounds(f"{datetime.fromisoformat(pr['created_at']):%Y-%m}")[0]
    if any(datetime.fromisoformat(c["commit"]["author"]["date"]) < start for c in commits):
        return "a commit from before the month: an earlier draft"
    return None


def text_in_month(repo: str, commits: list[dict], filename: str, month: str) -> str | None:
    """The file as of the pull request's last commit before the month ended, so recollecting a past
    month doesn't pick up later edits; None if the file isn't in that commit."""
    end = month_bounds(month)[1]
    shas = [c["sha"] for c in commits if datetime.fromisoformat(c["commit"]["committer"]["date"]) < end]
    if not shas:
        return None
    raw = cached_get(f"{RAW}/{repo}/{shas[-1]}/{urllib.parse.quote(filename)}", SOURCE, missing_ok=True)
    return raw.decode() or None


def proposal_markdown(filename: str, text: str, pr_title: str) -> tuple[str, str, str]:
    """Title, Markdown body and the file's own License: header ("" if none) of a proposal file."""
    text = text.replace("\r\n", "\n")
    fields: dict[str, str] = {}
    if filename.endswith(".rst"):
        header, _, text = text.partition("\n\n")
        fields = header_fields(header)
        text = rst_roles(text)
        html = pypandoc.convert_text(
            text, "html", format="rst", sandbox=True
        )  # no RST include of local files
    else:
        if front := re.match(r"---\n(.*?)\n---\n", text, re.DOTALL):
            fields = header_fields(front.group(1))
            text = text[front.end() :]
        text = re.sub(r"<!--\s*toc\s*-->.*?<!--\s*/toc\s*-->", "", text, flags=re.DOTALL | re.IGNORECASE)
        if preamble := re.match(r"\s*(```|<pre>)\n(.*?)\n(```|</pre>)\n", text, re.DOTALL):
            fields = header_fields(preamble.group(2))
            text = text[preamble.end() :]
        html = pypandoc.convert_text(text, "html", format="gfm", sandbox=True)
    body = to_markdown(html)
    title = fields.get("title", "")
    heading = re.match(r"\s*#{1,6} (.+)\n", body)
    if heading and not SECTION_NAMES.fullmatch(heading.group(1)):
        title = title or heading.group(1)
        body = body[heading.end() :]
    body = drop_contacts(drop_sections(shift_headings(drop_metadata(body))))
    return (title or pr_title).strip(), normalize(body), fields.get("license", "")


def header_fields(header: str) -> dict[str, str]:
    """RFC 822-style "Key: value" lines (PEP headers, EIP front matter, BIP preambles)."""
    return {
        match.group(1).strip().lower(): match.group(2).strip()
        for match in re.finditer(r"^\s*([A-Za-z][\w -]*):[ \t]*(.*)$", header, re.MULTILINE)
    }


def rst_roles(text: str) -> str:
    """Sphinx roles pandoc doesn't know: :pep:`8` -> PEP 8, :rfc:`9110` -> RFC 9110, others -> code."""
    text = re.sub(r":pep:`(?:[^`<]*<)?(\d+)[^`]*`", r"PEP \1", text)
    text = re.sub(r":rfc:`(?:[^`<]*<)?(\d+)[^`]*`", r"RFC \1", text)
    return re.sub(r":[\w:.-]+:`~?([^`<]*?)\s*(?:<[^`]*>)?`", r"``\1``", text)


def drop_metadata(body: str) -> str:
    """Drop author lines anywhere, and the "Key: value" lines (with their indented continuations)
    above the first heading: the authors, dates, status and links proposals open with."""
    kept: list[str] = []
    above_headings, dropping, fenced = True, False, False
    for line in body.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        if fenced or line.startswith("```"):
            kept.append(line)
            dropping = False
            continue
        if line.startswith("#"):
            above_headings = False
        if dropping and (line.startswith(" ") or not line):
            kept.append("")
            continue
        dropping = bool(AUTHOR_LINE.match(line) or (above_headings and METADATA_LINE.match(line)))
        if not dropping:
            kept.append(line)
    return "\n".join(kept)


def drop_contacts(markdown: str) -> str:
    """Drop each line outside code that holds an email address (registration templates' contact
    people, author bylines), with the term above it when the line is a definition."""
    kept: list[str] = []
    fenced = False
    for line in markdown.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        if fenced or not EMAIL.search(line):
            kept.append(line)
            continue
        if line.startswith(": "):
            while kept and not kept[-1].strip():
                kept.pop()
            if kept:
                kept.pop()
    return "\n".join(kept)


def shift_headings(body: str) -> str:
    """Body headings start at ##: if the body still has a level-1 heading, every heading goes down one.
    Lines in code blocks stay as they are."""
    if not re.search(r"^# ", outside_code(body), re.MULTILINE):
        return body
    lines, fenced = [], False
    for line in body.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        lines.append(line if fenced else re.sub(r"^(#{1,5}) ", r"#\1 ", line))
    return "\n".join(lines)


def outside_code(markdown: str) -> str:
    return re.sub(r"^```.*?^```", "", markdown, flags=re.MULTILINE | re.DOTALL)


def drop_sections(markdown: str) -> str:
    """Remove each section whose heading names boilerplate (references, copyright, ...) up to the next
    heading of the same or a higher level; headings inside code blocks don't count."""
    kept: list[str] = []
    dropping = 0
    fenced = False
    for line in markdown.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        heading = None if fenced else re.match(r"(#{1,6}) (.*)", line)
        if heading:
            level = len(heading.group(1))
            if dropping and level <= dropping:
                dropping = 0
            if not dropping and DROP_SECTIONS.fullmatch(heading.group(2)):
                dropping = level
        if not dropping:
            kept.append(line)
    return "\n".join(kept)
