import json
from datetime import UTC, datetime

import pytest

from everything_is_tokens.collect import ai_declared, cc_license
from everything_is_tokens.collect.sources import arxiv, social
from everything_is_tokens.collect.sources.social import (
    document,
    fetch,
    parse_arxiv,
    parse_hssc,
    parse_jats,
    plos_discipline,
)

JATS = """<article xmlns:xlink="http://www.w3.org/1999/xlink" article-type="research-article">
<front><article-meta>
<title-group><article-title>Trust in <italic>local</italic> courts</article-title></title-group>
<contrib-group><contrib><name><surname>Doe</surname></name></contrib></contrib-group>
<permissions><license xlink:href="https://creativecommons.org/licenses/by/4.0/"><license-p>CC BY</license-p>
</license></permissions>
<abstract><sec><title>Background</title><p>Courts matter.</p></sec></abstract>
<abstract abstract-type="graphical"><p>Graphical summary.</p></abstract>
</article-meta></front>
<body>
<sec><title>Introduction</title><p>People trust courts<xref ref-type="fn" rid="fn1"><sup>1</sup></xref> often
(<xref ref-type="bibr" rid="r1">Roe, 2020</xref>).</p>
<table-wrap><label>Table 1</label><caption><p>Survey waves.</p></caption>
<table><thead><tr><th>Wave</th><th>N</th></tr></thead><tbody><tr><td>1</td><td>300</td></tr></tbody></table>
<table-wrap-foot><p>N is respondents.</p></table-wrap-foot></table-wrap>
<fig><label>Figure 1</label><caption><p>Trust by year.</p></caption><graphic xlink:href="f1.gif"/></fig>
<p>Where <inline-formula><mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML"><mml:mi>x</mml:mi></mml:math>
</inline-formula> is trust.</p></sec>
<sec><title>Funding Statement</title><p>Grant 12.</p></sec>
<sec sec-type="fn-group"><fn-group><fn id="fn1"><label>1</label><p>Trust here means stated confidence in
judges.</p></fn></fn-group></sec>
<sec><title>Generative AI statement</title><p>The author(s) declared that Generative AI was not used in the
creation of this manuscript.</p></sec>
<sec sec-type="ref-list"><title>References</title><ref-list><ref id="r1"><mixed-citation>Roe 2020.
</mixed-citation></ref></ref-list></sec>
</body></article>"""

HSSC = """<html><head>
<meta name="dc.title" content="Retribution and revenge"/>
<meta name="citation_article_type" content="Article"/>
<meta name="dc.subject" content="Literature"/><meta name="dc.subject" content="Philosophy"/>
<script>{"articleInPress":"false"}</script></head><body><div class="c-article-body">
<section data-title="Abstract"><div class="c-article-section__content"><p>Revenge is old.</p></div></section>
<section data-title="Inline Recommendations"><div class="c-article-section__content"><p>Read more</p>
</div></section>
<section data-title="Introduction"><div class="c-article-section__content"><p>Revenge
<sup><a data-track-action="footnote anchor" href="#Fn1">1</a></sup> is a duty when
<span class="mathjax-tex">\\(x&gt;1\\)</span>.</p>
<figure><figcaption><b>Fig. 1: Spectrum.</b></figcaption><div class="c-article-section__figure-link">
<a>Full size image</a></div></figure></div></section>
<section data-title="Notes"><div class="c-article-section__content"><ol><li><p>Kant thought revenge was
never a duty at all.</p></li></ol></div></section>
<section data-title="References"><div class="c-article-section__content"><p>Kant 1797.</p></div></section>
<section data-title="Rights and permissions"><div class="c-article-section__content">
<a rel="license" href="https://creativecommons.org/licenses/by/4.0/">CC BY</a></div></section>
</div></body></html>"""


