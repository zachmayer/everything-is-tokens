"""JATS XML (PMC and Europe PMC full text) as Markdown: the abstract, the body's sections, the
appendices and the acknowledgements, in reading order, with math as its LaTeX, tables as pipe tables
followed by their footnotes, figure and table captions as paragraphs, and the article's footnotes
gathered into a closing Notes section. References, the journal's declarations (funding, competing
interests, contributions, data availability, ethics), keywords, author biographies, images and
supplementary files go."""

import copy
import re

import lxml.etree

from everything_is_tokens.collect import cc_license, pandoc, plain_label, remove, text_of

MML = "{http://www.w3.org/1998/Math/MathML}"
XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
ALI_LICENSE = "{http://www.niso.org/schemas/ali/1.0/}license_ref"
MAIN_ABSTRACT = {None, "", "abstract"}  # abstract-type of the abstract proper, not highlights or a graphic
DECLARATION_TYPES = {
    "ref-list", "associated-data", "fn-group", "glossary", "supplementary-material",
    "supplementary-materials", "supplementary-information", "COI-statement", "data-availability",
    "data-availability-statement", "ethics-statement", "author-contributions", "funding-information",
    "display-objects",
}  # fmt: skip
# Titles of the journal's declarations and back matter, the reference list and the authors' biographies:
# these go, unlike acknowledgements and appendices.
DECLARATION_TITLES = re.compile(
    r"references?|bibliography|literature cited|funding.*|financial (support|disclosure).*"
    r"|authors?['\u2019]? contributions?.*|contributions|credit author.*|competing interests?.*"
    r"|conflicts? of interests?.*|declarations?.*|disclosures?.*|ethic.*|(informed )?consent.*"
    r"|(data|code|materials?)( and (data|code|materials?))? availability.*|availability of .*"
    r"|supporting information|supplementa.*|associated data|abbreviations|publisher['\u2019]?s note"
    r"|generative ai.*|use of (generative )?ai.*|ai (use|statement).*|footnotes|notes|peer review.*"
    r"|additional information|author information|reporting summary|open access|patient perspective"
    r"|open (science|practices).*|pre-?registration.*|transparency.*|trial registration.*"
    r"|rights and permissions|about this article|change history|inline recommendations"
    r"|biograph(y|ies)|about the authors?|notes on contributors",
    re.IGNORECASE,
)
KEYWORDS = re.compile(r"(key ?words|jel)\b", re.IGNORECASE)  # an abstract's closing metadata
UNWRAP = (
    "xref", "ext-link", "uri", "named-content", "styled-content", "email", "abbrev", "target",
    "inline-supplementary-material", "related-article", "sc", "monospace", "underline", "roman",
    "sans-serif", "overline", "chem-struct", "def-head", "term-head",
)  # fmt: skip
DROP = (
    "ref-list", "fn-group", "fn", "supplementary-material", "graphic", "inline-graphic", "media",
    "alt-text", "long-desc", "object-id", "permissions", "attrib", "kwd-group",
)  # fmt: skip


def title_of(root: lxml.etree._Element) -> str:
    title = root.find(".//article-meta/title-group/article-title")
    return text_of(title) if title is not None else ""


def license_of(root: lxml.etree._Element) -> str | None:
    """The SPDX id of the article's CC BY, CC BY-SA or CC0 license, or None for none or several."""
    links = [text_of(ref) for ref in root.iter(ALI_LICENSE)]
    for license_ in root.iterfind(".//article-meta/permissions/license"):
        links += [
            license_.get(XLINK_HREF) or "",
            *(link.get(XLINK_HREF) or "" for link in license_.iter("ext-link")),
        ]
    found = {cc_license(link) for link in links} - {""}
    return found.pop() if len(found) == 1 else None


