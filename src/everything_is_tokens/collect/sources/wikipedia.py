"""Articles created in the month on Wikipedia: `reference` from the English Wikipedia and
`multilingual` from the French, German, Spanish, Japanese and Chinese Wikipedias.

find() lists up to `limit` English articles and `limit // 5` from each other wiki, interleaved
(en, fr, en, de, en, es, en, ja, en, zh, ...), so `et find wikipedia --limit N` lists N of each
domain. Candidates are the month's non-bot page creations in the main namespace, in sha1 order of
their curid URL. Each is the revision current at the end of the month (or now, if sooner), listed by
its permanent link (/w/index.php?title=...&oldid=...). fetch() renders the revision a permanent link
names with the Action API's parse and cleans it to Markdown.

Wikimedia allows 10 requests a minute to a User-Agent without contact details, so every request
waits for its turn; parses and first revisions are cached under outputs/cache/wikipedia/.
"""

import json
import re
import urllib.parse
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime

import lxml.etree
import lxml.html

from everything_is_tokens.collect import (
    Item,
    cached_get,
    check,
    classes,
    html_to_markdown,
    http_get,
    month_bounds,
    normalize,
    pace,
    remove,
    skip,
    text_of,
    url_hash,
)

DOMAINS = ("reference", "multilingual")
INTERVAL = 6.5  # seconds between requests: Wikimedia's 10 a minute for unidentified clients
MIN_WIKITEXT = 8_000  # current wikitext bytes; shorter pages rarely clean to 4,000 bytes of body
MIN_PROSE_SHARE = 0.5  # body bytes outside tables and lists
MAX_PER_CREATOR = 2
LICENSE = "CC-BY-SA-4.0"
FOREIGN = ("fr", "de", "es", "ja", "zh")
WIKIS = {"en": "reference"} | dict.fromkeys(FOREIGN, "multilingual")  # each wiki's domain
PERMANENT_LINK = re.compile(r"https://(\w+)\.wikipedia\.org/w/index\.php\?(?:.*&)?oldid=(\d+)(?:&.*)?")

TRANSLATION_TEMPLATES = {
    "en": "Template:Translated page",
    "fr": "Template:Traduction/Référence",
    "de": "Template:Übersetzungshinweis",
    "es": "Template:Traducido ref",
    "ja": "Template:翻訳告知",
    "zh": "Template:Translated page",
}

# Default summaries quote the page's opening wikitext, which says nothing about where it came from.
AUTOSUMMARY = re.compile(
    r"Created page with|Page créée avec|Die Seite wurde neu angelegt|Página creada con|ページの作成|"
    r"创建页面|建立內容為|已建立頁面|创建了页面|新頁面"
)
# A first edit summary naming another page, a draft, a split, a merge or a translation.
BORROWED = re.compile(
    r"translat|split|moved|copied|copy|merg|draft|from \[\[|(?-i:\[\[:?[a-z]{2,3}:)|"
    r"tradu|scission|fusion|déplac|copi|brouillon|"
    r"übersetz|auslager|ausgelager|kopiert|verschoben|entwurf|artikelwerkstatt|"
    r"dividid|fusi[oó]n|trasladad|borrador|"
    r"翻訳|翻译|翻譯|分割|統合|転記|移動|移动|下書き|草稿|拆分|合并|合併|复制|複製|自英|自日",
    re.IGNORECASE,
)
# Lists, sports seasons, elections, discographies: tables and templates more than prose.
TEMPLATED_TITLE = re.compile(
    r"^(Lists? of|Liste |Lista de|Anexo:)|\bseasons?\b|\belections?\b|\bballot measures?\b|"
    r"\bdiscography\b|\bfilmography\b|"
    r"\bSaison\b|[ÉE]lections?\b|Discographie|Filmographie|Wahl\b|Wahlen\b|Wahlkreis|Spielzeit|"
    r"Diskografie|Filmografie|Temporada|Elecci[oó]n|Discograf[ií]a|Filmograf[ií]a|"
    r"一覧|シーズン|選挙|列表|赛季|賽季|选举|選舉|選手権|锦标赛|錦標賽|"
    r"^\d{4}(?:[\u2013/-]\d{2,4})?\b.*\b(?:team|squad|league|cup|championships?|tournament|grand prix|"
    r"open|games|series|playoffs|bowl|rally|tour|draft|race|Championnat|Coupe|Meisterschaft|Pokal|"
    r"Campeonato|Copa|Torneo|Liga|Ligue)\b",
    re.IGNORECASE,
)
AI_GENERATED = re.compile(
    r"AI[-_ ]generated|LLM|generad[oa]s? (por|con) (IA|inteligencia)|par (une )?IA|KI-generiert|"
    r"生成AI|AI生成|人工智能生成|生成式人工智能",
    re.IGNORECASE,
)
DELETION = re.compile(
    r"deletion|speedy|Löschkandidat|Schnelllösch|suppression|borrar|Borrado|削除|删除|刪除|存废|存廢",
    re.IGNORECASE,
)