def test_parse_jats_keeps_abstract_body_tables_and_notes() -> None:
    parsed = parse_jats(JATS.encode())
    assert not isinstance(parsed, str)
    title, body, license_ = parsed
    assert title == "Trust in local courts"
    assert license_ == "CC-BY-4.0"
    assert body.startswith("## Abstract\n\n### Background\n\nCourts matter.")
    assert "Graphical summary" not in body
    assert "## Introduction" in body
    assert "People trust courts often (Roe, 2020)." in body
    assert "Table 1. Survey waves." in body
    assert "| Wave | N" in body
    assert "N is respondents." in body
    assert "Figure 1. Trust by year." in body
    assert "$x$" in body
    assert body.rstrip().endswith("## Notes\n\n1.  Trust here means stated confidence in judges.")
    for dropped in ("Doe", "Grant 12", "Roe 2020.", "Generative", "f1.gif", "!["):
        assert dropped not in body


def test_parse_jats_skips_declared_ai_use() -> None:
    declared = JATS.replace("was not used in the", "was used in the")
    assert parse_jats(declared.encode()) == "declares generative-AI use"


def test_parse_jats_passes_a_study_of_generative_ai() -> None:
    """Passages of a November article that studies generative AI (10.3389/fpsyg.2026.1971021)."""
    study = JATS.replace(
        "<p>People trust courts",
        "<p>Generative artificial intelligence (GenAI) is increasingly used in art and design education, but"
        " it remains unclear whether text-based and image-generative configurations offer different"
        " advantages across creative phases or whether sequencing them improves final outcomes.</p>"
        "<p>People trust courts",
    ).replace(
        "creation of this manuscript.</p>",
        "creation of this manuscript.</p><p>Any alternative text (alt text) provided alongside figures in"
        " this article has been generated by Frontiers with the support of artificial intelligence and"
        " reasonable efforts have been made to ensure accuracy, including review by the authors wherever"
        " possible. If you identify any issues, please contact us.</p>",
    )
    assert not isinstance(parse_jats(study.encode()), str)


def test_parse_jats_needs_an_open_license() -> None:
    closed = JATS.replace("licenses/by/4.0", "licenses/by-nc-nd/4.0")
    assert parse_jats(closed.encode()) == "no CC BY, CC BY-SA or CC0 license in the XML"


def test_parse_hssc() -> None:
    parsed, discipline = parse_hssc(HSSC.encode())
    assert not isinstance(parsed, str)
    title, body, license_ = parsed
    assert (title, license_, discipline) == ("Retribution and revenge", "CC-BY-4.0", "philosophy")
    assert body.startswith("## Abstract\n\nRevenge is old.\n\n## Introduction")
    assert "Revenge is a duty when $x>1$." in body
    assert "Fig. 1: Spectrum." in body
    assert body.rstrip().endswith("## Notes\n\n1.  Kant thought revenge was never a duty at all.")
    for dropped in ("Read more", "Full size image", "Kant 1797", "CC BY", "Rights"):
        assert dropped not in body


def test_parse_hssc_drops_the_link_under_a_linked_table() -> None:
    table = (
        '<div class="c-article-table" data-test="inline-table"><figure><figcaption><b>Table 1 Revenge by era.'
        '</b></figcaption><div class="u-hide-print"><a data-test="table-link" href="/articles/x/tables/1">'
        "<span>Full size table</span></a></div></figure></div>"
    )
    page = HSSC.replace("</figure></div></section>", f"</figure>{table}</div></section>")
    parsed, _ = parse_hssc(page.encode())
    assert not isinstance(parsed, str)
    _, body, _ = parsed
    assert "\n\nTable 1 Revenge by era.\n\n" in body
    assert "Full size table" not in body


def test_parse_hssc_skips_previews() -> None:
    preview = HSSC.replace('"articleInPress":"false"', '"articleInPress":"AcceleratedArticlePreview"')
    assert parse_hssc(preview.encode()) == ("Accelerated Article Preview: PDF only", "")


