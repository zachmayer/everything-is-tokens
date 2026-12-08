"""A post on its way to being a document: the rules it must meet, and its file."""

import hashlib
import re
from dataclasses import dataclass
from datetime import UTC, datetime

from everything_is_tokens.collect.markdown import LITERAL, normalize

MIN_BYTES = 4_000  # shorter documents are noisy; whole documents only, never truncated
MAX_BYTES = 256_000
MAX_REPEATED = 0.25  # the share of a document's bytes that may repeat an earlier paragraph verbatim


@dataclass(frozen=True)
class Item:
    domain: str
    source: str
    url: str  # canonical, tracking stripped
    published: datetime  # first publication, timezone-aware
    license: str  # the address of the page with the author's terms
    title: str
    body: str  # Markdown, without the title line
    author: str

    @property
    def file(self) -> str:
        """Its name in inputs/documents/."""
        return f"{self.domain}_{self.source}_{url_hash(self.url)[:12]}.md"


def url_hash(url: str) -> str:
    return hashlib.sha1(url.encode(), usedforsecurity=False).hexdigest()


def rejection(item: Item, month: str) -> str | None:
    """Why the item can't be one of the month's documents, or None."""
    if item.published.tzinfo is None:
        return "published has no timezone"
    if f"{item.published.astimezone(UTC):%Y-%m}" != month:
        return f"published {item.published.isoformat()}, outside {month}"
    size = len(normalize(item.body).encode("utf-8"))
    if not MIN_BYTES <= size <= MAX_BYTES:
        return f"{size} bytes, outside [{MIN_BYTES}, {MAX_BYTES}]"
    if repeated_share(item.body) > MAX_REPEATED:
        return f"over {MAX_REPEATED:.0%} of its text repeats an earlier paragraph verbatim"
    prose = LITERAL.sub("", item.body)
    # pandoc writes [TABLE] in place of a table Markdown can't hold
    if re.search(r"!\[|\]\(#|data:image|\[TABLE\]|</?(?:div|span|img|a|table|p|br)\b", prose):
        return "an image, an internal link, a data URI, HTML or an unconverted table outside code and math"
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


def render(item: Item) -> str:
    """The document file: front matter (not scored), then "# Title" and the body."""
    published = item.published.astimezone(UTC).isoformat()
    front = (
        f"---\nurl: {item.url}\npublished: {published}\nsource: {item.source}\ndomain: {item.domain}\n"
        f"license: {item.license}\nauthors: {item.author}\n---\n\n"
    )
    title = normalize(item.title).replace("\n", " ")
    return front + f"# {title}\n\n{normalize(item.body)}\n"
