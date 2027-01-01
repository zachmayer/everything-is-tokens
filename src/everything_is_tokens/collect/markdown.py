"""A page's HTML as Markdown, read as its author wrote it."""

import re
import unicodedata

import lxml.etree
import lxml.html
import pypandoc

# Plain CommonMark plus pipe tables, ~~struck~~ text and math. -smart keeps “typographic” punctuation as
# written; the rest stop pandoc's own markup ([x]{.class}, ::: divs, m^2^) in favor of plain text (m²).
MARKDOWN = "commonmark_x-smart-raw_html-attributes-bracketed_spans-fenced_divs-superscript-subscript"
NO_LANGUAGE = "nolanguage"  # the class fence_code gives a <pre> with no language, dropped after
# Spans pandoc writes literally: fenced code, inline code, display and inline math. In pandoc's
# output an unescaped $ always delimits math, since it escapes literal dollars; inside inline math a
# backslash escapes the next character, so $\$14$ and $10\%$ are one span each.
LITERAL = re.compile(
    r"^(`{3,}).*?^\1(?!`)|`[^`\n]+`|\$\$.*?\$\$|(?<!\\)\$(?:[^$\\\n]|\\[^\n])*\$", re.MULTILINE | re.DOTALL
)


def html_to_markdown(html: str) -> str:
    """CommonMark with pipe tables and $TeX$ math, unwrapped. A link to a web address keeps it
    ([text](https://...)), any other only its text; images, scripts, styles and navigation go. Remove a
    page's own boilerplate before calling this."""
    tree = lxml.html.fromstring(html)
    lxml.etree.strip_elements(tree, "img", "script", "style", "nav", "svg", "noscript", with_tail=False)
    for anchor in tree.iter("a"):
        if not web_link(anchor):
            anchor.tag = "unlinked"
        elif (address := anchor.get("href", "")).count("(") != address.count(")"):
            # left open, a parenthesis would end the link early or late
            anchor.set("href", address.replace("(", "%28").replace(")", "%29"))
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


def web_link(anchor: lxml.html.HtmlElement) -> bool:
    """Whether a link has text and leads to a web address, not to a place in its own page."""
    address = anchor.get("href") or ""
    return address.startswith(("https://", "http://")) and bool(anchor.text_content().strip())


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
