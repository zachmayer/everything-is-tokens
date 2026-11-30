"""specs: technical standards drafts and design proposals first posted in the month.

- IETF Internet-Drafts: individual -00 drafts first posted in the month whose name targets an active
  working or research group (draft-<author>-<group>-...), converted from their xml2rfc v3 source.
  Skipped, as older text: working-group -00 drafts (draft-ietf-, draft-irtf-: nearly always adopted
  individual drafts), drafts that replace another, drafts sharing an older draft's title (renames).
  Skipped, as likely machine-written: drafts about AI agents or LLMs, and drafts from a submitter who
  posted MILL_DRAFTS or more first drafts that month.
- Design proposals: a pull request opened in the month that adds a new proposal file to one of
  PROJECTS (PEPs, Rust RFCs, KEPs, Swift Evolution, EIPs, ...); the text is the file at the PR head.
  Skipped: PRs closed without merging, and bots'.

Proposals come first, up to PROPOSAL_SHARE of the limit; drafts fill the rest. At most PER_KEY
documents share a project, a draft's first author (the name's second word) or its target group.
"""

import base64
import hashlib
import json
import re
import subprocess
import textwrap
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime, timedelta

import click
import lxml.etree
import lxml.html
import pypandoc

from blackbox_bpb.collect import Item, check, html_to_markdown, http_get, month_bounds, normalize

DOMAINS = ("specs",)