def test_plos_discipline() -> None:
    economics = [
        "/Social sciences/Economics/Labor economics",
        "/Social sciences/Economics/Labor economics/Employment",
        "/Social sciences/Sociology/Education/Schools",
        "/People and places/Population groupings/Professions",
        "/Biology and life sciences/Psychology",
    ]
    assert plos_discipline(economics) == "economics"
    assert plos_discipline(["/Social sciences/Sociology/Education/Schools"]) == "education"
    medicine = [
        "/Medicine and health sciences/Oncology",
        "/Biology and life sciences/Genetics",
        "/Medicine and health sciences/Surgery",
        *economics[:1],
    ]
    assert plos_discipline(medicine) == ""


def test_cc_license() -> None:
    assert cc_license("https://creativecommons.org/licenses/by-sa/4.0/") == "CC-BY-SA-4.0"
    assert cc_license("http://creativecommons.org/publicdomain/zero/1.0/") == "CC0-1.0"
    assert cc_license("https://creativecommons.org/licenses/by-nc/4.0/") == ""


def test_declared_ai_is_judged_sentence_by_sentence() -> None:
    assert ai_declared(["ChatGPT was used to edit the language."], [])
    assert not ai_declared(
        ["The author(s) declared that Generative AI was not used in the creation of this manuscript."], []
    )
    # a negation elsewhere no longer hides a disclosure
    assert ai_declared(
        ["Generative AI was not used for the analysis; ChatGPT was used to edit the text."], []
    )
    # an acknowledgement thanks people and institutes, not just tools
    assert not ai_declared(
        [], ["We thank Claude Dupont for his help and the Institute for Artificial Intelligence."]
    )
    assert ai_declared([], ["The authors used ChatGPT and Claude to support language proofing."])
    assert not ai_declared(["We thank the reviewers."], [])


ARXIV = """<html><body><article class="ltx_document">
<h1 class="ltx_title ltx_title_document">Wages and <em>weather</em></h1>
<div class="ltx_authors"><span class="ltx_personname">Ann Smith</span></div>
<div class="ltx_abstract"><h6 class="ltx_title ltx_title_abstract">Abstract</h6>
<p class="ltx_p">Heat cuts pay.</p></div>
<section class="ltx_section"><h2 class="ltx_title ltx_title_section">1 Model</h2>
<div class="ltx_para"><p class="ltx_p">Pay is <math alttext="w_{t}" display="inline"><mi>w</mi></math><span
class="ltx_note ltx_role_footnote"><sup class="ltx_note_mark">1</sup><span class="ltx_note_outer"><span
class="ltx_note_content"><sup class="ltx_note_mark">1</sup>Measured in dollars of the year 2020.</span>
</span></span>.</p>
<table class="ltx_equation"><tr><td><math alttext="\\displaystyle w=a+bT" display="block"><mi>w</mi>
</math></td><td class="ltx_eqn_eqno"><span class="ltx_tag">(1)</span></td></tr></table></div>
<figure class="ltx_table"><figcaption>Table 1: Means.</figcaption>
<table class="ltx_tabular"><tr><td>City</td><td>Wage</td></tr><tr><td>Oslo</td><td>30</td></tr>
</table></figure>
<figure class="ltx_figure"><img src="x1.png"/><figcaption>Figure 1: Heat.</figcaption></figure>
</section>
<section class="ltx_bibliography"><h2>References</h2><p>Jones 2001.</p></section>
</article></body></html>"""


def test_parse_arxiv() -> None:
    parsed = parse_arxiv(ARXIV.encode(), "CC-BY-4.0")
    assert not isinstance(parsed, str)
    title, body, license_ = parsed
    assert (title, license_) == ("", "CC-BY-4.0")  # the record's title stands
    assert body.startswith("## Abstract\n\nHeat cuts pay.\n\n## 1 Model")
    assert "Pay is $w_{t}$." in body
    assert "$$w=a+bT$$" in body
    assert "Table 1: Means.\n\n| City | Wage" in body
    assert "Figure 1: Heat." in body
    assert body.rstrip().endswith("## Notes\n\n1.  Measured in dollars of the year 2020.")
    for dropped in ("Ann Smith", "Jones 2001", "(1)", "x1.png"):
        assert dropped not in body


