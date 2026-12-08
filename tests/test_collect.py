import io
import urllib.error
from dataclasses import replace
from datetime import UTC, datetime
from email.message import Message
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.collect import (
    Item,
    check,
    html_to_markdown,
    month_bounds,
    normalize,
    render,
    transient,
    unescape,
)
from everything_is_tokens.inputs import split_front_matter


def item(body: str, published: datetime = datetime(2026, 11, 15, tzinfo=UTC)) -> Item:
    return Item(
        domain="commentary",
        source="substack",
        url="https://thezvi.substack.com/p/example",
        published=published,
        license="https://thezvi.substack.com/about",
        title="Example",
        body=body,
        authors=("Zvi Mowshowitz",),
    )


def test_month_bounds_roll_over_the_year() -> None:
    assert month_bounds("2026-12") == (datetime(2026, 12, 1, tzinfo=UTC), datetime(2027, 1, 1, tzinfo=UTC))


def test_normalize_collapses_blank_lines_and_trailing_space() -> None:
    assert normalize("a  \r\n\n\n\nb\n") == "a\n\nb"


def test_a_rendered_document_names_its_source_then_is_scored_from_the_title() -> None:
    front, text = split_front_matter(render(item("Body text.")))
    assert front == {
        "url": "https://thezvi.substack.com/p/example",
        "published": "2026-11-15T00:00:00+00:00",
        "source": "substack",
        "domain": "commentary",
        "license": "https://thezvi.substack.com/about",
        "authors": "Zvi Mowshowitz",
    }
    assert text == "# Example\n\nBody text.\n"


def test_check_rejects_other_months_short_bodies_and_images() -> None:
    long = "word " * 1000
    assert check(item(long), "2026-11") is None
    assert "outside 2026-11" in str(check(item(long, datetime(2026, 10, 31, 23, tzinfo=UTC)), "2026-11"))
    assert "bytes" in str(check(item("short"), "2026-11"))
    assert "image" in str(check(item(long + "![x](y.png)"), "2026-11"))
    assert check(item(long + "\n```rust\nlet v = vec![1];\n```"), "2026-11") is None
    assert check(item(long + " for $1<p$ and $$[\\![x]\\!]$$"), "2026-11") is None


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


def test_only_transient_errors_are_retried() -> None:
    errors = {
        code: urllib.error.HTTPError("https://example.com", code, "", Message(), None)
        for code in (503, 429, 404)
    }
    try:
        assert transient(errors[503])
        assert transient(errors[429])
        assert not transient(errors[404])
    finally:
        for error in errors.values():
            error.close()
    assert transient(TimeoutError())
    assert not transient(ValueError("https only"))


def test_cached_get_fetches_each_page_once_and_keeps_404s(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fetched: list[str] = []
    errors: list[urllib.error.HTTPError] = []

    def fake_get(url: str) -> bytes:
        fetched.append(url)
        if url.endswith("gone"):
            errors.append(urllib.error.HTTPError(url, 404, "Not Found", Message(), io.BytesIO()))
            raise errors[-1]
        return b"page"

    monkeypatch.setattr(collect, "CACHE", tmp_path)
    monkeypatch.setattr(collect, "http_get", fake_get)
    try:
        for _ in range(2):
            assert collect.cached_get("https://example.org/a", "src") == b"page"
            assert collect.cached_get("https://example.org/gone", "src", missing_ok=True) == b""
        assert fetched == ["https://example.org/a", "https://example.org/gone"]
        with pytest.raises(urllib.error.HTTPError):
            collect.cached_get("https://example.org/also-gone", "src")
        assert not (tmp_path / "src" / collect.url_hash("https://example.org/also-gone")).exists()
    finally:
        for error in errors:
            error.close()


def test_math_keeps_its_tex_escapes() -> None:
    prose = r"From $\$14$ to $\$4$, a $10\%$ tax on \$5 \[1\]."
    display = r"$$a = \$b \cdot 10\%$$"
    assert (
        unescape(f"{prose}\n\n{display}")
        == r"From $\$14$ to $\$4$, a $10\%$ tax on $5 [1]." + f"\n\n{display}"
    )
    html = r"<p>From $\$14$ to $\$4$, a $10\%$ tax.</p><p>$$a = \$b \cdot 10\%$$</p>"
    assert html_to_markdown(html) == r"From $\$14$ to $\$4$, a $10\%$ tax." + f"\n\n{display}\n"


def test_html_to_markdown_puts_nothing_between_two_lists() -> None:
    assert normalize(html_to_markdown("<ul><li>a</li></ul><ul><li>b</li></ul>")) == "- a\n\n- b"


def test_a_rate_limited_server_is_given_the_wait_it_asks_for() -> None:
    limited = urllib.error.HTTPError("https://example.org", 429, "Too Many Requests", Message(), None)
    limited.headers["Retry-After"] = "90"
    assert collect.retry_after(limited) == 90  # noqa: PLR2004 -- the header's value
    assert collect.retry_after(urllib.error.HTTPError("https://example.org", 503, "x", Message(), None)) == 0
    assert collect.retry_after(None) == 0


def test_check_rejects_a_document_that_repeats_itself() -> None:
    paragraph = "A paragraph long enough to count as one that repeats. " * 5
    unique = "\n\n".join(f"Paragraph {i}: {paragraph}" for i in range(20))
    assert check(item(unique), "2026-11") is None
    doubled = item(f"{unique}\n\n{unique}")
    assert check(doubled, "2026-11") == "over 25% of its text repeats an earlier paragraph verbatim"


class FakeSource:
    """find() lists two URLs; fetch() makes a document of one and refuses the other."""

    @staticmethod
    def find(_month: str, _limit: int) -> list[str]:
        return ["https://thezvi.substack.com/p/example", "https://thezvi.substack.com/p/gone"]

    @staticmethod
    def fetch(url: str) -> Item | str:
        return item("word " * 1000) if url.endswith("example") else "gone"


def test_find_lists_documents_and_collect_writes_each_one_listed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(collect, "MANIFEST", tmp_path / "documents.csv")
    monkeypatch.setattr(collect, "DOCUMENTS", tmp_path / "documents")
    monkeypatch.setattr(collect, "source", lambda _name: FakeSource)
    collect.write_manifest([collect.Listing("news", "news", "https://example.org/a", "news_news_a.md")])

    collect.find("2026-11", ["substack"], 50)
    listed = collect.read_manifest()
    file = f"commentary_substack_{collect.url_hash('https://thezvi.substack.com/p/example')[:12]}.md"
    assert listed == [
        collect.Listing("commentary", "substack", "https://thezvi.substack.com/p/example", file),
        collect.Listing("news", "news", "https://example.org/a", "news_news_a.md"),  # another source's row
    ]

    collect.write_manifest([replace(listed[0], domain="multilingual")])  # the list decides the domain
    collect.fetch("2026-11", ["substack"])
    written = (tmp_path / "documents" / file).read_text(encoding="utf-8")
    assert "\ndomain: multilingual\n" in written
    assert split_front_matter(written)[1].startswith("# Example\n")
    (tmp_path / "documents" / file).write_text("kept", encoding="utf-8")
    collect.fetch("2026-11", ["substack"])  # a rerun leaves a written document alone
    assert (tmp_path / "documents" / file).read_text(encoding="utf-8") == "kept"
