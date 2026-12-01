import lxml.etree

from everything_is_tokens.collect import jats

ARTICLE = """<article><body><sec><title>Methods</title><p>We surveyed.</p>
<sec><title>Ethics statement</title><p>The board approved the study.</p></sec>
<list list-type="simple"><list-item><label>(a)</label><p>First.</p></list-item></list></sec>
<sec sec-type="COI-statement"><title>Conflict of interest</title><p>None.</p></sec></body>
<back><bio><p>Jane Doe is a professor.</p></bio></back></article>"""

MATH = """<article xmlns:mml="http://www.w3.org/1998/Math/MathML"><body><p>Let <inline-formula><mml:math>
<mml:mi mathvariant="bold">&#x3B4;</mml:mi><mml:mspace width="1em"/><mml:msub><mml:mi>&#x3BC;</mml:mi>
<mml:mi mathvariant="italic">TT</mml:mi></mml:msub></mml:math></inline-formula> hold.</p></body></article>"""


TABLE = """<article><front><article-meta><abstract><title>ABSTRACT</title><p>We ask.</p>
<sec sec-type="kwd-group"><p><bold>Keywords:</bold> work</p></sec></abstract></article-meta></front>
<body><table-wrap><label>Table 1</label><caption><p>Sample</p></caption><table>{rows}
<tr><td>Others<xref rid="t1" ref-type="table-fn"><sup>a</sup></xref></td>
<td>5<xref rid="t2" ref-type="table-fn">b</xref></td></tr></table>
<table-wrap-foot><fn id="t1"><label>a</label><p>Chhetri, dalit.</p></fn>
<fn id="t2"><label>b</label><p>Basic.</p></fn><p>Source: authors.</p></table-wrap-foot>
</table-wrap></body></article>"""


def test_tables_keep_their_markers_and_labelled_notes_and_a_lone_row() -> None:
    notes = "\n\n^(a)Chhetri, dalit.\n\n^(b)Basic.\n\nSource: authors.\n"
    rows = "| Others^(a) | 5^(b) |"
    two = jats.markdown(lxml.etree.fromstring(TABLE.format(rows="<tr><td>Group</td><td>n</td></tr>")))
    assert two == (
        "## Abstract\n\nWe ask.\n\nTable 1. Sample\n\n"
        f"| Group      | n     |\n|------------|-------|\n{rows}{notes}"
    )
    one = jats.markdown(lxml.etree.fromstring(TABLE.format(rows="")))
    assert f"|            |       |\n|------------|-------|\n{rows}{notes}" in one


def test_markdown_keeps_a_methods_subsection_and_labels_and_drops_declarations() -> None:
    body = jats.markdown(lxml.etree.fromstring(ARTICLE))
    assert body == (
        "## Methods\n\nWe surveyed.\n\n"
        "### Ethics statement\n\nThe board approved the study.\n\n"
        "- (a) First.\n"
    )


def test_mathml_keeps_its_attributes() -> None:
    body = jats.markdown(lxml.etree.fromstring(MATH))
    assert body == "Let $\\mathbf{\\delta}\\quad\\mu_{\\mathit{TT}}$ hold.\n"
