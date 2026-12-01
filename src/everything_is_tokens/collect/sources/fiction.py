"""Original fiction from English Wikidot writing communities (all CC BY-SA 3.0): the SCP Wiki, the
Wanderers' Library and the Backrooms wiki. find() lists the pages the Crom API says were created in the
month; fetch() looks one page up on Crom, fetches its rendered HTML from Wikidot (cached under
outputs/cache/fiction/) and cleans it to Markdown.

Eligible: a story (tale, GoI-format, Wanderers' Library entry) or an in-universe article (SCP, Backrooms
level or entity) created in the month, not a translation or rewrite, rated 0 or more. fetch() turns away
other kinds of page, translations, rewrites and pages with no author to credit; the rating, which moves
with every vote, is find()'s alone. Order: pages rated SURVIVED or more (past the deletion vote) before
the rest, each tier by sha1(url). At most PER_AUTHOR documents per author and MAX_SCP_ARTICLES SCP
articles; the rest are stories and Backrooms articles."""

import json
import re
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from datetime import datetime

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    html_to_markdown,
    http_get,
    month_bounds,
    normalize,
    skip,
    url_hash,
)

CROM = "https://api.crom.avn.sh/graphql"
SCP = "http://scp-wiki.wikidot.com/"
LIBRARY = "http://wanderers-library.wikidot.com/"
BACKROOMS = "http://backrooms-wiki.wikidot.com/"
SITES = (SCP, LIBRARY, BACKROOMS)
LICENSE = "CC-BY-SA-3.0"
DOMAIN = "fiction"
SOURCE = "fiction"
PER_AUTHOR = 2
MAX_SCP_ARTICLES = 15
SURVIVED = 10  # rated this high: past the deletion vote
SECONDS_BETWEEN_PAGES = 1.0

STORY_TAGS = {"tale", "goi-format"}
ARTICLE_TAGS = {"scp", "level", "entity", "phenomenon", "object", "person-of-interest"}
NOT_ORIGINAL_TAGS = {"international", "rewrite", "rewritten"}
NOT_STORY_TAGS = {"hub", "artwork", "art", "news", "guide", "essay", "admin", "author", "translator"}
AUTHOR_ROLES = {"AUTHOR", "SUBMITTER", "REWRITE"}

PAGES_QUERY = """
query($after: ID, $site: String!, $start: DateTime!, $end: DateTime!) {
  pages(first: 100, after: $after, sort: {key: CREATED_AT, order: ASC},
        filter: {url: {startsWith: $site}, wikidotInfo: {createdAt: {gte: $start, lt: $end}}}) {
    edges { node { ...fields } }
    pageInfo { hasNextPage endCursor }
  }
}"""
PAGE_QUERY = "query($url: URL!) { page(url: $url) { ...fields } }"
# What both queries ask of a page, so find() and fetch() build documents from the same record.
PAGE_FIELDS = """
fragment fields on Page {
  url
  wikidotInfo { title category rating tags createdAt createdBy { name } }
  attributions { type user { name } }
  translationOf { url }
}"""


def has_class(name: str) -> str:
    return f"contains(concat(' ', normalize-space(@class), ' '), ' {name} ')"


# Wikidot and theme boilerplate inside #page-content: rating module, author boxes, bylines and
# info panels, license box, listing preview, content warnings, embedded comments, series navigation,
# footnote markers, and the toggle labels of collapsible blocks.
BOILERPLATE_CLASSES = (
    "page-rate-widget-box", "rate-box-with-credit-button", "creditRate", "credit", "authorbox",
    "authorlink-wrapper", "author-label", "byline", "info-container", "infobox", "licensebox", "preview",
    "content-separator", "modal-wrapper", "comments-box", "footer-wikiwalk-nav", "earthworm",
    "footnoteref", "collapsible-block-folded", "collapsible-block-unfolded-link", "colmod-link-top",
)  # fmt: skip
# Hidden blocks hold theme source; collapsible bodies and inactive tabs are story.
HIDDEN = (
    "contains(translate(@style, ' ', ''), 'display:none')"
    f" and not({has_class('collapsible-block-unfolded')}) and not(starts-with(@id, 'wiki-tab'))"
)
WORD_COUNT = "self::p and starts-with(normalize-space(.), 'Word Count:')"
BOILERPLATE_XPATH = " | ".join(
    f".//*[{test}]" for test in [*map(has_class, BOILERPLATE_CLASSES), HIDDEN, WORD_COUNT]
)
FOLDABLE_XPATH = f".//*[{has_class('collapsible-block')} or {has_class('colmod-block')}]"
LABEL_XPATH = f".//*[{has_class('collapsible-block-link')} or {has_class('colmod-link-top')}]"
COLMOD_CONTENT_XPATH = f".//*[{has_class('colmod-content')}]"  # a colmod's body, inside list scaffolding
FOOTNOTES_XPATH = f".//*[{has_class('footnotes-footer')}]"
USER_XPATH = f".//*[{has_class('printuser')}]"
# Wikidot hides email addresses reversed, "@" as "|", doubled around "#"; a script restores them.
EMAIL_XPATH = f".//*[{has_class('wiki-email')}]"
# A story split across /offset/N pages shows only its first part here.
OFFSET_XPATH = f".//*[{has_class('offset')}]"
BLOCKS = ("p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd", "table")
CREDIT_WORDS = re.compile(
    r"\b(?:by|written|authors?|credits?|thanks|works|more from|created|citation|licens\w*)\b", re.IGNORECASE
)
SHORT = 300  # characters: a credit line, not a passage of story
# Credits that mark a page as a rewrite of an older page or a translation.
NOT_ORIGINAL_NOTE = re.compile(
    r"(?i:\brewritten by\b|\brewrite (?:of|by)\b|\boriginal (?:page|article|version)\b)"
    r"|\b[A-Z][a-z]+-to-English\b"
)
# Series navigation written into the page: "« SCP-9851 | SCP-9852 | SCP-9853 »".
SERIES_NAVIGATION = re.compile(r"^(?:«|<<).*»$", re.MULTILINE)
# Spacing left by empty lines and dividers: a line holding only a hard break, rules at either end.
EMPTY_BREAKS = re.compile(r"^\\$", re.MULTILINE)
# Template variables a component left unfilled: "{$caption}".
PLACEHOLDER = re.compile(r"\{\$[\w-]+\}")
WORD_COUNT_LINE = re.compile(r"^\W*word count:.*$", re.MULTILINE | re.IGNORECASE)
EDGE_RULES = re.compile(r"^(?:-{3,}\s*)+|(?:\n-{3,}\s*)+$")


