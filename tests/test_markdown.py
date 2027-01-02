from everything_is_tokens.collect.markdown import html_to_markdown, normalize, unescape


def test_normalize_collapses_blank_lines_and_trailing_space() -> None:
    assert normalize("a  \r\n\n\n\nb\n") == "a\n\nb"


def test_html_to_markdown_keeps_math_and_drops_wrapping() -> None:
    html = (
        '<div><h2>Intro</h2><p>Let $x^2$ be a <a href="#s1">long</a> sentence that would otherwise wrap.'
        '<img src="f.png"></p></div>'
    )
    markdown = html_to_markdown(html)
    assert markdown.strip() == "## Intro\n\nLet $x^2$ be a long sentence that would otherwise wrap."


def test_html_to_markdown_keeps_a_links_web_address() -> None:
    html = (
        '<p>See <a href="https://example.com/a_b?x=1">the <strong>post</strong></a>, <a href="#s1">below</a>'
        ' and <a href="https://example.com/i.png"><img src="i.png"></a>.</p>'
    )
    assert html_to_markdown(html).strip() == "See [the **post**](https://example.com/a_b?x=1), below and ."


def test_html_to_markdown_keeps_punctuation_as_written() -> None:
    html = (
        "<p>It costs $5 and $10 \u2013 “quoted” … a*b [1] #tag &lt;x&gt; and $x_1^{*}$.</p>"
        "<pre><code>s = '\\\\*'</code></pre>"
    )
    markdown = html_to_markdown(html)
    assert "It costs $5 and $10 \u2013 “quoted” … a*b [1] #tag <x> and $x_1^{*}$." in markdown
    assert "s = '\\\\*'" in markdown


def test_html_to_markdown_fences_every_code_block() -> None:
    markdown = html_to_markdown(
        '<pre>x = "a*b"\n  y</pre><pre><code class="language-python">z</code></pre>'
        "<ul><li>a<ul><li>b<ul><li>c [1]</li></ul></li></ul></li></ul>"
    )
    assert '```\nx = "a*b"\n  y\n```' in markdown
    assert "``` python\nz\n```" in markdown
    assert "    - c [1]" in markdown


def test_html_to_markdown_writes_plain_text_for_inline_markup() -> None:
    markdown = html_to_markdown('<p>5 m<sup>2</sup> of <abbr title="x">NASA</abbr> <small>land</small></p>')
    assert markdown.strip() == "5 m\u00b2 of NASA land"


def test_html_to_markdown_puts_nothing_between_two_lists() -> None:
    assert normalize(html_to_markdown("<ul><li>a</li></ul><ul><li>b</li></ul>")) == "- a\n\n- b"


def test_math_keeps_its_tex_escapes() -> None:
    prose = r"From $\$14$ to $\$4$, a $10\%$ tax on \$5 \[1\]."
    display = r"$$a = \$b \cdot 10\%$$"
    assert (
        unescape(f"{prose}\n\n{display}")
        == r"From $\$14$ to $\$4$, a $10\%$ tax on $5 [1]." + f"\n\n{display}"
    )
    html = r"<p>From $\$14$ to $\$4$, a $10\%$ tax.</p><p>$$a = \$b \cdot 10\%$$</p>"
    assert html_to_markdown(html) == r"From $\$14$ to $\$4$, a $10\%$ tax." + f"\n\n{display}\n"


def test_struck_text_stays_struck() -> None:
    assert html_to_markdown("<p>Promised <s>Flying</s> Cars</p>").strip() == "Promised ~~Flying~~ Cars"


def test_a_parenthesis_left_open_in_an_address_is_encoded() -> None:
    linked = '<p><a href="https://a.io/b(c">x</a> <a href="https://a.io/b_(c)">y</a></p>'
    assert html_to_markdown(linked).strip() == "[x](https://a.io/b%28c) [y](https://a.io/b_(c))"
