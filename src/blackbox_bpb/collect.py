"""Shared pieces of the monthly collectors in blackbox_bpb.sources. Each source module has DOMAINS,
the domains it serves, and collect(month, limit) -> Iterator[Item]; bpb collect checks the items and
writes up to limit per domain to documents/."""

import hashlib
import re
import unicodedata
import urllib.request
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import lxml.etree
import lxml.html
import pypandoc
from tenacity import retry, stop_after_attempt, wait_exponential

USER_AGENT = "blackbox-bpb/0.1 (research benchmark; fetches each page once)"
MIN_BYTES = 4_000  # shorter documents are noisy; whole documents only, never truncated
MAX_BYTES = 256_000
CACHE = Path(".cache")  # raw downloads, one folder per source; gitignored


@dataclass(frozen=True)
class Item:
    domain: str  # one of DOMAINS
    source: str  # the module name in blackbox_bpb.sources
    url: str  # canonical, tracking stripped
    published: datetime  # first publication, timezone-aware
    license: str  # SPDX id (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0), "public-domain", or the license URL
    title: str
    body: str  # Markdown, without the title line


DOMAINS = {
    "code": "Source code from mature open-source repositories",
    "math": "Mathematics and statistics papers",
    "science": "Physical sciences, engineering and computer science papers",
    "biomed": "Biomedical research and clinical case reports",
    "social": "Humanities and social science scholarship",
    "law": "Court opinions and regulations",
    "finance": "Economics, central banking and financial reporting",
    "reference": "New encyclopedia articles",
    "news": "Original news reporting",
    "dialogue": "Transcribed spoken debate and questioning",
    "fiction": "Original fiction",
    "specs": "Technical standards drafts and patents",
    "multilingual": "Original non-English text",
}


def month_bounds(month: str) -> tuple[datetime, datetime]:
    """[start, end) of a "YYYY-MM" month in UTC."""
    start = datetime.strptime(month, "%Y-%m").replace(tzinfo=UTC)
    end = start.replace(year=start.year + start.month // 12, month=start.month % 12 + 1)
    return start, end


def in_month(published: datetime, month: str) -> bool:
    start, end = month_bounds(month)
    return start <= published < end


@retry(stop=stop_after_attempt(5), wait=wait_exponential(min=2, max=60), reraise=True)
def http_get(url: str, headers: dict[str, str] | None = None) -> bytes:
    if not url.startswith("https://"):
        msg = f"https only: {url}"
        raise ValueError(msg)
    headers = {"User-Agent": USER_AGENT, **(headers or {})}
    request = urllib.request.Request(url, headers=headers)  # noqa: S310 -- https checked above
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 -- https checked above
        return response.read()


# Plain CommonMark plus pipe tables and math: -smart keeps “typographic” punctuation as written; the
# rest stop pandoc's own markup ([x]{.class}, ::: divs, m^2^, ~~x~~) in favor of plain text (m², x).
MARKDOWN = (
    "commonmark_x-smart-raw_html-attributes-bracketed_spans-fenced_divs-superscript-subscript-strikeout"
)
PANDOC_ARGS = ["--wrap=none", "--quiet", f"--lua-filter={Path(__file__).with_name('flat_tables.lua')}"]


def html_to_markdown(html: str) -> str:
    """CommonMark with pipe tables and $TeX$ math, unwrapped. Links keep only their text; images,
    scripts, styles and navigation go. Remove a source's own boilerplate before calling this."""
    tree = lxml.html.fromstring(html)
    lxml.etree.strip_elements(tree, "img", "script", "style", "nav", "svg", "noscript", with_tail=False)
    lxml.etree.strip_tags(tree, "a")
    for pre in tree.iter("pre"):
        fence_code(pre)
    markdown = pypandoc.convert_text(
        lxml.html.tostring(tree, encoding="unicode"),
        MARKDOWN,
        format="html+tex_math_dollars-native_divs-native_spans",
        extra_args=PANDOC_ARGS,
    )
    return unescape(re.sub(rf"^(```+) ?{NO_LANGUAGE}$", r"\1", markdown, flags=re.MULTILINE))


NO_LANGUAGE = "nolanguage"


def fence_code(pre: lxml.html.HtmlElement) -> None:
    """Make a <pre> one <code> with a class, which pandoc writes as a fenced block: a bare <pre>
    becomes a paragraph, and a classless <code> an indented block."""
    code = pre.find("code")
    language = next(
        (
            name
            for name in (code.get("class", "") if code is not None else "").split()
            if name.startswith("language-")
        ),
        f"language-{NO_LANGUAGE}",
    )
    text = pre.text_content()
    for child in list(pre):
        pre.remove(child)
    pre.text = None
    lxml.etree.SubElement(pre, "code", {"class": language}).text = text


# Spans pandoc writes literally: fenced code, inline code, display and inline math. In pandoc's
# output an unescaped $ always delimits math, since it escapes literal dollars.
LITERAL = re.compile(
    r"^(`{3,}).*?^\1(?!`)|`[^`\n]+`|\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.MULTILINE | re.DOTALL
)


def unescape(markdown: str) -> str:
    """Drop the backslashes pandoc puts in prose before ASCII punctuation (\\$5, a\\*b, \\[1\\]) and
    at hard line breaks: the text should read as written, and these characters rarely make Markdown
    ambiguous in practice."""
    pieces, position = [], 0
    for match in LITERAL.finditer(markdown):
        pieces += [unescape_prose(markdown[position : match.start()]), match.group()]
        position = match.end()
    return "".join([*pieces, unescape_prose(markdown[position:])])


def unescape_prose(text: str) -> str:
    return re.sub(r"\\([!-/:-@\[-`{-~\n])", r"\1", text)


def normalize(text: str) -> str:
    """NFC, Unix newlines, no trailing spaces, at most one blank line in a row."""
    text = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    return re.sub(r"\n{3,}", "\n\n", text).strip("\n")


def doc_id(item: Item) -> str:
    return f"{item.domain}_{item.source}_{hashlib.sha1(item.url.encode()).hexdigest()[:12]}"  # noqa: S324 -- an id, not security


def render(item: Item) -> str:
    """The document file: front matter (not scored), then "# Title" and the body."""
    front = (
        f"---\nurl: {item.url}\npublished: {item.published.isoformat()}\nsource: {item.source}\n"
        f"domain: {item.domain}\nlicense: {item.license}\n---\n\n"
    )
    title = normalize(item.title).replace("\n", " ")
    return front + f"# {title}\n\n{normalize(item.body)}\n"


def check(item: Item, month: str) -> str | None:
    """Why the item can't be a document, or None."""
    if item.domain not in DOMAINS:
        return f"unknown domain {item.domain!r}"
    if item.published.tzinfo is None:
        return "published has no timezone"
    if not in_month(item.published, month):
        return f"published {item.published.isoformat()}, outside {month}"
    size = len(normalize(item.body).encode("utf-8"))
    if not MIN_BYTES <= size <= MAX_BYTES:
        return f"{size} bytes, outside [{MIN_BYTES}, {MAX_BYTES}]"
    prose = LITERAL.sub("", item.body)
    if re.search(r"!\[|\]\(#|data:image|</?(?:div|span|img|a|table|p|br)\b", prose):
        return "an image, an internal link, a data URI or HTML left outside code and math"
    return None


def write(item: Item, directory: Path) -> Path:
    path = directory / f"{doc_id(item)}.md"
    path.write_text(render(item))
    return path