def crom(query: str, variables: dict) -> dict:
    """The data of Crom's answer to a query that asks for pages' ...fields. Crom answers in JSON only
    to a request that accepts it, a header cached_get doesn't send, so its answers aren't cached."""
    params = urllib.parse.urlencode({"query": query + PAGE_FIELDS, "variables": json.dumps(variables)})
    response = json.loads(http_get(f"{CROM}?{params}", {"Accept": "application/json"}))
    if response.get("errors"):
        msg = f"Crom: {response['errors']}"
        raise RuntimeError(msg)
    return response["data"]


def crom_pages(site: str, month: str) -> list[dict]:
    """Every page Crom knows on SITE created in MONTH."""
    start, end = month_bounds(month)
    pages, after = [], None
    while True:
        variables = {"after": after, "site": site, "start": start.isoformat(), "end": end.isoformat()}
        connection = crom(PAGES_QUERY, variables)["pages"]
        pages += [edge["node"] for edge in connection["edges"]]
        if not connection["pageInfo"]["hasNextPage"]:
            return pages
        after = connection["pageInfo"]["endCursor"]


def kind(page: dict) -> str | None:
    """ "story", "article", or None for anything else (hubs, art, components, translations, rewrites)."""
    info = page["wikidotInfo"]
    tags = set(info["tags"])
    roles = {attribution["type"] for attribution in page["attributions"]}
    if info["category"] != "_default" or page["translationOf"] or "TRANSLATOR" in roles:
        return None
    if tags & NOT_ORIGINAL_TAGS or "REWRITE" in roles:
        return None
    if tags & STORY_TAGS:
        return "story"
    if tags & ARTICLE_TAGS:
        return "article"
    if page["url"].startswith(LIBRARY) and not tags & NOT_STORY_TAGS:
        return "story"
    return None


def authors(page: dict) -> list[str]:
    named = [
        attribution["user"]["name"]
        for attribution in page["attributions"]
        if attribution["type"] in AUTHOR_ROLES and attribution["user"]
    ]
    creator = page["wikidotInfo"]["createdBy"]
    return named or ([creator["name"]] if creator else [])


def ordered(pages: list[dict]) -> list[dict]:
    """Eligible pages: rated SURVIVED or more first, then the rest, each tier by sha1(url)."""
    eligible = [page for page in pages if kind(page) and (page["wikidotInfo"]["rating"] or 0) >= 0]

    def key(page: dict) -> tuple[bool, str]:
        return ((page["wikidotInfo"]["rating"] or 0) < SURVIVED, url_hash(page["url"]))

    return sorted(eligible, key=key)


def is_credit(text: str, names: list[str]) -> bool:
    """A short passage naming one of the page's authors next to a credit word."""
    lowered = " ".join(text.split()).lower()
    named = any(name.lower() in lowered or name.lower().replace("_", " ") in lowered for name in names)
    return named and len(lowered) < SHORT and bool(CREDIT_WORDS.search(lowered))


def drop(element: lxml.html.HtmlElement) -> str:
    """Remove ELEMENT, keeping any footnotes inside it in its place; returns the removed text."""
    for footnotes in element.xpath(FOOTNOTES_XPATH):
        element.addprevious(footnotes)
    text = element.text_content()
    element.drop_tree()
    return text


