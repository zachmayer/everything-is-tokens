"""arXiv's LaTeXML HTML as Markdown: the paper's own text in reading order, with math as its LaTeX,
tables as pipe tables, figure and table captions as paragraphs, acknowledgements and appendices,
and footnotes gathered into a closing Notes section. The title page (authors, affiliations, dates,
\\thanks notes, keywords), the bibliography, venue checklists, images and page chrome go."""

import re

import lxml.etree
import lxml.html

from everything_is_tokens.collect import classes, html_to_markdown, notes_html, plain_label, remove

MAX_ERRORS = 5  # LaTeXML error marks a paper may have before its HTML counts as broken
FRONT_MATTER_CHARS = 300  # loose paragraphs shorter than this outside the sections are dropped
DROP = {
    "ltx_authors", "ltx_dates", "ltx_bibliography", "ltx_title_document", "ltx_pubnotes", "ltx_note_mark",
    "ltx_tag_note", "ltx_note_type", "ltx_rdf", "ltx_classification", "ltx_keywords", "ltx_page_logo",
    "ltx_page_navbar", "ltx_TOC", "ltx_nodisplay", "ltx_ERROR",
}  # fmt: skip
PLACEHOLDER = re.compile(r"QZXMATH(\d{6})XZQ")
CHECKLIST = re.compile(r"checklist", re.IGNORECASE)  # NeurIPS-style templated checklists


def clean(html: bytes) -> tuple[str, int]:
    """The paper's Markdown body and its count of LaTeXML error marks. Math reaches pandoc as
    placeholders and comes back as its LaTeX alttext, so pandoc neither converts nor escapes it."""
    article = next(
        (e for e in lxml.html.fromstring(html).iter("article") if "ltx_document" in classes(e)), None
    )
    if article is None:
        return "", 0
    errors = len(_with_class(article, {"ltx_ERROR"}))
    chrome = _with_class(article, DROP) + list(article.iter("object", "img", "svg", "button"))
    for element in _loose_ends(article) + _hollow_sections(article) + chrome:
        remove(element)
    for heading in _with_class(article, {"ltx_title_abstract"}):
        heading.tag = "h2"
    held = _hold_math(article)
    _move_labels(article, held)
    notes = _footnotes(article)
    for table in list(article.iter("table")):
        _promote_header(table)
    for caption in article.iter("figcaption"):
        caption.tag = "p"
    lxml.etree.strip_tags(article, "figure")
    for element in article.iter():
        element.attrib.pop("id", None)  # LaTeXML ids would come out as {#id} attributes and ::: divs
    markdown = html_to_markdown(lxml.html.tostring(article, encoding="unicode") + notes_html(notes))
    markdown = "\n".join(_compact_row(line) for line in markdown.split("\n"))
    return PLACEHOLDER.sub(lambda match: held[int(match[1])], markdown), errors


def _with_class(tree: lxml.etree._Element, names: set[str]) -> list[lxml.etree._Element]:
    return [element for element in tree.iter() if classes(element) & names]


def _text(element: lxml.etree._Element) -> str:
    return " ".join(lxml.etree.tostring(element, method="text", encoding="unicode").split())


def _loose_ends(article: lxml.etree._Element) -> list[lxml.etree._Element]:
    """Short loose paragraphs before the first, or after the last, section or long paragraph:
    affiliations, addresses, emails, keywords and contribution notes from macros LaTeXML doesn't know."""
    loose = []
    if article.find("section") is None:
        return loose
    for children in (list(article), list(reversed(article))):
        for child in children:
            if child.tag == "section":
                break
            if "ltx_para" not in classes(child):
                continue
            if (
                len(lxml.etree.tostring(child, method="text", encoding="unicode").strip())
                >= FRONT_MATTER_CHARS
            ):
                break
            loose.append(child)
    return loose


def _hollow_sections(article: lxml.etree._Element) -> list[lxml.etree._Element]:
    """Sections that are only a heading, or titled as checklists (venue templates, not the
    authors' prose)."""
    hollow = []
    for section in article.iter("section"):
        heading = next(iter(section), None)
        if heading is None or not re.fullmatch(r"h[1-6]", str(heading.tag)):
            continue
        rest = "".join(_text(child) for child in list(section)[1:]) + (heading.tail or "").strip()
        if CHECKLIST.search(_text(heading)) or not rest:
            hollow.append(section)
    return hollow