def test_parse_arxiv_skips_a_declaration_outside_the_acknowledgements() -> None:
    """The declaration closing a November paper (arXiv 2611.37691), a section of its own."""
    declaration = (
        '<section class="ltx_section"><h2 class="ltx_title ltx_title_section">Declaration of generative AI'
        ' and AI-assisted technologies in the manuscript preparation process</h2><div class="ltx_para">'
        '<p class="ltx_p">During the preparation of this work, the authors used ChatGPT and Claude to support'
        " data visualisation code and language proofing. The authors reviewed and edited the output as needed"
        " and take full responsibility for the content of the published article.</p></div></section>"
    )
    page = ARXIV.replace(
        '<section class="ltx_bibliography">', f'{declaration}<section class="ltx_bibliography">'
    )
    assert parse_arxiv(page.encode(), "CC-BY-4.0") == "declares generative-AI use"


def test_parse_arxiv_drops_the_thanks_note() -> None:
    thanks = (
        '<span class="ltx_pubnotes"><span class="ltx_pubnotes_content">'
        '<span class="ltx_pubnote ltx_role_thanks"><span class="ltx_note_name">Thanks: </span>'
        "We thank Bo Lee for comments.</span></span></span>"
    )
    parsed = parse_arxiv(
        ARXIV.replace("<em>weather</em></h1>", f"<em>weather</em>{thanks}</h1>").encode(), ""
    )
    assert not isinstance(parsed, str)
    title, body, _ = parsed
    assert title == ""  # the record's title stands
    assert "Bo Lee" not in body


