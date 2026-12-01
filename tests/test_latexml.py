from everything_is_tokens.collect import latexml

LISTS = b"""<html><body><article class="ltx_document"><section class="ltx_section"><h2>1 Cases</h2>
<ul class="ltx_itemize"><li class="ltx_item">
<span class="ltx_tag ltx_tag_item"><math alttext="\\bullet"><mi>x</mi></math></span>
<div class="ltx_para"><p class="ltx_p">Dotted.</p></div></li></ul>
<ul class="ltx_itemize"><li class="ltx_item">
<span class="ltx_tag ltx_tag_item"><math alttext="(i)"><mi>i</mi></math></span>
<div class="ltx_para"><p class="ltx_p">Labelled.</p></div></li></ul>
<ol class="ltx_enumerate"><li class="ltx_item"><span class="ltx_tag ltx_tag_item">1.</span>
<div class="ltx_para"><p class="ltx_p">Counted.</p></div></li></ol>
</section></article></body></html>"""


def test_item_labels_keep_their_tex_and_bullets_go() -> None:
    body, _ = latexml.clean(LISTS)
    assert "- Dotted." in body
    assert "- $(i)$ Labelled." in body  # once: not the label's MathML text and then its TeX
    assert "1.  Counted." in body