def _tex(math: lxml.etree._Element) -> str:
    """The alttext, whitespace collapsed and without the \\displaystyle LaTeXML puts before each
    aligned cell; nested $x$ (as in \\text{for $x$}) as \\(x\\) so it can't end the outer $...$; in a
    tabular, bars as \\vert so pipe tables survive."""
    tex = re.sub(r"^\\displaystyle\b\s*", "", " ".join(math.get("alttext", "").split()))
    tex = re.sub(r"(?<!\\)\$(.*?)(?<!\\)\$", r"\\(\1\\)", tex)
    if any("ltx_eqn_table" not in classes(table) for table in math.iterancestors("table")):
        return tex.replace("\\|", "\\Vert ").replace("|", "\\vert ")
    return tex


def _equation_row(row: lxml.etree._Element) -> str:
    """One displayed equation row's LaTeX, without its equation number."""
    parts = []
    for cell in row.iterfind("td"):
        if "ltx_eqn_eqno" in classes(cell):
            continue
        maths = list(cell.iter("math"))
        if maths:
            parts.extend(_tex(math) for math in maths)
        elif text := _text(cell):
            parts.append(f"\\text{{{text}}}")
    return " ".join(part for part in parts if part)


def _hold_math(article: lxml.etree._Element) -> list[str]:
    """Replace equation tables and math with placeholders; return the LaTeX they stand for."""
    held: list[str] = []

    def hold(tex: str) -> str:
        held.append(tex)
        return f"QZXMATH{len(held) - 1:06d}XZQ"

    for table in _with_class(article, {"ltx_equation", "ltx_equationgroup"}):
        parent = table.getparent()
        if table.tag != "table" or parent is None:
            continue
        div = lxml.etree.Element("div")
        for row in table.iter("tr"):
            if tex := _equation_row(row):
                lxml.etree.SubElement(div, "p").text = hold(f"$${tex}$$")
        div.tail = table.tail
        parent.replace(table, div)
    for math in list(article.iter("math")):
        tex = _tex(math)
        delimiter = "$$" if math.get("display") == "block" else "$"
        remove(math, hold(f"{delimiter}{tex}{delimiter}") if tex else "")
    return held


def _move_labels(article: lxml.etree._Element, held: list[str]) -> None:
    """Item labels come out. Bullets, and the "1." numbers of plain numbered lists, go, as Markdown
    writes its own; a list labelled otherwise, like (a) or (i), becomes a bullet list with each label
    at the start of its item's first paragraph."""
    for items in list(article.iter("ul", "ol")):
        tagged = [
            (item, tags[0]) for item in items.iterfind("li") if (tags := _with_class(item, {"ltx_tag_item"}))
        ]
        labels = [_text(tag) for _, tag in tagged]  # math still as placeholders, restored with the rest
        shown = [PLACEHOLDER.sub(lambda match: held[int(match[1])], label) for label in labels]
        plain = all(plain_label(text, ordered=items.tag == "ol") for text in shown)
        for (item, tag), label, text in zip(tagged, labels, shown, strict=True):
            remove(tag)
            paragraph = next(iter(_with_class(item, {"ltx_p"})), None)
            if not plain and not plain_label(text, ordered=False) and paragraph is not None:
                paragraph.text = f"{label} {paragraph.text or ''}"
        if not plain:
            items.tag = "ul"


def _footnotes(article: lxml.etree._Element) -> list[str]:
    """Take every note out of the text; return the footnotes' contents as HTML, in order. Other
    notes, such as a \\footnotetext's classification codes or a \\footnotemark, go."""
    notes = []
    for note in _with_class(article, {"ltx_note"}):
        content = next(iter(_with_class(note, {"ltx_note_content"})), None)
        if "ltx_role_footnote" in classes(note) and content is not None and _text(content):
            notes.append(lxml.html.tostring(content, encoding="unicode", with_tail=False))
        remove(note)
    return notes


def _promote_header(table: lxml.etree._Element) -> None:
    """Make a tabular's first row with text its header, so the pipe table has no empty header row;
    empty rows before it (rules drawn as rows) go."""
    rows = table.findall("tr") + table.findall("tbody/tr")
    if table.find("thead") is not None:
        return
    while rows and not _text(rows[0]):
        remove(rows.pop(0))
    if not rows:
        return
    head = lxml.etree.Element("thead")
    table.insert(0, head)
    head.append(rows[0])
    for cell in rows[0].iterfind("td"):
        cell.tag = "th"


def _compact_row(line: str) -> str:
    """A pipe-table line without pandoc's alignment padding."""
    if not (line.startswith("|") and line.endswith("|")):
        return line
    if re.fullmatch(r"[|:\- ]+", line):
        return re.sub(r"-{3,}", "---", line.replace(" ", ""))
    return re.sub(r"\s*\|\s*", " | ", line).strip()  # \s also takes the no-break spaces in the padding