DROP_CLASSES = {
    "infobox", "infobox_v2", "infobox_v3", "navbox", "navbox-styles", "vertical-navbox", "sidebar",
    "hatnote", "dablink", "rellink", "ambox", "ombox", "tmbox", "cmbox", "fmbox", "imbox", "mbox-small",
    "metadata", "noprint", "navigation-not-searchable", "NavFrame", "mw-editsection", "reference",
    "references", "reflist", "mw-references-wrap", "refbegin", "mw-cite-backlink", "toc", "thumb",
    "gallery", "shortdescription", "mw-empty-elt", "bandeau-container", "bandeau-article", "homonymie",
    "sisterproject", "sistersitebox", "side-box", "portalbox", "catlinks", "printfooter", "geo",
    "Inline-Template", "noexcerpt", "noteTA", "mw-kartographer-maplink", "mw-kartographer-map",
    "mediaContainer", "mw-ext-score", "timeline-wrapper", "mw-graph", "mw-ext-chart",
}  # fmt: skip
DROP_TAGS = ("figure", "style", "link", "meta", "audio", "video", "input", "label")
DROP_SECTIONS = {
    "see also", "external links", "references", "notes", "further reading", "bibliography", "sources",
    "citations", "footnotes", "works cited", "notes and references", "explanatory notes",
    "references and notes", "general references", "gallery",
    "notes et références", "références", "voir aussi", "liens externes", "bibliographie",
    "articles connexes", "annexes", "galerie",
    "literatur", "weblinks", "einzelnachweise", "anmerkungen", "siehe auch", "quellen", "belege",
    "fußnoten",
    "referencias", "enlaces externos", "véase también", "notas", "bibliografía", "fuentes", "galería",
    "脚注", "出典", "参考文献", "関連項目", "外部リンク", "注釈", "関連文献", "参照", "注記",
    "參考文獻", "参见", "參見", "外部链接", "外部連結", "外部連接", "注释", "註釋", "腳註",
    "参考资料", "參考資料", "延伸阅读", "延伸閱讀", "相关条目", "相關條目", "参考", "參考", "註解", "注解",
}  # fmt: skip


def api(lang: str, params: dict[str, str], *, cache: bool) -> dict:
    """One Action API request, INTERVAL after the last; `cache` for immutable answers."""
    query = urllib.parse.urlencode(sorted({**params, "format": "json", "formatversion": "2"}.items()))
    url = f"https://{lang}.wikipedia.org/w/api.php?{query}"
    if cache:
        return json.loads(cached_get(url, "wikipedia", spacing=INTERVAL))
    pace("wikipedia", INTERVAL)
    return json.loads(http_get(url))


def answers(lang: str, params: dict[str, str]) -> Iterator[dict]:
    """Each answer to a query, following its continuations."""
    more: dict[str, str] = {}
    while True:
        answer = api(lang, {**params, **more}, cache=False)
        yield answer
        if "continue" not in answer:
            return
        more = answer["continue"]


def creations(lang: str, month: str) -> list[dict]:
    """The month's main-namespace page creations by non-bots, up to the start of today (UTC)."""
    start, end = month_bounds(month)
    today = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    params = {
        "action": "query",
        "list": "recentchanges",
        "rctype": "new",
        "rcnamespace": "0",
        "rcshow": "!redirect|!bot",
        "rcdir": "newer",
        "rcstart": start.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "rcend": min(end, today).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "rcprop": "title|ids|timestamp|user|comment|tags",
        "rclimit": "max",
    }
    return [change for answer in answers(lang, params) for change in answer["query"]["recentchanges"]]


