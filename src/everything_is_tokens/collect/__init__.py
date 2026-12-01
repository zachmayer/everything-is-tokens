"""Gathering a month's documents. Each module in sources/ finds one kind of document: find(month, limit)
lists the month's documents as URLs, and fetch(url) turns one URL into a document. find() below writes
each source's list to inputs/urls/, and fetch() below writes a document to inputs/documents/ for every
URL listed, so adding a URL to a list adds a document. The rest is shared by the sources: fetching with
a cache, and turning HTML (pandoc), JATS XML (jats.py) and arXiv's LaTeXML HTML (latexml.py) into
Markdown."""

import hashlib
import importlib
import pkgutil
import re
import time
import unicodedata
import urllib.error
import urllib.request
from collections.abc import Iterable
from dataclasses import dataclass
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
    domain: str  # one of DOMAINS
    source: str  # the module name in everything_is_tokens.collect.sources
    url: str  # canonical, tracking stripped
    published: datetime  # first publication, timezone-aware
    license: str  # SPDX id (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0), "public-domain", or the license URL
    title: str
    body: str  # Markdown, without the title line
    authors: tuple[str, ...] = ()  # names the license asks us to credit (CC BY 3.0 and BY-SA 3.0 do)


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
PANDOC_ARGS = ["--wrap=none", "--quiet", f"--lua-filter={Path(__file__).with_name('flat_tables.lua')}"]


def html_to_markdown(html: str) -> str:
    """CommonMark with pipe tables and $TeX$ math, unwrapped. Links keep only their text; images,
    scripts, styles and navigation go. Remove a source's own boilerplate before calling this."""
    tree = lxml.html.fromstring(html)
    lxml.etree.strip_elements(tree, "img", "script", "style", "nav", "svg", "noscript", with_tail=False)
    lxml.etree.strip_tags(tree, "a")
    for pre in tree.iter("pre"):
        fence_code(pre)
    html = lxml.html.tostring(tree, encoding="unicode")
    markdown = pandoc(html, "html+tex_math_dollars-native_divs-native_spans")
    return re.sub(rf"^(```+) ?{NO_LANGUAGE}$", r"\1", markdown, flags=re.MULTILINE)


def pandoc(text: str, source_format: str, *args: str) -> str:
    """text as MARKDOWN, prose read as written (unescape), without pandoc's spacers: the empty HTML
    comment it puts between math and a digit ($\\leq$`<!-- -->`{=html}50% reads $\\leq$50%), and the
    &nbsp; paragraph it puts between two lists."""
    # sandbox: pandoc reads no file a document names (an RST include, an HTML image), only what it's given
    markdown = pypandoc.convert_text(
        text, MARKDOWN, format=source_format, extra_args=[*PANDOC_ARGS, *args], sandbox=True
    )
    markdown = re.sub(r"^&nbsp;$", "", markdown, flags=re.MULTILINE)  # its spacer between two lists
    return unescape(markdown.replace("`<!-- -->`{=html}", ""))


def plain_label(label: str, *, ordered: bool) -> bool:
    """A list item's label Markdown writes itself: a bullet, with no letter or digit outside TeX
    commands (a dot, a dash, $\\circ$), or in an ordered list a plain number ("1." or "1")."""
    bullet = not re.search(r"[^\W_]", re.sub(r"\\[A-Za-z]+", "", label))
    return bullet or (ordered and bool(re.fullmatch(r"\d+\.?", label)))


def notes_html(notes: list[str]) -> str:
    """A closing "Notes" section of numbered notes, as HTML; nothing without notes."""
    return "<h2>Notes</h2><ol>" + "".join(f"<li>{note}</li>" for note in notes) + "</ol>" if notes else ""


def cc_license(url: str) -> str:
    """The SPDX id of a CC BY, CC BY-SA or CC0 license URL, or ""."""
    if match := re.search(r"creativecommons\.org/licenses/(by|by-sa)/(\d\.\d)", url):
        return f"CC-{match[1].upper()}-{match[2]}"
    if "creativecommons.org/publicdomain/zero/1.0" in url:
        return "CC0-1.0"
    return ""


NO_LANGUAGE = "nolanguage"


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