# Single-article records, trimmed from the services' responses
EPMC_RECORD = json.dumps(
    {
        "resultList": {
            "result": [
                {
                    "pmcid": "PMC13778013",
                    "doi": "10.3389/fsoc.2026.1813455",
                    "title": "Trust in local courts.",
                    "authorList": {"author": [{"firstName": "Jane", "lastName": "Doe", "initials": "J"}]},
                    "journalInfo": {"journal": {"medlineAbbreviation": "Front Sociol"}},
                    "pubTypeList": {"pubType": ["research-article", "Journal Article"]},
                    "firstPublicationDate": "2026-11-04",
                }
            ]
        }
    }
).encode()
PLOS_ONE_RECORD = EPMC_RECORD.replace(b"Front Sociol", b"PLoS One").replace(
    b"10.3389/fsoc.2026.1813455", b"10.1371/journal.pone.0360919"
)
PLOS_SUBJECTS = b"""{"response": {"numFound": 1, "docs": [{"id": "10.1371/journal.pone.0360919",
"subject": ["/Social sciences/Economics/Labor economics", "/Biology and life sciences/Psychology"]}]}}"""
NO_RECORDS = b'{"hitCount": 0, "resultList": {"result": []}}'
CROSSREF_WORK = json.dumps(
    {
        "message": {
            "items": [
                {
                    "DOI": "10.1057/s41599-026-09687-3",
                    "title": ["Retribution and revenge"],
                    "license": [{"URL": "https://creativecommons.org/licenses/by/4.0"}],
                    "published-online": {"date-parts": [[2026, 11, 26]]},
                    "author": [{"given": "Li", "family": "Yao"}],
                }
            ]
        }
    }
).encode()
ARXIV_RECORD = b"""<?xml version="1.0" encoding="UTF-8"?>
<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"><GetRecord><record><metadata>
<arXivRaw xmlns="http://arxiv.org/OAI/arXivRaw/"><id>2611.05342</id><submitter>Ann Smith</submitter>
<version version="v1"><date>Tue, 03 Nov 2026 18:42:14 GMT</date><size>361kb</size></version>
<title>Wages, weather and work</title><authors>Ann Smith</authors><categories>econ.GN q-fin.EC</categories>
<license>http://creativecommons.org/licenses/by/4.0/</license></arXivRaw></metadata></record>
</GetRecord></OAI-PMH>"""
ARXIV_V1 = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2611.05342v1</id>
<title>Wages and
  weather</title><published>2026-11-03T18:42:14Z</published></entry></feed>"""


def serve(monkeypatch: pytest.MonkeyPatch, responses: dict[str, bytes]) -> None:
    """cached_get answers with the first response whose key is part of the URL."""

    def cached_get(url: str, *_: object, **__: object) -> bytes:
        return next(body for key, body in responses.items() if key in url)

    monkeypatch.setattr(social, "cached_get", cached_get)
    monkeypatch.setattr(arxiv, "cached_get", cached_get)  # arxiv.first_version gives arXiv titles


@pytest.mark.parametrize(
    ("url", "responses", "expected"),
    [
        (
            "https://doi.org/10.3389/fsoc.2026.1813455",
            {"/fullTextXML": JATS.encode(), "/search?": EPMC_RECORD},
            ("Trust in local courts", datetime(2026, 11, 4, tzinfo=UTC), "sociology"),
        ),
        (
            "https://doi.org/10.1371/journal.pone.0360919",
            {"/fullTextXML": JATS.encode(), "api.plos.org": PLOS_SUBJECTS, "/search?": PLOS_ONE_RECORD},
            ("Trust in local courts", datetime(2026, 11, 4, tzinfo=UTC), "economics"),
        ),
        (
            "https://doi.org/10.1057/s41599-026-09687-3",
            {"api.crossref.org": CROSSREF_WORK, "/search?": NO_RECORDS, "www.nature.com": HSSC.encode()},
            ("Retribution and revenge", datetime(2026, 11, 26, tzinfo=UTC), "philosophy"),
        ),
        (
            "https://arxiv.org/abs/2611.05342v1",
            {
                "export.arxiv.org": ARXIV_V1,
                "oaipmh.arxiv.org": ARXIV_RECORD,
                "arxiv.org/html/": ARXIV.encode(),
            },
            ("Wages and weather", datetime(2026, 11, 3, 18, 42, 14, tzinfo=UTC), "economics"),
        ),
    ],
)
def test_fetch_reads_the_articles_own_records(
    monkeypatch: pytest.MonkeyPatch, url: str, responses: dict[str, bytes], expected: tuple
) -> None:
    serve(monkeypatch, responses)
    parsed = document(url)
    assert not isinstance(parsed, str)
    item, discipline = parsed
    assert (item.title, item.published, discipline) == expected
    assert (item.url, item.license, item.domain, item.source) == (url, "CC-BY-4.0", "social", "social")
    assert fetch(url) == item


def test_fetch_says_why_not(monkeypatch: pytest.MonkeyPatch) -> None:
    preprinted = b'{"resultList": {"result": [{"doi": "10.1057/s41599-026-09687-3"}]}}'
    serve(monkeypatch, {"api.crossref.org": CROSSREF_WORK, "/search?": preprinted})
    assert fetch("https://doi.org/10.1057/s41599-026-09687-3") == "Europe PMC links it to a preprint"
    serve(monkeypatch, {"/search?": NO_RECORDS})
    assert fetch("https://doi.org/10.1038/s41586-026-00001-x") == (
        "Europe PMC has no open, CC-licensed full text of it in JOURNALS without a preprint"
    )
    assert fetch("https://example.org/article") == "not a DOI, Europe PMC article or arXiv abstract URL"


def test_a_section_about_ai_is_not_a_statement() -> None:
    assert social.STATEMENT.search("Generative AI statement")
    assert social.STATEMENT.search("Use of AI tools")
    assert not social.STATEMENT.search("Generative AI for mathematical problem posing")