def borrowed(revision: dict) -> str | None:
    """Why a first revision looks like old text (a translation, split, merge or moved draft), or None."""
    if any(tag.startswith("contenttranslation") for tag in revision["tags"]):
        return "content translation"
    if "mw-new-redirect" in revision["tags"]:
        return "began as a redirect, so likely split from its target"
    comment = revision.get("comment", "")
    if not AUTOSUMMARY.search(comment) and BORROWED.search(comment):
        return f"first summary {comment[:80]!r}"
    return None


def page_info(lang: str, pageids: list[int]) -> dict[int, dict]:
    """Current state of up to 50 pages: info, disambiguation, latest revision, language links."""
    params = {
        "action": "query",
        "pageids": "|".join(map(str, pageids)),
        "prop": "info|pageprops|revisions|langlinks",
        "inprop": "talkid",
        "ppprop": "disambiguation",
        "rvprop": "ids|timestamp",
        "lllimit": "max",
    }
    pages: dict[int, dict] = {}
    for answer in answers(lang, params):
        for page in answer["query"]["pages"]:
            known = pages.setdefault(page["pageid"], page)
            if known is not page:
                known.setdefault("langlinks", []).extend(page.get("langlinks", []))
    return pages


def translated_talk(lang: str, talkids: list[int]) -> set[int]:
    """The talk pages, of up to 50, that carry the wiki's translation-credit template."""
    if not talkids:
        return set()
    ids, template = "|".join(map(str, talkids)), TRANSLATION_TEMPLATES[lang]
    params = {
        "action": "query",
        "pageids": ids,
        "prop": "templates",
        "tltemplates": template,
        "tllimit": "max",
    }
    answer = api(lang, params, cache=False)
    return {page["pageid"] for page in answer["query"]["pages"] if page.get("templates")}


def revision(lang: str, pageid: int, **params: str) -> dict:
    """One revision of the page: its first (rvdir="newer"), or the one current at rvstart (rvdir="older")."""
    query = {"action": "query", "pageids": str(pageid), "prop": "revisions", "rvlimit": "1", **params}
    return api(lang, query, cache=True)["query"]["pages"][0]["revisions"][0]


def parse(lang: str, revid: int) -> dict:
    prop = "text|categories|templates"
    params = {"action": "parse", "oldid": str(revid), "prop": prop, "disableeditsection": "1"}
    return api(lang, params, cache=True)["parse"]


def flagged(parsed: dict) -> str | None:
    """Why the page's categories or templates rule it out (AI text, pending deletion), or None."""
    templates = [t["title"] for t in parsed["templates"]]
    hidden = [c["category"] for c in parsed["categories"] if c.get("hidden")]
    for name in templates + [c["category"] for c in parsed["categories"]]:
        if AI_GENERATED.search(name.replace("_", " ")):
            return f"tagged {name!r}"
    for name in templates + hidden:
        if DELETION.search(name):
            return f"tagged {name!r}"
    return None


Element = lxml.etree._Element  # the lxml stubs' name for a parsed element


def heading_level(element: Element) -> int | None:
    if element.tag in {"h2", "h3", "h4", "h5", "h6"}:
        return int(str(element.tag)[1])
    if element.tag == "div" and "mw-heading" in classes(element):
        return next(filter(None, map(heading_level, element)), None)
    return None


def drop_sections(root: Element) -> None:
    """Take out back-matter sections (references, see also, links) with their subsections."""
    dropping: int | None = None
    for child in list(root):
        level = heading_level(child)
        if level is not None and (dropping is None or level <= dropping):
            title = re.sub(r"[\s:\uff1a]+$", "", text_of(child)).lower()
            dropping = level if title in DROP_SECTIONS else None
        if dropping is not None:
            remove(child)


def plain_table(table: Element) -> bool:
    """A wikitable that renders as a pipe table: no merged cells, nested tables or block content."""
    if "wikitable" not in classes(table):
        return False
    for cell in table.iter("td", "th"):
        if cell.get("rowspan", "1") != "1" or cell.get("colspan", "1") != "1":
            return False
    return next(table.iter("table", "ul", "ol", "dl", "p", "div"), table) is table