# Disclosed AI help with the writing. A sentence discloses it when it names an AI tool, says it was
# used, and doesn't negate either: "ChatGPT was used to edit the language" does; "Generative AI was not
# used" and "funded by an artificial intelligence institute" don't.
AI_USE = re.compile(
    r"\b(used|use|using|utili[sz]ed|employed|assist\w*|help\w*|generated|asked|fed|prompted)\b", re.IGNORECASE
)
AI_TOOL = re.compile(
    r"generative ai|artificial intelligence|\bAI\b|ChatGPT|GPT-?\d|large language model|\bLLMs?\b"
    r"|Claude|Gemini|Copilot|DeepSeek|Grammarly|Quillbot",
    re.IGNORECASE,
)
# Assistants an acknowledgement names without an AI heading. Narrow on purpose: an acknowledgement
# also thanks people named Claude and telescopes named Gemini.
NAMED_TOOL = re.compile(
    r"ChatGPT|GPT-?\d|OpenAI|Anthropic|Copilot|DeepSeek|Grammarly|Quill[Bb]ot"
    r"|\bClaude (?:AI|\d|Sonnet|Opus|Haiku)|Google Gemini|\bGemini (?:AI|\d|Pro|Flash|Ultra)"
)
NEGATION = re.compile(r"\b(not|no|none|never|neither|nor)\b|n['\u2019]t\b", re.IGNORECASE)
ALT_TEXT = re.compile(r"alt(ernative)? text", re.IGNORECASE)


def ai_declared(statements: Iterable[str], acknowledgements: Iterable[str]) -> bool:
    """Whether a declaration says an AI tool helped, or an acknowledgement thanks a named AI assistant
    for help, judged sentence by sentence. Publishers' notes on machine-written alt text don't count."""
    return any(discloses(statement, AI_TOOL) for statement in statements) or any(
        discloses(text, NAMED_TOOL) for text in acknowledgements
    )


def discloses(text: str, tools: re.Pattern[str]) -> bool:
    """Whether a sentence of the text names one of the tools as used, and isn't a negation or a note on
    machine-written alt text."""
    return any(
        tools.search(sentence)
        and AI_USE.search(sentence)
        and not NEGATION.search(sentence)
        and not ALT_TEXT.search(sentence)
        for sentence in re.split(r"(?<=[.;])\s+", text)
    )


def doc_id(item: Item) -> str:
    return f"{item.domain}_{item.source}_{url_hash(item.url)[:12]}"


def render(item: Item) -> str:
    """The document file: front matter (not scored), then "# Title" and the body."""
    authors = f"authors: {'; '.join(item.authors)}\n" if item.authors else ""
    front = (
        f"---\nurl: {item.url}\npublished: {item.published.isoformat()}\nsource: {item.source}\n"
        f"domain: {item.domain}\nlicense: {item.license}\n{authors}---\n\n"
    )
    title = normalize(item.title).replace("\n", " ")
    return front + f"# {title}\n\n{normalize(item.body)}\n"


def check(item: Item, month: str) -> str | None:  # noqa: PLR0911 -- one return per rule, in order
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


def write(item: Item, directory: Path) -> Path:
    path = directory / f"{doc_id(item)}.md"
    path.write_text(render(item), encoding="utf-8", newline="\n")
    return path


SOURCES = tuple(module.name for module in pkgutil.iter_modules(sources.__path__))
URLS = Path("inputs/urls")  # the month's documents: one <source>.txt per source, one URL per line


def find(month: str, names: Iterable[str], limit: int) -> None:
    """Write inputs/urls/<source>.txt for each named source: up to limit documents per domain first
    published in the month, each one that fetch() turns into a document passing check()."""
    URLS.mkdir(parents=True, exist_ok=True)
    for name in names:
        urls = list(source(name).find(month, limit))
        (URLS / f"{name}.txt").write_text("".join(f"{url}\n" for url in urls), encoding="utf-8")
        click.echo(f"{name}: {len(urls)} URLs in {URLS / name}.txt")


def fetch(month: str, names: Iterable[str]) -> None:
    """Write a document to inputs/documents/ for every URL in each named source's list, skipping (and
    saying why) any that can't be one."""
    DOCUMENTS.mkdir(parents=True, exist_ok=True)
    for name in names:
        module, written = source(name), 0
        for url in listed(name):
            item = module.fetch(url)
            if isinstance(item, str):
                skip(url, item)
            elif (reason := check(item, month)) is not None:
                skip(url, reason)
            else:
                write(item, DOCUMENTS)
                written += 1
        click.echo(f"{name}: {written} documents")


def listed(name: str) -> list[str]:
    """The URLs in inputs/urls/<name>.txt; blank lines and lines starting with # don't count."""
    lines = (URLS / f"{name}.txt").read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def source(name: str) -> ModuleType:
    """A module in sources/. Each has find(month, limit), which yields the URLs of up to limit documents
    per domain first published in the month, and fetch(url), which returns the document at a URL as an
    Item, or why it can't be one."""
    return importlib.import_module(f"everything_is_tokens.collect.sources.{name}")