def declaration(element: lxml.etree._Element) -> bool:
    """A reference list, footnote group or glossary, or a top-level section of the journal's
    declarations, by its sec-type or its title."""
    if element.tag in {"ref-list", "fn-group", "glossary", "notes", "def-list", "bio"}:
        return True
    title = element.find("title")
    name = text_of(title).rstrip(" .:") if title is not None else ""
    return element.get("sec-type") in DECLARATION_TYPES or bool(name and DECLARATION_TITLES.fullmatch(name))


def markdown(root: lxml.etree._Element) -> str:
    """The article's Markdown, as the module docstring describes."""
    article = lxml.etree.Element("article")
    body = lxml.etree.SubElement(article, "body")
    abstract = next(
        (a for a in root.iterfind("front/article-meta/abstract") if a.get("abstract-type") in MAIN_ABSTRACT),
        None,
    )
    if abstract is not None:
        section = lxml.etree.SubElement(body, "sec")
        lxml.etree.SubElement(section, "title").text = "Abstract"
        section.extend(
            copy.deepcopy(child) for child in abstract if child.tag != "title" and not keywords(child)
        )
    parts = [*root.iterfind("body/*"), *root.iterfind("back/*"), *root.iterfind("back/app-group/app")]
    body.extend(copy.deepcopy(part) for part in parts if part.tag != "app-group" and not declaration(part))
    for section in list(body.iter("sec")):  # nested, only those tagged as declarations: a methods
        parent = section.getparent()  # subsection on ethics approval is the authors' own text
        if parent is not None and section.get("sec-type") in DECLARATION_TYPES:
            parent.remove(section)
    if (notes := footnotes(root)) is not None:
        body.append(notes)
    clean(article)
    converted = pandoc(lxml.etree.tostring(article, encoding="unicode"), "jats", "--shift-heading-level-by=1")
    return display_math_apart(converted)


def keywords(element: lxml.etree._Element) -> bool:
    return element.tag in {"p", "sec", "kwd-group"} and bool(KEYWORDS.match(text_of(element)))


def footnotes(root: lxml.etree._Element) -> lxml.etree._Element | None:
    """A "Notes" section of the article's numbered footnotes (not those of tables or of the author
    list), or None if it has none."""
    outside = {"table-wrap", "table-wrap-foot", "author-notes"}
    found = [
        fn
        for fn in root.iter("fn")
        if fn.find("label") is not None
        and text_of(fn)
        and not any(a.tag in outside for a in fn.iterancestors())
    ]
    if not found:
        return None
    section = lxml.etree.Element("sec")
    lxml.etree.SubElement(section, "title").text = "Notes"
    listing = lxml.etree.SubElement(section, "list", {"list-type": "order"})
    for fn in found:
        lxml.etree.SubElement(listing, "list-item").extend(copy.deepcopy(p) for p in fn.iterfind("p"))
    return section


def clean(article: lxml.etree._Element) -> None:
    lxml.etree.strip_elements(article, lxml.etree.ProcessingInstruction, lxml.etree.Comment, with_tail=False)
    for ack in list(article.iter("ack")):  # pandoc nests an ack a level down; as a section it's a peer
        ack.tag = "sec"
        if ack.find("title") is None:
            lxml.etree.SubElement(ack, "title").text = "Acknowledgements"
            ack.insert(0, ack[-1])
    replace_formulas(article)
    replace_floats(article)
    move_labels(article)
    drop_footnote_markers(article)
    lxml.etree.strip_elements(article, *DROP, with_tail=False)
    lxml.etree.strip_tags(article, *UNWRAP)
    for element in article.iter():  # MathML keeps its attributes: mathvariant, a space's width
        if element.tag != "tex-math" and not str(element.tag).startswith(MML):
            for name in list(element.attrib):
                if name not in {"list-type", "content-type", "sec-type"}:
                    del element.attrib[name]


