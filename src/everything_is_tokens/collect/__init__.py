"""Gathering a month's documents.

- Each module in sources/ finds one kind of document. Its find(month, limit) yields the URLs of up to
  limit documents per domain first published in the month, each one its fetch() and check() accept;
  its fetch(url) returns the document at a URL as an Item, or why it can't be one.
- find() below lists each source's documents in inputs/documents.csv (domain, source, URL, file), and
  fetch() below writes each listed document to inputs/documents/. Adding a row adds a document.
- The rest is shared by the sources: fetching through a cache (outputs/cache/), turning HTML into
  Markdown (pandoc), and check(), which every document passes."""

import csv
import hashlib
import importlib
import pkgutil
import re
import time
import unicodedata
import urllib.error
import urllib.request
from collections.abc import Iterable
from dataclasses import astuple, dataclass, fields, replace
from datetime import UTC, datetime, timedelta
from http import HTTPStatus
from pathlib import Path
from types import ModuleType

import click
import lxml.etree
import lxml.html
import pypandoc
from tenacity import RetryCallState, retry, retry_if_exception, stop_after_attempt, wait_exponential

from everything_is_tokens.collect import sources
from everything_is_tokens.inputs import DOCUMENTS

USER_AGENT = "everything-is-tokens/0.1 (research benchmark; fetches each page once)"
MIN_BYTES = 4_000  # shorter documents are noisy; whole documents only, never truncated
MAX_BYTES = 256_000
MAX_REPEATED = 0.25  # the share of a document's bytes that may repeat an earlier paragraph verbatim
CACHE = Path("outputs/cache")  # raw downloads, one folder per source; not in git


@dataclass(frozen=True)
class Item:
    domain: str
    source: str  # the module name in everything_is_tokens.collect.sources
    url: str  # canonical, tracking stripped
    published: datetime  # first publication, timezone-aware
    license: str  # the address of the page with its author's terms
    title: str
    body: str  # Markdown, without the title line
    authors: tuple[str, ...]  # whom the terms ask us to name


SOURCES = tuple(module.name for module in pkgutil.iter_modules(sources.__path__))
MANIFEST = Path("inputs/documents.csv")  # the month's documents, one row each


@dataclass(frozen=True)
class Listing:
    """A row of inputs/documents.csv: the document at url, fetched by source, is file in domain."""

    domain: str
    source: str  # the module in everything_is_tokens.collect.sources that fetches it
    url: str
    file: str  # its name in inputs/documents/