def math_text(element: Element) -> str:
    """$TeX$ (or $$TeX$$ for display math) from a rendered math element's alt text."""
    math = next(element.iter("math"), None)
    tex = str(math.get("alttext", "")) if math is not None else text_of(element)
    tex = re.sub(r"^\{\\(?:displaystyle|textstyle)\s*(.*)\}$", r"\1", tex.strip(), flags=re.DOTALL).strip()
    display = any("mwe-math-mathml-display" in classes(e) for e in element.iter())
    return f"$${tex}$$" if display else f"${tex}$"


def header_row(table: Element) -> None:
    """Strip the table's attributes (pandoc prints them after the caption) and move a leading row of
    header cells into a thead, which pandoc needs to make it the pipe table's header."""
    table.attrib.clear()
    first = next(table.iter("tr"), None)
    if first is None or table.find("thead") is not None or any(cell.tag != "th" for cell in first):
        return
    thead = lxml.etree.Element("thead")
    thead.append(first)  # append moves the row out of its tbody
    table.insert(0 if table.find("caption") is None else 1, thead)


def unwanted(element: Element) -> bool:
    """Boxes, navigation, back matter, media, hidden text, and tables that won't make pipe tables."""
    hidden = "display:none" in str(element.get("style", "")).replace(" ", "")
    boxed = element.get("role") in {"navigation", "note"} or element.get("id") in {"toc", "coordinates"}
    table = element.tag == "table" and not plain_table(element)
    remark = element.tag == "sup" and re.fullmatch(r"\s*\[.*\]\s*", text_of(element), re.DOTALL) is not None
    dropped = element.tag in DROP_TAGS or bool(classes(element) & DROP_CLASSES)
    return dropped or hidden or boxed or table or remark


def clean(html: str) -> str:
    """Markdown of a parsed article: prose, headings, lists and simple tables; no back matter."""
    root = lxml.html.fromstring(html)
    for element in [e for e in root.iter() if "mwe-math-element" in classes(e)]:
        span = lxml.etree.Element("span")
        span.text = math_text(element)
        span.tail = element.tail
        element.tail = None
        element.addnext(span)
        remove(element)
    lxml.etree.strip_elements(root, lxml.etree.Comment, with_tail=False)
    for element in [e for e in root.iter() if unwanted(e)]:
        remove(element)
    for table in list(root.iter("table")):
        header_row(table)
    for dl in [e for e in root.iter("dl") if next(e.iter("dt"), None) is None]:
        dl.tag = "div"
        for dd in dl.iter("dd"):
            dd.tag = "p"
    drop_sections(root)
    lxml.etree.strip_tags(root, "abbr", "small", "big")  # pandoc writes these as [text]{.class title=...}
    markdown = html_to_markdown(lxml.html.tostring(root, encoding="unicode"))
    return drop_empty_headings(normalize(markdown.replace("\u200b", "")))  # zero-width spaces sat before refs


def drop_empty_headings(markdown: str) -> str:
    """Remove headings left with nothing under them (their tables or galleries were dropped)."""
    kept: list[str] = []
    below: int | None = None  # the level of the next kept heading; 0 for content; None at the end
    fenced = False
    for line in reversed(markdown.split("\n")):
        fenced ^= line.startswith("```")
        heading = None if fenced else re.match(r"(#+) ", line)
        if heading:
            level = len(heading.group(1))
            if below is None or 0 < below <= level:
                continue
            below = level
        elif line.strip():
            below = 0
        kept.append(line)
    return normalize("\n".join(reversed(kept)))


def prose_share(markdown: str) -> float:
    """The share of non-blank bytes outside tables, lists (with their indented lines) and definitions."""
    lines = [line for line in markdown.split("\n") if line.strip()]
    listed = sum(len(line) for line in lines if re.match(r"(\s*(\||[-*+] |\d+[.)] |:\s)|\s\s)", line))
    total = sum(len(line) for line in lines)
    return 1 - listed / total if total else 0.0


def article_url(lang: str, title: str, revid: int) -> str:
    return f"https://{lang}.wikipedia.org/w/index.php?" + urllib.parse.urlencode(
        {"title": title.replace(" ", "_"), "oldid": str(revid)}
    )


