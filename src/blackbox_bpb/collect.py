"""Shared pieces of the monthly collectors in blackbox_bpb.sources. Each source module has DOMAINS,
the domains it serves, and collect(month, limit) -> Iterator[Item]; bpb collect checks the items and
writes up to limit per domain to inputs/documents/."""

import hashlib
import re
import time
import unicodedata
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from http import HTTPStatus
from pathlib import Path

import click
import lxml.etree
import lxml.html
import pypandoc
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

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
    "code", "math", "science", "biomed", "social", "law", "finance",
    "reference", "news", "dialogue", "fiction", "specs", "multilingual",
}  # fmt: skip


def month_bounds(month: str) -> tuple[datetime, datetime]:
    """[start, end) of a "YYYY-MM" month in UTC."""
    start = datetime.strptime(month, "%Y-%m").replace(tzinfo=UTC)
    end = start.replace(year=start.year + start.month // 12, month=start.month % 12 + 1)
    return start, end


def in_month(published: datetime, month: str) -> bool:
    start, end = month_bounds(month)
    return start <= published < end


def day(text: str) -> datetime:
    """Midnight UTC of a date written YYYY-MM-DD or YYYY/MM/DD."""
    return datetime.strptime(text.replace("/", "-"), "%Y-%m-%d").replace(tzinfo=UTC)


def month_days(month: str) -> tuple[str, str]:
    """The month's first and last day, as YYYY-MM-DD."""
    start, end = month_bounds(month)
    return f"{start:%Y-%m-%d}", f"{end - timedelta(days=1):%Y-%m-%d}"


def url_hash(url: str) -> str:
    """sha1 of the URL: the order candidates are taken in, and their cache file names."""
    return hashlib.sha1(url.encode()).hexdigest()  # noqa: S324 -- an order and a file name, not security


def skip(url: str, reason: str) -> None:
    click.echo(f"skip {url}: {reason}", err=True)


def transient(error: BaseException) -> bool:
    """Worth retrying: a timeout, a dropped connection, rate limiting or a server error, not a 404."""
    if isinstance(error, urllib.error.HTTPError):
        return error.code == 429 or error.code >= 500  # noqa: PLR2004 -- HTTP status codes
    return isinstance(error, urllib.error.URLError | TimeoutError | ConnectionError)


@retry(
    retry=retry_if_exception(transient),
    stop=stop_after_attempt(5),
    wait=wait_exponential(min=2, max=60),
    reraise=True,
)
def http_get(url: str, headers: dict[str, str] | None = None) -> bytes:
    if not url.startswith("https://"):
        msg = f"https only: {url}"
        raise ValueError(msg)
    headers = {"User-Agent": USER_AGENT, **(headers or {})}
    request = urllib.request.Request(url, headers=headers)  # noqa: S310 -- https checked above
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 -- https checked above
        return response.read()


_last_request: dict[str, float] = {}


def pace(name: str, seconds: float) -> None:
    """Wait until `seconds` have passed since the last request paced under name."""
    time.sleep(max(0.0, _last_request.get(name, 0.0) + seconds - time.monotonic()))
    _last_request[name] = time.monotonic()


def cached_get(url: str, folder: str, *, spacing: float = 0.0, missing_ok: bool = False) -> bytes:
    """http_get, kept in .cache/<folder>/ (published pages don't change), `spacing` seconds after the
    folder's last real request. With missing_ok a 404 gives, and keeps, an empty body."""
    path = CACHE / folder / url_hash(url)
    if not path.exists():
        pace(folder, spacing)
        try:
            data = http_get(url)
        except urllib.error.HTTPError as error:
            if not missing_ok or error.code != HTTPStatus.NOT_FOUND:
                raise
            data = b""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return path.read_bytes()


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


def classes(element: lxml.etree._Element) -> set[str]:
    return set((element.get("class") or "").split())


def text_of(element: lxml.etree._Element) -> str:
    """The element's text, without its tail, whitespace collapsed."""
    return " ".join("".join(map(str, element.itertext())).split())


def remove(element: lxml.etree._Element, text: str = "") -> None:
    """Take element out of its tree, leaving text and the element's tail in its place."""
    parent = element.getparent()
    if parent is None:
        return
    rest = text + (element.tail or "")
    previous = element.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + rest
    else:
        parent.text = (parent.text or "") + rest
    parent.remove(element)


def normalize(text: str) -> str:
    """NFC, Unix newlines, no trailing spaces, at most one blank line in a row."""
    text = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    return re.sub(r"\n{3,}", "\n\n", text).strip("\n")


def doc_id(item: Item) -> str:
    return f"{item.domain}_{item.source}_{url_hash(item.url)[:12]}"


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