def month_bounds(month: str) -> tuple[datetime, datetime]:
    """[start, end) of a "YYYY-MM" month in UTC."""
    start = datetime.strptime(month, "%Y-%m").replace(tzinfo=UTC)
    end = start.replace(year=start.year + start.month // 12, month=start.month % 12 + 1)
    return start, end


def in_month(published: datetime, month: str) -> bool:
    start, end = month_bounds(month)
    return start <= published < end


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


def retry_after(error: BaseException | None) -> float:
    """The seconds a rate-limited server asks to wait (its Retry-After header), or 0."""
    if isinstance(error, urllib.error.HTTPError) and error.headers is not None:
        after = error.headers.get("Retry-After", "")
        return float(after) if after.isdigit() else 0.0
    return 0.0


def backoff(state: RetryCallState) -> float:
    """Exponential, from 2 s to 2 minutes, or longer if the server asks for longer."""
    error = state.outcome.exception() if state.outcome else None
    return max(wait_exponential(min=2, max=120)(state), retry_after(error))


@retry(retry=retry_if_exception(transient), stop=stop_after_attempt(8), wait=backoff, reraise=True)
def http_get(url: str) -> bytes:
    if not url.startswith("https://"):
        msg = f"https only: {url}"
        raise ValueError(msg)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310 -- https checked above
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 -- https checked above
        return response.read()


_last_request: dict[str, float] = {}


def pace(name: str, seconds: float) -> None:
    """Wait until `seconds` have passed since the last request paced under name."""
    time.sleep(max(0.0, _last_request.get(name, 0.0) + seconds - time.monotonic()))
    _last_request[name] = time.monotonic()


def cached_get(url: str, folder: str, *, spacing: float = 0.0, missing_ok: bool = False) -> bytes:
    """http_get, kept in outputs/cache/<folder>/ (published pages don't change), `spacing` seconds after the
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
        partial = path.with_name(f"{path.name}.partial")  # written whole or not at all
        partial.write_bytes(data)
        partial.replace(path)
    return path.read_bytes()


# Plain CommonMark plus pipe tables and math: -smart keeps “typographic” punctuation as written; the
# rest stop pandoc's own markup ([x]{.class}, ::: divs, m^2^, ~~x~~) in favor of plain text (m², x).
MARKDOWN = (
    "commonmark_x-smart-raw_html-attributes-bracketed_spans-fenced_divs-superscript-subscript-strikeout"
)
NO_LANGUAGE = "nolanguage"  # the class fence_code gives a <pre> with no language, dropped after


def html_to_markdown(html: str) -> str:
    """CommonMark with $TeX$ math, unwrapped, its prose read as written (unescape). A link to a web address
    keeps it ([text](https://...)), and any other only its text; images, scripts, styles and navigation go.
    Remove a source's own boilerplate before calling this."""
    tree = lxml.html.fromstring(html)
    lxml.etree.strip_elements(tree, "img", "script", "style", "nav", "svg", "noscript", with_tail=False)
    for anchor in tree.iter("a"):
        if not web_link(anchor):
            anchor.tag = "unlinked"
    lxml.etree.strip_tags(tree, "unlinked")
    for pre in tree.iter("pre"):
        fence_code(pre)
    markdown = pypandoc.convert_text(
        lxml.html.tostring(tree, encoding="unicode"),
        MARKDOWN,
        format="html+tex_math_dollars-native_divs-native_spans",
        extra_args=["--wrap=none", "--quiet"],
        sandbox=True,  # pandoc reads no file the page names, only what it's given
    )
    markdown = re.sub(r"^&nbsp;$", "", markdown, flags=re.MULTILINE)  # pandoc's spacer between two lists
    return re.sub(rf"^([ \t]*```+) ?{NO_LANGUAGE}$", r"\1", unescape(markdown), flags=re.MULTILINE)


def web_link(anchor: lxml.etree._Element) -> bool:
    """Whether a link has text and leads to a web address, not to a place in its own page."""
    address = anchor.get("href") or ""
    return address.startswith(("https://", "http://")) and bool(text_of(anchor))


def fence_code(pre: lxml.html.HtmlElement) -> None:
    """Make a <pre> one <code> with a class, which pandoc writes as a fenced block: a bare <pre>
    becomes a paragraph, and a classless <code> an indented block."""
    code = pre.find("code")
    names = (code.get("class") or "").split() if code is not None else []
    language = next((name for name in names if name.startswith("language-")), f"language-{NO_LANGUAGE}")
    text = pre.text_content()
    for child in list(pre):
        pre.remove(child)
    pre.text = None
    lxml.etree.SubElement(pre, "code", {"class": language}).text = text


# Spans pandoc writes literally: fenced code, inline code, display and inline math. In pandoc's
# output an unescaped $ always delimits math, since it escapes literal dollars; inside inline math a
# backslash escapes the next character, so $\$14$ and $10\%$ are one span each.
LITERAL = re.compile(
    r"^(`{3,}).*?^\1(?!`)|`[^`\n]+`|\$\$.*?\$\$|(?<!\\)\$(?:[^$\\\n]|\\[^\n])*\$", re.MULTILINE | re.DOTALL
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


def text_of(element: lxml.etree._Element) -> str:
    """The element's text, without its tail, whitespace collapsed."""
    return " ".join("".join(map(str, element.itertext())).split())


def normalize(text: str) -> str:
    """NFC, Unix newlines, no trailing spaces, at most one blank line in a row."""
    text = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    return re.sub(r"\n{3,}", "\n\n", text).strip("\n")


def doc_id(item: Item) -> str:
    return f"{item.domain}_{item.source}_{url_hash(item.url)[:12]}"


def render(item: Item) -> str:
    """The document file: front matter (not scored), then "# Title" and the body."""
    published = item.published.astimezone(UTC).isoformat()
    front = (
        f"---\nurl: {item.url}\npublished: {published}\nsource: {item.source}\ndomain: {item.domain}\n"
        f"license: {item.license}\nauthors: {'; '.join(item.authors)}\n---\n\n"
    )
    title = normalize(item.title).replace("\n", " ")
    return front + f"# {title}\n\n{normalize(item.body)}\n"


def check(item: Item, month: str) -> str | None:
    """Why the item can't be a document, or None."""
    if item.published.tzinfo is None:
        return "published has no timezone"
    if not in_month(item.published, month):
        return f"published {item.published.isoformat()}, outside {month}"
    size = len(normalize(item.body).encode("utf-8"))
    if not MIN_BYTES <= size <= MAX_BYTES:
        return f"{size} bytes, outside [{MIN_BYTES}, {MAX_BYTES}]"
    if repeated_share(item.body) > MAX_REPEATED:
        return f"over {MAX_REPEATED:.0%} of its text repeats an earlier paragraph verbatim"
    prose = LITERAL.sub("", item.body)
    if re.search(r"!\[|\]\(#|data:image|</?(?:div|span|img|a|table|p|br)\b", prose):
        return "an image, an internal link, a data URI or HTML left outside code and math"
    return None


def repeated_share(text: str) -> float:
    """The share of the text's bytes in paragraphs of 200 or more characters that repeat an earlier one:
    a model can copy those from its context."""
    seen: set[str] = set()
    repeated = 0
    for paragraph in (part.strip() for part in text.split("\n\n")):
        if len(paragraph) >= 200 and paragraph in seen:  # noqa: PLR2004 -- long enough not to repeat by chance
            repeated += len(paragraph.encode("utf-8"))
        seen.add(paragraph)
    return repeated / len(text.encode("utf-8"))


def read_manifest() -> list[Listing]:
    with MANIFEST.open(encoding="utf-8", newline="") as file:
        return [Listing(**row) for row in csv.DictReader(file)]


def write_manifest(listings: list[Listing]) -> None:
    """inputs/documents.csv, sorted by domain, then file."""
    with MANIFEST.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow([field.name for field in fields(Listing)])
        writer.writerows(astuple(row) for row in sorted(listings, key=lambda row: (row.domain, row.file)))


def find(month: str, names: Iterable[str], limit: int) -> None:
    """List each named source's documents in inputs/documents.csv, in place of its earlier rows. A URL
    goes in only if fetch() alone makes it a document, as `et collect` will."""
    for name in names:
        module, found = source(name), []
        for url in module.find(month, limit):
            item = module.fetch(url)  # find() has just fetched it, so mostly from the cache
            if isinstance(item, str):
                skip(url, item)
                continue
            found.append(Listing(item.domain, name, url, f"{doc_id(item)}.md"))
        kept = [row for row in read_manifest() if row.source != name] if MANIFEST.exists() else []
        write_manifest(kept + found)
        click.echo(f"{name}: {len(found)} documents listed in {MANIFEST}")


def fetch(month: str, names: Iterable[str]) -> None:
    """Write each document inputs/documents.csv lists for the named sources to inputs/documents/, under
    its listed file name and domain, skipping (and saying why) any that can't be one. A document already
    there stays as it is, so a rerun adds only new rows; trash a document to fetch it again."""
    DOCUMENTS.mkdir(parents=True, exist_ok=True)
    listings = read_manifest()
    for name in names:
        module, written = source(name), 0
        for listing in (row for row in listings if row.source == name):
            if (DOCUMENTS / listing.file).exists():
                continue
            item = module.fetch(listing.url)
            if isinstance(item, str):
                skip(listing.url, item)
                continue
            item = replace(item, domain=listing.domain)  # the list decides the domain
            if (reason := check(item, month)) is not None:
                skip(listing.url, reason)
                continue
            (DOCUMENTS / listing.file).write_text(render(item), encoding="utf-8", newline="\n")
            written += 1
        click.echo(f"{name}: {written} new documents")


def source(name: str) -> ModuleType:
    """The module in sources/ named name."""
    return importlib.import_module(f"everything_is_tokens.collect.sources.{name}")