DOMAIN = "specs"
SOURCE = "specs"
PROPOSAL_SHARE = 0.4
PER_KEY = 2
MILL_DRAFTS = 5
DATATRACKER = "https://datatracker.ietf.org"
ARCHIVE = "https://www.ietf.org/archive/id"
IETF_LICENSE = "IETF-Trust-unmodified"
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
AI_TOPIC = re.compile(
    r"\b(?:AI|LLMs?|agents?|agentic|agentproto|MCP|A2A|GenAI|generative|machine learning|inference|"
    r"kvcache)\b",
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
    path: re.Pattern[str]  # the proposal file a pull request adds
    license: str  # empty: read from the file's own "License:" header


PROJECTS = [
    # Languages
    # 81xx PEPs are the steering council elections, copied from a template each year.
    Project("peps", "repo:python/peps", re.compile(r"peps/pep-(?!81\d\d)\d+\.rst"), "CC0-1.0"),
    Project("rust-rfcs", "repo:rust-lang/rfcs", re.compile(r"text/\d+-[^/]+\.md"), "MIT OR Apache-2.0"),
    Project(
        "swift", "repo:swiftlang/swift-evolution", re.compile(r"proposals/(?:[^/]+/)?[^/]+\.md"), "Apache-2.0"
    ),
    Project("dart", "repo:dart-lang/language", re.compile(r"(?:working|accepted)/.+\.md"), "BSD-3-Clause"),
    # Infrastructure
    Project(
        "keps", "repo:kubernetes/enhancements", re.compile(r"keps/[^/]+/\d+-[^/]+/README\.md"), "Apache-2.0"
    ),
    Project(
        "gateway-api", "repo:kubernetes-sigs/gateway-api", re.compile(r"geps/gep-\d+/index\.md"), "Apache-2.0"
    ),
    Project("prometheus", "repo:prometheus/proposals", re.compile(r"proposals/\d+-[^/]+\.md"), "Apache-2.0"),
    Project(
        "otel", "repo:open-telemetry/opentelemetry-specification", re.compile(r"oteps/.+\.md"), "Apache-2.0"
    ),
    Project("tekton", "repo:tektoncd/community", re.compile(r"teps/\d+-[^/]+\.md"), "Apache-2.0"),
    Project("cilium", "repo:cilium/design-cfps", re.compile(r"[^/]+/CFP-[^/]+\.md"), "Apache-2.0"),
    # Applications and the web
    Project(
        "matrix",
        "repo:matrix-org/matrix-spec-proposals",
        re.compile(r"proposals/\d+-[^/]+\.md"),
        "Apache-2.0",
    ),
    Project("jupyter", "repo:jupyter/enhancement-proposals", re.compile(r"[^/]+/[^/]+\.md"), "BSD-3-Clause"),
    Project(
        "w3c",
        "org:WICG org:w3c explainer",
        re.compile(r"(?:.*/)?[^/]*explainer[^/]*\.md", re.IGNORECASE),
        W3C_LICENSE,
    ),
    Project(
        "edge-explainers",
        "repo:MicrosoftEdge/MSEdgeExplainers",
        re.compile(r"(?:.*/)?explainer\.md", re.IGNORECASE),
        "CC-BY-4.0",
    ),
    # Ledgers
    Project("eips", "repo:ethereum/EIPs", re.compile(r"EIPS/eip-[^/]+\.md"), "CC0-1.0"),
    Project("bips", "repo:bitcoin/bips", re.compile(r"bip-[^/]+\.md"), ""),
]


def collect(month: str, limit: int) -> Iterator[Item]:
    used: Counter[str] = Counter()
    proposals = 0
    for item in proposal_items(month, used):
        if proposals >= limit * PROPOSAL_SHARE:
            break
        if check(item, month) is None:
            proposals += 1
        yield item
    yield from draft_items(month, used)


def skip(url: str, reason: str) -> None:
    click.echo(f"skip {url}: {reason}", err=True)


def url_order(url: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()  # noqa: S324 -- an ordering, not security


def text_problem(body: str) -> str | None:
    """Why a converted text can't be a document, or None: an AI disclosure, or a stub whose sections
    are mostly placeholders."""
    if AI_DISCLOSURE.search(body):
        return "discloses AI authorship"
    if (placeholders := len(PLACEHOLDER.findall(outside_code(body)))) >= STUB_PLACEHOLDERS:
        return f"a stub with {placeholders} TODO or TBD placeholders"
    return None


# IETF Internet-Drafts


def datatracker(path: str, **params: str) -> dict:
    query = urllib.parse.urlencode({**params, "format": "json"})
    return json.loads(http_get(f"{DATATRACKER}{path}?{query}"))


def first_drafts(month: str) -> dict[str, tuple[datetime, str]]:
    """Each draft whose -00 was posted in the month: name -> (posting time, submitter)."""
    start, end = month_bounds(month)
    found: dict[str, tuple[datetime, str]] = {}
    offset = 0
    while True:
        page = datatracker(
            "/api/v1/doc/newrevisiondocevent/",
            rev="00",
            doc__type="draft",
            time__gte=start.strftime("%Y-%m-%dT%H:%M:%SZ"),
            time__lt=end.strftime("%Y-%m-%dT%H:%M:%SZ"),
            limit="1000",
            offset=str(offset),
        )
        for event in page["objects"]:
            name = event["doc"].rstrip("/").rsplit("/", 1)[-1]
            posted = (datetime.fromisoformat(event["time"]), event["by"])
            found[name] = min(posted, found.get(name, posted))
        if page["meta"]["next"] is None:
            return found
        offset += len(page["objects"])


def active_groups() -> set[str]:
    page = datatracker("/api/v1/group/group/", type__in="wg,rg", state="active", limit="1000")
    return {group["acronym"] for group in page["objects"]}


def draft_screen(name: str, groups: set[str], drafts_by_submitter: int) -> str | None:
    """Why a draft's name or submitter rules it out before anything is fetched, or None."""
    words = name.split("-")
    if words[1] in {"ietf", "irtf"}:
        return "a working-group -00, usually an adopted older draft"
    if len(words) < 4 or words[2] not in groups:  # noqa: PLR2004 -- draft-<author>-<group>-<topic>
        return "names no active working group"
    if AI_TOPIC.search(name.replace("-", " ")):
        return "about AI agents or LLMs"
    if drafts_by_submitter >= MILL_DRAFTS:
        return f"its submitter posted {drafts_by_submitter} first drafts this month"
    return None


def draft_problem(name: str, document: dict, submission: dict) -> str | None:
    """Why a draft's records rule it out, or None."""
    if AI_TOPIC.search(document["title"]):
        return "about AI agents or LLMs"
    if (
        submission["replaces"]
        or datatracker("/api/v1/doc/relateddocument/", source__name=name, relationship="replaces")["objects"]
    ):
        return "replaces an older draft"
    namesakes = datatracker("/api/v1/doc/document/", title=document["title"], type="draft")["objects"]
    if others := [doc["name"] for doc in namesakes if doc["name"] != name]:
        return f"same title as {others[0]}"
    if submission["xml_version"] != "3":
        return "no xml2rfc v3 source"
    return None


def draft_items(month: str, used: Counter[str]) -> Iterator[Item]:
    drafts = first_drafts(month)
    by_submitter = Counter(submitter for _, submitter in drafts.values())
    groups = active_groups()
    for name in sorted(drafts, key=lambda name: url_order(draft_url(name))):
        posted, submitter = drafts[name]
        url = draft_url(name)
        if (problem := draft_screen(name, groups, by_submitter[submitter])) is not None:
            skip(url, problem)
            continue
        words = name.split("-")
        keys = [f"author:{words[1]}", f"group:{words[2]}"]
        if any(used[key] >= PER_KEY for key in keys):
            skip(url, f"already {PER_KEY} documents from {' or '.join(keys)}")
            continue
        document = datatracker(f"/api/v1/doc/document/{name}/")
        submission = json.loads(http_get(f"{DATATRACKER}{document['submissions'][0]}?format=json"))
        if (problem := draft_problem(name, document, submission)) is not None:
            skip(url, problem)
            continue
        title, body = draft_markdown(http_get(f"{ARCHIVE}/{name}-00.xml"))
        if (problem := text_problem(body)) is not None:
            skip(url, problem)
            continue
        item = Item(DOMAIN, SOURCE, url, posted, IETF_LICENSE, title, body)
        if check(item, month) is None:
            used.update(keys)
        yield item


def draft_url(name: str) -> str:
    return f"{DATATRACKER}/doc/{name}/00/"


def draft_markdown(xml: bytes) -> tuple[str, str]:
    """Title and Markdown body of an xml2rfc v3 draft: the abstract, then the numbered sections and
    appendices. Front-matter notes, references and contact details go. Only internal entities are
    resolved (lxml's default), so the file can't pull in other files."""
    root = lxml.etree.fromstring(
        xml, lxml.etree.XMLParser(no_network=True, remove_comments=True, remove_pis=True)
    )
    title = " ".join(root.findtext("front/title", "").split())
    for junk in nodes(
        root,
        "//references | //front/note | //iref | //cref | //section[contact]"
        " | //artwork[@type='svg' or @src or *]",
    ):
        drop(junk)
    labels = number(root)
    for ref in nodes(root, "//xref | //relref"):
        replace_with_text(ref, xref_text(ref, labels))
    for ref in nodes(root, "//eref"):
        replace_with_text(ref, words(ref) or ref.get("target", ""))
    for section in nodes(root, "//section"):
        depth = len(nodes(section, "ancestor::section")) + 2
        heading = section.find("name")
        label = labels.get(section.get("anchor", ""), "")
        name = words(heading) if heading is not None else ""
        new = lxml.etree.Element(f"h{min(depth, 6)}")
        new.text = f"{label.removeprefix('Section ').removeprefix('Appendix ')}. {name}" if label else name
        section.insert(0, new)
        if heading is not None:
            drop(heading)
    caption_floats(root, labels)
    to_html_tags(root)
    parts = [
        "<h2>Abstract</h2>",
        *map(html_of, nodes(root, "front/abstract/*")),
        *map(html_of, nodes(root, "middle/* | back/*")),
    ]
    return title, normalize(drop_contacts(drop_sections(to_markdown("".join(parts)))))


def to_markdown(html: str) -> str:
    """html_to_markdown with every <pre> a fenced code block: pandoc indents one without a language,
    and reads a <pre> without <code> as a paragraph."""
    tree = lxml.html.fromstring(f"<html><body>{html}</body></html>")
    for pre in tree.iter("pre"):
        inner = pre.find("code")
        classes = f"{pre.get('class', '')} {inner.get('class', '') if inner is not None else ''}".split()
        language = next((name.removeprefix("language-") for name in classes if name != "sourceCode"), "text")
        text = lxml.etree.tostring(pre, method="text", encoding="unicode", with_tail=False)
        pre.clear()
        code = lxml.html.Element("code", {"class": f"language-{language}"})
        code.text = text
        pre.append(code)
    return html_to_markdown(lxml.html.tostring(tree, encoding="unicode"))


def nodes(root: lxml.etree._Element, path: str) -> list[lxml.etree._Element]:
    found = root.xpath(path)
    if not isinstance(found, list):
        msg = f"{path} selects a value, not elements"
        raise TypeError(msg)
    return [node for node in found if isinstance(node, lxml.etree._Element)]


def words(element: lxml.etree._Element) -> str:
    return " ".join(lxml.etree.tostring(element, method="text", encoding="unicode", with_tail=False).split())


def html_of(element: lxml.etree._Element) -> str:
    return lxml.etree.tostring(element, encoding="unicode")


def drop(element: lxml.etree._Element) -> None:
    """Remove an element, keeping its tail text."""
    replace_with_text(element, "")


def replace_with_text(element: lxml.etree._Element, text: str) -> None:
    parent = element.getparent()
    if parent is None:
        msg = "the root element can't become text"
        raise ValueError(msg)
    joined = text + (element.tail or "")
    previous = element.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + joined
    else:
        parent.text = (parent.text or "") + joined
    parent.remove(element)


def number(root: lxml.etree._Element) -> dict[str, str]:
    """Anchor -> label as xml2rfc renders it: "Section 3.1", "Appendix A.2", "Figure 4", "Table 1",
    "[RFC8446]" for references."""
    labels = {
        anchor: f"[{anchor}]" for ref in nodes(root, "//reference[@anchor]") if (anchor := ref.get("anchor"))
    }

    def walk(parent: lxml.etree._Element, prefix: str, kind: str, *, letters: bool) -> None:
        count = 0
        for section in parent.findall("section"):
            if section.get("numbered") == "false":
                continue
            count += 1
            label = prefix + (chr(ord("A") + count - 1) if letters else str(count))
            if anchor := section.get("anchor"):
                labels[anchor] = f"{kind} {label}"
            walk(section, f"{label}.", kind, letters=False)

    for middle in root.findall("middle"):
        walk(middle, "", "Section", letters=False)
    for back in root.findall("back"):
        walk(back, "", "Appendix", letters=True)
    for kind in ("figure", "table"):
        for index, element in enumerate(nodes(root, f"//{kind}"), start=1):
            if anchor := element.get("anchor"):
                labels[anchor] = f"{kind.title()} {index}"
    return labels


def xref_text(ref: lxml.etree._Element, labels: dict[str, str]) -> str:
    target = ref.get("target", "")
    label = labels.get(target, f"[{target}]")
    section = ref.get("section")
    if section is None:
        return words(ref) or label
    where = f"Section {section}" if section[0].isdigit() else f"Appendix {section}"
    return {
        "comma": f"{label}, {where}",
        "parens": f"{label} ({where})",
        "bare": section,
    }.get(ref.get("sectionFormat", "of"), f"{where} of {label}")


def caption_floats(root: lxml.etree._Element, labels: dict[str, str]) -> None:
    """A figure's or table's name becomes a "Figure N: name" paragraph after it."""
    for kind in ("figure", "table"):
        for index, element in enumerate(nodes(root, f"//{kind}"), start=1):
            name = element.find("name")
            if name is None:
                continue
            caption = lxml.etree.Element("p")
            caption.text = (
                f"{labels.get(element.get('anchor', ''), f'{kind.title()} {index}')}: {words(name)}"
            )
            drop(name)
            element.addnext(caption)


def to_html_tags(root: lxml.etree._Element) -> None:
    for code in nodes(root, "//artwork | //sourcecode"):
        text = textwrap.dedent(code.text or "").strip("\n")
        for child in code:
            code.remove(child)
        language = code.get("type")
        code.attrib.clear()
        if language:
            code.set("class", language)
        code.text = text
        code.tag = "pre"
    for artset in nodes(root, "//artset"):
        for extra in artset.findall("pre")[1:]:
            artset.remove(extra)
    for cell in nodes(root, "//td | //th"):
        for paragraph in cell.findall("t"):
            paragraph.tag = "span"
            paragraph.tail = " " + (paragraph.tail or "")
    renames = {"t": "p", "tt": "code", "aside": "blockquote"}
    for element in root.iter():
        if isinstance(element.tag, str):
            element.tag = renames.get(element.tag, element.tag)
    lxml.etree.strip_tags(root, "section", "figure", "artset", "bcp14", "u", "contact", "name", "span")


# Design proposals on GitHub


def gh(path: str, **params: str) -> dict | list:
    args = [arg for key, value in params.items() for arg in ("-f", f"{key}={value}")]
    result = subprocess.run(  # noqa: S603 -- fixed gh command; the arguments are API paths and fields
        ["gh", "api", "-X", "GET", path, *args],  # noqa: S607 -- gh from PATH, the user's logged-in CLI
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(result.stdout)


def pull_requests(query: str, month: str) -> list[dict]:
    start, end = month_bounds(month)
    created = f"{start:%Y-%m-%d}..{end - timedelta(days=1):%Y-%m-%d}"
    found: list[dict] = []
    page = 1
    while True:
        result = gh("search/issues", q=f"{query} is:pr created:{created}", per_page="100", page=str(page))
        if not isinstance(result, dict):
            msg = f"search/issues returned {type(result).__name__}"
            raise TypeError(msg)
        found += result["items"]
        if len(found) >= result["total_count"] or not result["items"]:
            return found
        page += 1


def proposal_candidates(month: str) -> list[tuple[str, Project, dict]]:
    candidates = [
        (pr["html_url"], project, pr) for project in PROJECTS for pr in pull_requests(project.query, month)
    ]
    return sorted(candidates, key=lambda candidate: url_order(candidate[0]))


def proposal_items(month: str, used: Counter[str]) -> Iterator[Item]:
    for url, project, pr in proposal_candidates(month):
        if used[project.key] >= PER_KEY or pr["user"]["type"] == "Bot":
            continue
        repo = pr["repository_url"].removeprefix("https://api.github.com/repos/")
        files = gh(f"repos/{repo}/pulls/{pr['number']}/files", per_page="100")
        added = [f for f in files if f["status"] == "added" and project.path.fullmatch(f["filename"])]
        if not added:
            continue
        if pr["state"] == "closed" and not pr["pull_request"].get("merged_at"):
            skip(url, "closed without merging")
            continue
        if (text := text_in_month(repo, pr["number"], added[0]["filename"], month)) is None:
            skip(url, "no commit of the file before the month ended")
            continue
        title, body, own_license = proposal_markdown(added[0]["filename"], text, pr["title"])
        if not project.license and own_license not in BIP_LICENSES:
            skip(url, f"license {own_license or 'missing'}")
            continue
        license_id = project.license or own_license
        if (problem := text_problem(body)) is not None:
            skip(url, problem)
            continue
        posted = datetime.fromisoformat(pr["created_at"])
        item = Item(DOMAIN, SOURCE, url, posted, license_id, title, body)
        if check(item, month) is None:
            used[project.key] += 1
        yield item


def text_in_month(repo: str, number: int, filename: str, month: str) -> str | None:
    """The file as of the pull request's last commit before the month ended, so recollecting a past
    month doesn't pick up later edits; None if the file isn't in that commit."""
    end = month_bounds(month)[1]
    commits = gh(f"repos/{repo}/pulls/{number}/commits", per_page="100")
    shas = [c["sha"] for c in commits if datetime.fromisoformat(c["commit"]["committer"]["date"]) < end]
    if not shas:
        return None
    try:
        content = gh(f"repos/{repo}/contents/{filename}", ref=shas[-1])
    except subprocess.CalledProcessError:  # a 404: the file was added after that commit
        return None
    if not isinstance(content, dict):  # a directory listing, not a file
        return None
    return base64.b64decode(content["content"]).decode()


def proposal_markdown(filename: str, text: str, pr_title: str) -> tuple[str, str, str]:
    """Title, Markdown body and the file's own License: header ("" if none) of a proposal file."""
    text = text.replace("\r\n", "\n")
    fields: dict[str, str] = {}
    if filename.endswith(".rst"):
        header, _, text = text.partition("\n\n")
        fields = header_fields(header)
        text = rst_roles(text)
        html = pypandoc.convert_text(text, "html", format="rst")
    else:
        if front := re.match(r"---\n(.*?)\n---\n", text, re.DOTALL):
            fields = header_fields(front.group(1))
            text = text[front.end() :]
        text = re.sub(r"<!--\s*toc\s*-->.*?<!--\s*/toc\s*-->", "", text, flags=re.DOTALL | re.IGNORECASE)
        if preamble := re.match(r"\s*(```|<pre>)\n(.*?)\n(```|</pre>)\n", text, re.DOTALL):
            fields = header_fields(preamble.group(2))
            text = text[preamble.end() :]
        html = pypandoc.convert_text(text, "html", format="gfm")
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
    """Body headings start at ##: if the body still has a level-1 heading, every heading goes down one."""
    if not re.search(r"^# ", outside_code(body), re.MULTILINE):
        return body
    return re.sub(r"^(#{1,5}) ", r"#\1 ", body, flags=re.MULTILINE)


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