def tex_of(formula: lxml.etree._Element) -> str | None:
    """A formula's TeX: its tex-math (unwrapped from any LaTeX document) or its MathML alttext."""
    tex = formula.find(".//tex-math")
    if tex is not None:
        source = "".join(str(text) for text in tex.itertext())
        body = re.search(r"\\begin\{document\}(.*)\\end\{document\}", source, re.DOTALL)
        source = body.group(1) if body else source
        source = source.strip().strip("$").strip()
        source = re.sub(r"^\\\[(.*)\\\]$", r"\1", source, flags=re.DOTALL).strip()
        return " ".join(source.split()) or None
    math = formula.find(f".//{MML}math")
    if math is not None and math.get("alttext"):
        return " ".join(math.get("alttext", "").split())
    return None


def replace_formulas(tree: lxml.etree._Element) -> None:
    """Each formula becomes a bare tex-math element that pandoc renders as $...$ or $$...$$;
    a MathML-only formula is left for pandoc to convert. Equation numbers go."""
    for formula in list(tree.iter("inline-formula", "disp-formula")):
        tex = tex_of(formula)
        if tex is None:
            for child in list(formula):
                if child.tag not in {f"{MML}math", "alternatives"}:
                    formula.remove(child)
            continue
        tail = formula.tail
        formula.clear()
        formula.tail = tail
        lxml.etree.SubElement(formula, "tex-math").text = tex


def caption_paragraph(element: lxml.etree._Element) -> lxml.etree._Element | None:
    """A figure's or table's label and caption as one paragraph ("Figure 1. A CT scan."), inline
    markup kept, or None if it has neither."""
    label = " ".join(text_of(part) for part in element.iterfind("label"))
    parts = [part for part in element.iterfind("caption/*") if part.tag in {"title", "p"} and text_of(part)]
    if not label and not parts:
        return None
    paragraph = paragraph_of(parts)
    if label:
        lead = label if label.endswith((".", ":")) or not parts else f"{label}."
        paragraph.text = f"{lead} {paragraph.text or ''}" if parts else lead
    return paragraph


def paragraph_of(parts: list[lxml.etree._Element]) -> lxml.etree._Element:
    """One paragraph holding the inline content of each part, space separated."""
    paragraph = lxml.etree.Element("p")
    for part in parts:
        joint = " " if paragraph.text or len(paragraph) else ""
        if len(paragraph):
            paragraph[-1].tail = (paragraph[-1].tail or "") + joint + (part.text or "")
        else:
            paragraph.text = (paragraph.text or "") + joint + (part.text or "")
        paragraph.extend(list(part))
    return paragraph


def replace_floats(tree: lxml.etree._Element) -> None:
    """Figures become their caption; tables become caption, table, then the table's footnotes, a
    paragraph each. A float inside a paragraph moves to just after the paragraph."""
    for element in list(tree.iter("fig", "table-wrap")):
        parent = element.getparent()
        if parent is None:
            continue
        caption = caption_paragraph(element)
        replacement = [] if caption is None else [caption]
        if element.tag == "table-wrap":
            replacement += [bodied(table) for table in list(element.iter("table")) if table.findall(".//tr")]
            replacement += table_notes(element)
        index = parent.index(element)
        remove(element)
        for new in reversed(replacement):
            if parent.tag == "p":
                parent.addnext(new)
            else:
                parent.insert(index, new)


def table_notes(table_wrap: lxml.etree._Element) -> list[lxml.etree._Element]:
    """The paragraphs of a table's footnotes, each led by its label as a superscript, as the
    table's markers are."""
    for fn in table_wrap.iterfind("table-wrap-foot//fn"):
        label, paragraph = fn.find("label"), fn.find("p")
        if label is not None and paragraph is not None and text_of(label):
            marker = lxml.etree.Element("sup")
            marker.text, marker.tail, paragraph.text = text_of(label), paragraph.text, None
            paragraph.insert(0, marker)
    return [p for p in table_wrap.iterfind("table-wrap-foot//p") if text_of(p)]