def fetch(url: str) -> Item | str:
    """The article revision a permanent link names, or why it can't be a document."""
    link = PERMANENT_LINK.fullmatch(url)
    if link is None or link[1] not in WIKIS:
        return f"not a permanent link (/w/index.php?title=...&oldid=...) on the {'/'.join(WIKIS)} Wikipedias"
    return article(link[1], int(link[2]))


def article(lang: str, revid: int) -> Item | str:
    """One revision of an article, first published with its page's first revision, or why it can't be a
    document: tagged as AI-generated or for deletion, begun as borrowed text, or mostly tables and lists."""
    parsed = parse(lang, revid)
    body = clean(parsed["text"])
    first = revision(lang, parsed["pageid"], rvprop="ids|timestamp|comment|tags", rvdir="newer")
    url = article_url(lang, parsed["title"], revid)
    published = datetime.fromisoformat(first["timestamp"])
    share = prose_share(body)
    reason = (
        flagged(parsed)
        or borrowed(first)
        or (f"prose is {share:.0%} of the body" if share < MIN_PROSE_SHARE else None)
    )
    return reason or Item(WIKIS[lang], "wikipedia", url, published, LICENSE, parsed["title"], body)


def screened(lang: str, month: str) -> list[dict]:
    """The month's creations that their creation record doesn't rule out, in sha1 order of curid URL."""
    keep = []
    for created in creations(lang, month):
        url = f"https://{lang}.wikipedia.org/wiki?curid={created['pageid']}"
        reason = borrowed(created) or (
            "templated title" if TEMPLATED_TITLE.search(created["title"]) else None
        )
        if reason:
            skip(url, reason)
        else:
            keep.append({**created, "url": url})
    return sorted(keep, key=lambda c: url_hash(c["url"]))


def candidates(lang: str, month: str) -> Iterator[tuple[dict, dict]]:
    """(creation, current page) pairs that pass the batched checks, 50 pages to a request."""
    pending = screened(lang, month)
    for start in range(0, len(pending), 50):
        batch = pending[start : start + 50]
        pages = page_info(lang, [c["pageid"] for c in batch])
        talk = translated_talk(lang, [p["talkid"] for p in pages.values() if "talkid" in p])
        for created in batch:
            page = pages[created["pageid"]]
            reason = (
                "deleted" if page.get("missing")
                else "redirect" if page.get("redirect")
                else "moved out of the main namespace" if page["ns"] != 0
                else "disambiguation" if "disambiguation" in page.get("pageprops", {})
                else f"{page['length']} bytes of wikitext" if page["length"] < MIN_WIKITEXT
                else "translation credited on talk page" if page.get("talkid") in talk
                else "has language links" if lang != "en" and page.get("langlinks")
                else None
            )  # fmt: skip
            if reason:
                skip(created["url"], reason)
            else:
                yield created, page


def articles(lang: str, month: str, quota: int) -> Iterator[str]:
    """Permanent links to up to `quota` checked articles from one wiki, at most MAX_PER_CREATOR per
    creator."""
    _, end = month_bounds(month)
    per_creator: Counter[str] = Counter()
    accepted = 0
    for created, page in candidates(lang, month):
        if accepted == quota:
            return
        if per_creator[created["user"]] >= MAX_PER_CREATOR:
            skip(created["url"], "creator already has two")
            continue
        latest = page["revisions"][0]
        if datetime.fromisoformat(latest["timestamp"]) >= end:
            latest = revision(
                lang, page["pageid"], rvprop="ids", rvdir="older", rvstart=f"{end:%Y-%m-%dT%H:%M:%SZ}"
            )
        item = article(lang, latest["revid"])
        if isinstance(item, str):
            skip(created["url"], item)
        elif (reason := check(item, month)) is not None:
            skip(item.url, reason)
        else:
            per_creator[created["user"]] += 1
            accepted += 1
            yield item.url


def find(month: str, limit: int) -> Iterator[str]:
    streams = {"en": articles("en", month, limit)} | {
        lang: articles(lang, month, limit // len(FOREIGN)) for lang in FOREIGN
    }
    order = [lang for foreign in FOREIGN for lang in ("en", foreign)]
    while streams:
        for lang in order:
            if lang in streams:
                url = next(streams[lang], None)
                if url is None:
                    del streams[lang]
                else:
                    yield url