def strip_boilerplate(content: lxml.html.HtmlElement, names: list[str]) -> str:
    """Remove boilerplate and author credits from CONTENT in place; returns the removed text."""
    removed = []
    for block in content.xpath(FOLDABLE_XPATH):
        label = " ".join(link.text_content() for link in block.xpath(LABEL_XPATH))
        if block.getparent() is None:
            continue
        if is_credit(label, names) or CREDIT_WORDS.search(label):
            removed.append(drop(block))
        elif block.xpath(f"self::*[{has_class('colmod-block')}]"):
            for body in block.xpath(COLMOD_CONTENT_XPATH):
                block.addprevious(body)
            removed.append(drop(block))
    removed += [
        drop(element) for element in content.xpath(BOILERPLATE_XPATH) if element.getparent() is not None
    ]
    for user in content.xpath(USER_XPATH):
        block = next((ancestor for ancestor in user.iterancestors(*BLOCKS)), user)
        if block.getparent() is not None:
            removed.append(drop(block))
    removed += [
        drop(block)
        for block in list(content.iter(*BLOCKS))
        if block.getparent() is not None and is_credit(block.text_content(), names)
    ]
    lxml.etree.strip_elements(content, "iframe", with_tail=False)
    return "\n".join(removed)


def drop_placeholders(markdown: str) -> str:
    """Remove unfilled template variables, and the lines left with no words."""
    kept = []
    for line in markdown.split("\n"):
        filled = PLACEHOLDER.sub("", line)
        kept.append(filled if filled == line or re.search(r"\w", filled) else "")
    return "\n".join(kept)


def parse(html: str) -> lxml.html.HtmlElement:
    """lxml.html.fromstring, typed as the HtmlElement it returns for a page."""
    return lxml.html.fromstring(html)


def clean(html: str, names: list[str]) -> tuple[str, str]:
    """Markdown of a Wikidot page's #page-content without boilerplate or credits, and the removed text."""
    content = parse(html).get_element_by_id("page-content")
    removed = strip_boilerplate(content, names)
    for email in content.xpath(EMAIL_XPATH):
        email.text = (email.text or "").split("#")[0][::-1].replace("|", "@")
    markdown = html_to_markdown(lxml.html.tostring(content, encoding="unicode"))
    markdown = WORD_COUNT_LINE.sub("", SERIES_NAVIGATION.sub("", markdown))
    markdown = EMPTY_BREAKS.sub("", drop_placeholders(markdown))
    return EDGE_RULES.sub("", normalize(markdown)), removed


def fetch(url: str) -> Item | str:
    """The page at URL as Crom describes it, or why it can't be a document."""
    address = "http://" + url.split("://", 1)[-1]  # Crom knows pages by their http URLs
    if not address.startswith(SITES):
        return "not a page on the SCP Wiki, the Wanderers' Library or the Backrooms wiki"
    page = crom(PAGE_QUERY, {"url": address})["page"]
    if page["wikidotInfo"] is None:
        return "a page Crom doesn't know"
    return document(page)


def document(page: dict) -> Item | str:
    """The document of a page Crom describes, crediting its authors as the license asks, or why it can't
    be one: not an original story or in-universe article, no author to credit, split across offset pages,
    or credited as a rewrite or translation."""
    if kind(page) is None:
        return "not an original story or in-universe article"
    if not (names := authors(page)):
        return "no author to credit"
    url = page["url"].replace("http://", "https://", 1)
    html = cached_get(url, SOURCE, spacing=SECONDS_BETWEEN_PAGES).decode("utf-8")
    if parse(html).xpath(OFFSET_XPATH):
        return "split across offset pages"
    body, removed = clean(html, names)
    if NOT_ORIGINAL_NOTE.search(removed):
        return "credits name a rewrite or translation"
    published = datetime.fromisoformat(page["wikidotInfo"]["createdAt"])
    title = page["wikidotInfo"]["title"] or url.rsplit("/", 1)[-1]
    return Item(DOMAIN, SOURCE, url, published, LICENSE, title, body, authors=tuple(names))


def find(month: str, limit: int) -> Iterator[str]:
    pages = ordered([page for site in SITES for page in crom_pages(site, month)])
    by_author: Counter[str] = Counter()
    scp_articles = 0
    yielded = 0
    for page in pages:
        if yielded == limit:
            return
        names = authors(page)
        if any(by_author[name] >= PER_AUTHOR for name in names):
            skip(page["url"], "author cap")
            continue
        is_scp_article = page["url"].startswith(SCP) and kind(page) == "article"
        if is_scp_article and scp_articles >= MAX_SCP_ARTICLES:
            skip(page["url"], "SCP article cap")
            continue
        item = document(page)
        if isinstance(item, str):
            skip(page["url"], item)
        elif (reason := check(item, month)) is not None:
            skip(item.url, reason)
        else:
            by_author.update(names)
            scp_articles += is_scp_article
            yielded += 1
            yield item.url