def bodied(table: lxml.etree._Element) -> lxml.etree._Element:
    """The table as pandoc's JATS reader needs it:
    - rows in a tbody;
    - a merged cell's span filled with empty cells, as the reader ignores spans and would shift the
      cells after one;
    - every row as wide as the widest, as the reader cuts a table to its first body row's width;
    - a header row (the first row, if the table has none), as the reader would write an empty one."""
    if loose := table.findall("tr"):
        lxml.etree.SubElement(table, "tbody").extend(loose)
    rows = table.findall(".//tr")
    covered: dict[int, int] = {}  # column: rows still covered by a cell above that spans down
    for row in rows:
        column = 0
        for cell in list(row):
            while covered.get(column):
                cell.addprevious(lxml.etree.Element("td"))
                covered[column] -= 1
                column += 1
            width = span(cell, "colspan")
            for _ in range(width - 1):
                cell.addnext(lxml.etree.Element("td"))
            covered.update(dict.fromkeys(range(column, column + width), span(cell, "rowspan") - 1))
            column += width
        for rest in range(column, max(covered, default=-1) + 1):
            row.append(lxml.etree.Element("td"))
            covered[rest] = max(0, covered.get(rest, 0) - 1)
    width = max(len(row) for row in rows)
    for row in rows:
        row.extend(lxml.etree.Element("td") for _ in range(width - len(row)))
    if table.find("thead") is None and len(rows) > 1:  # a lone row stays in the body, or nothing shows
        table.insert(0, lxml.etree.Element("thead"))
        table[0].append(rows[0])
    return table


def span(cell: lxml.etree._Element, name: str) -> int:
    """How many columns or rows (rowspan, colspan) a table cell takes."""
    value = (cell.get(name) or "1").strip()
    return int(value) if value.isdigit() and int(value) > 0 else 1


def move_labels(tree: lxml.etree._Element) -> None:
    """List-item labels come out: pandoc ignores them and numbers or bullets the list itself, which
    is right for a bullet or a plain number. A list labelled otherwise, like (a) or (i), becomes a
    bullet list with each label at the start of its item. Section and appendix numbers go too."""
    for items in tree.iter("list"):
        labelled = [
            (item, label) for item in items.iterfind("list-item") if (label := item.find("label")) is not None
        ]
        texts = [text_of(label) for _, label in labelled]
        ordered = items.get("list-type") == "order"
        plain = all(plain_label(text, ordered=ordered) for text in texts)
        for (item, label), text in zip(labelled, texts, strict=True):
            remove(label)
            paragraph = item.find("p")
            if not plain and not plain_label(text, ordered=False) and paragraph is not None:
                paragraph.text = f"{text} {paragraph.text or ''}"
        if not plain:
            items.set("list-type", "bullet")
    for label in list(tree.iter("label")):
        parent = label.getparent()
        if parent is not None and parent.tag in {"sec", "app"}:
            parent.remove(label)


def drop_footnote_markers(article: lxml.etree._Element) -> None:
    """Remove footnote cross-references, and any superscript they leave empty: the notes close the
    article. A table's markers stay, as superscripts beside the table's notes."""
    for xref in list(article.iter("xref")):
        parent = xref.getparent()
        unraised = xref.find("sup") is None and parent is not None and parent.tag != "sup"
        if xref.get("ref-type") == "fn":
            remove(xref)
            if parent is not None and parent.tag == "sup" and not text_of(parent):
                remove(parent)
        elif xref.get("ref-type") == "table-fn" and unraised:
            xref.tag = "sup"


def display_math_apart(markdown: str) -> str:
    """Display math on lines of its own: pandoc writes a formula inside a paragraph in place."""
    return re.sub(r"[ \t]*((?<!\\)\$\$.+?(?<!\\)\$\$)[ \t]*", r"\n\n\1\n\n", markdown, flags=re.DOTALL)
