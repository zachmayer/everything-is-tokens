from datetime import UTC, datetime

import pytest

from everything_is_tokens.collect import Item, latexml
from everything_is_tokens.collect.sources import arxiv

OAI_PAGE = b"""<?xml version="1.0" encoding="UTF-8"?>
<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"><ListRecords>
<record><header><identifier>oai:arXiv.org:2611.00001</identifier></header><metadata>
<arXiv xmlns="http://arxiv.org/OAI/arXiv/"><id>2611.00001</id><created>2026-11-02</created>
<authors><author><keyname>Noether</keyname><forenames>Emmy</forenames></author></authors>
<title>Rings
  and  ideals</title><categories>math.RA math.AC</categories>
<license>http://creativecommons.org/licenses/by/4.0/</license></arXiv></metadata></record>
<record><header><identifier>oai:arXiv.org:2611.00002</identifier></header><metadata>
<arXiv xmlns="http://arxiv.org/OAI/arXiv/"><id>2611.00002</id><created>2026-11-02</created>
<authors><author><keyname>Doe</keyname></author></authors><title>Closed</title>
<categories>cs.LG</categories><license>http://arxiv.org/licenses/nonexclusive-distrib/1.0/</license>
</arXiv></metadata></record>
<record><header><identifier>oai:arXiv.org:1307.2827</identifier></header><metadata>
<arXiv xmlns="http://arxiv.org/OAI/arXiv/"><id>1307.2827</id><created>2026-10-30</created>
<authors><author><keyname>Old</keyname></author></authors><title>Replaced</title>
<categories>math-ph</categories><license>http://creativecommons.org/licenses/by/4.0/</license>
</arXiv></metadata></record>
<record><header status="deleted"><identifier>oai:arXiv.org:2611.00003</identifier></header></record>
<resumptionToken>verb%3DListRecords%26skip%3D3</resumptionToken>
</ListRecords></OAI-PMH>"""

GET_RECORD = b"""<?xml version="1.0" encoding="UTF-8"?>
<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"><GetRecord><record>
<header><identifier>oai:arXiv.org:2611.00001</identifier><datestamp>2026-11-03</datestamp></header>
<metadata><arXiv xmlns="http://arxiv.org/OAI/arXiv/"><id>2611.00001</id><created>2026-11-01</created>
<authors><author><keyname>Noether</keyname><forenames>Emmy</forenames></author></authors>
<title>Rings, ideals and modules</title><categories>math.RA math.AC</categories>
<license>http://creativecommons.org/licenses/by/4.0/</license></arXiv></metadata></record>
</GetRecord></OAI-PMH>"""
V1_FEED = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2611.00001v1</id>
<title>Rings
  and  ideals</title><published>2026-11-01T18:00:01Z</published></entry></feed>"""
GET_RECORD_URL = (
    "https://oaipmh.arxiv.org/oai?verb=GetRecord&metadataPrefix=arXiv&identifier=oai%3AarXiv.org%3A2611.00001"
)

FEED = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>http://arxiv.org/abs/2611.00001v2</id><published>2026-11-01T18:00:01Z</published></entry>
<entry><id>http://arxiv.org/abs/2611.00004v1</id><published>2026-10-31T20:16:36Z</published></entry>
</feed>"""

ARTICLE = b"""<html><body><nav class="ltx_page_navbar">Contents</nav>
<div class="ltx_page_main"><div class="infobox">Report issue</div>
<article class="ltx_document">
<h1 class="ltx_title ltx_title_document">Rings and ideals</h1>
<div class="ltx_authors"><span class="ltx_personname">Emmy Noether</span>
<span class="ltx_contact ltx_role_affiliation">Erlangen</span></div>
<div class="ltx_para"><p class="ltx_p">1]Erlangen [*]Equal contribution</p></div>
<div class="ltx_abstract"><h6 class="ltx_title ltx_title_abstract">Abstract</h6>
<p class="ltx_p">We study <math alttext="R_{1}*S" display="inline"><mi>R</mi></math>2026 rings
for <math alttext="1<p\\text{ for $q$}" display="inline"><mi>p</mi></math>.</p></div>
<section class="ltx_section"><h2 class="ltx_title"><span class="ltx_tag">1 </span>Intro</h2>
<div class="ltx_para"><p class="ltx_p">As in <a class="ltx_ref" href="#bib1" title="Long title">[1]</a>,
a claim.<sup class="ltx_note_mark">1</sup><span class="ltx_note ltx_role_footnote">
<sup class="ltx_note_mark">1</sup><span class="ltx_note_content">A footnote.</span></span></p>
<table class="ltx_equation ltx_eqn_table"><tbody><tr class="ltx_equation ltx_eqn_row">
<td class="ltx_eqn_cell ltx_eqn_center_padleft"></td>
<td class="ltx_eqn_cell ltx_align_center"><math alttext="a=b" display="block"><mi>a</mi></math></td>
<td class="ltx_eqn_cell ltx_eqn_eqno"><span class="ltx_tag">(1)</span></td></tr></tbody></table>
</div>
<ul class="ltx_itemize"><li class="ltx_item" id="S1.I1.i1"><span class="ltx_tag ltx_tag_item">&#8226;</span>
<div class="ltx_para" id="S1.I1.i1.p1"><p class="ltx_p">A listed point.</p></div></li></ul>
<ol class="ltx_enumerate"><li class="ltx_item"><span class="ltx_tag ltx_tag_item">(a)</span>
<div class="ltx_para"><p class="ltx_p">First case.</p></div></li></ol>
<ol class="ltx_enumerate"><li class="ltx_item"><span class="ltx_tag ltx_tag_item">1.</span>
<div class="ltx_para"><p class="ltx_p">Numbered.</p></div></li></ol>
<div class="ltx_theorem"><h6 class="ltx_title ltx_title_theorem">Theorem 1.</h6>
<div class="ltx_para"><p class="ltx_p">Every <span class="ltx_ERROR undefined">\\pkg</span>ring
is a ring.</p></div></div>
<figure class="ltx_figure"><img src="x.png"/><object data="y.svg"></object>
<figcaption class="ltx_caption"><span class="ltx_tag">Figure 1: </span>A ring.</figcaption></figure>
<figure class="ltx_table"><figcaption class="ltx_caption">Table 1: Norms.</figcaption>
<table class="ltx_tabular"><tbody><tr><td>Name</td><td>Value</td></tr>
<tr><td>norm&#160;&#160;</td><td><math alttext="|x|+\\|y\\|" display="inline"><mi>x</mi></math></td></tr>
</tbody></table></figure>
</section>
<section class="ltx_section"><h2 class="ltx_title">References</h2>
</section>
<section class="ltx_bibliography"><h2>References</h2><ul><li class="ltx_bibitem">Hilbert 1900</li></ul>
</section>
<div class="ltx_para"><p class="ltx_p">E. Noether, Erlangen. E-mail address: en@uni.de</p></div>
</article></div>
<footer class="ltx_page_footer">Report issue</footer></body></html>"""


def test_parse_records_keeps_new_cc_papers() -> None:
    papers, token = arxiv.parse_records(OAI_PAGE, "2026-11")
    assert papers == [
        arxiv.Paper(
            id="2611.00001",
            category="math.RA",
            license="CC-BY-4.0",
            authors=("Emmy Noether",),
        )
    ]
    assert token == "verb%3DListRecords%26skip%3D3"  # noqa: S105 -- an OAI resumption token, not a secret
    assert papers[0].url == "https://arxiv.org/abs/2611.00001v1"


def test_parse_published_strips_versions() -> None:
    assert arxiv.parse_published(FEED) == {
        "2611.00001": datetime(2026, 11, 1, 18, 0, 1, tzinfo=UTC),
        "2611.00004": datetime(2026, 10, 31, 20, 16, 36, tzinfo=UTC),
    }


@pytest.mark.parametrize(
    ("category", "domain", "group"),
    [
        ("math.CO", "math", "math"),
        ("stat.ME", "math", "stat"),
        ("math-ph", "science", "math-ph"),
        ("hep-th", "science", "hep"),
        ("cs.LG", "science", "cs-ml"),
        ("cs.CR", "science", "cs"),
        ("q-fin.ST", None, "q-fin"),
    ],
)
def test_domain_and_group(category: str, domain: str | None, group: str) -> None:
    assert arxiv.domain_of(category) == domain
    assert arxiv.group_of(category) == group


def test_clean_keeps_text_math_and_tables() -> None:
    body, errors = latexml.clean(ARTICLE)
    assert errors == 1
    assert body.startswith("## Abstract\n\nWe study $R_{1}*S$2026 rings for $1<p\\text{ for \\(q\\)}$.")
    assert body.rstrip().endswith("## Notes\n\n1.  A footnote.")
    assert "## 1 Intro" in body
    assert "As in [1], a claim." in body
    assert "\n$$a=b$$\n" in body
    assert "\n- A listed point.\n" in body
    assert "\n- (a) First case.\n" in body
    assert "\n1.  Numbered.\n" in body
    assert "(1)" not in body
    assert "Theorem 1.\n\nEvery ring is a ring." in body
    assert "Figure 1: A ring." in body
    assert "| Name | Value |\n|---|---|\n| norm | $\\vert x\\vert +\\Vert y\\Vert $ |" in body
    for gone in (
        "Noether",
        "Erlangen",
        "Equal",
        "Hilbert",
        "References",
        "Report",
        "png",
    ):
        assert gone not in body


def test_fetch_reads_the_papers_own_records(monkeypatch: pytest.MonkeyPatch) -> None:
    responses = {
        GET_RECORD_URL: GET_RECORD,
        "https://export.arxiv.org/api/query?id_list=2611.00001v1&max_results=1": V1_FEED,
        "https://arxiv.org/html/2611.00001v1": ARTICLE,
    }
    monkeypatch.setattr(arxiv, "cached_get", lambda url, *_, **__: responses[url])
    paper = Item(
        domain="math",
        source="arxiv",
        url="https://arxiv.org/abs/2611.00001v1",
        published=datetime(2026, 11, 1, 18, 0, 1, tzinfo=UTC),
        license="CC-BY-4.0",
        title="Rings and ideals",  # v1's: the record carries the latest version's
        body=latexml.clean(ARTICLE)[0],
    )
    assert arxiv.fetch("https://arxiv.org/abs/2611.00001v1") == paper
    assert arxiv.fetch("https://arxiv.org/abs/2611.00001") == paper  # as copied from arxiv.org
    assert (
        arxiv.fetch("https://arxiv.org/abs/2611.00001v2")
        == "not an arXiv abstract URL, https://arxiv.org/abs/<id>v1"
    )
    responses["https://arxiv.org/html/2611.00001v1"] = b""  # a 404
    assert arxiv.fetch(paper.url) == "no HTML"
    responses[GET_RECORD_URL] = GET_RECORD.replace(b"/by/", b"/by-nc/")
    assert arxiv.fetch(paper.url) == "no CC BY, CC BY-SA or CC0 license"


def test_find_domain_caps_authors_and_categories(monkeypatch: pytest.MonkeyPatch) -> None:
    papers = [
        arxiv.Paper(id=f"2611.0000{n}", category=category, license="CC0-1.0", authors=authors)
        for n, (category, authors) in enumerate(
            [
                ("math.CO", ("A",)),
                ("math.CO", ("A",)),
                ("math.CO", ("B",)),
                ("math.AG", ("A", "C")),
                ("math.NT", ("C",)),
                ("cs.LG", ("D",)),
            ]
        )
    ]
    november = datetime(2026, 11, 5, tzinfo=UTC)

    def in_order(papers: list[arxiv.Paper], domain: str) -> list[arxiv.Paper]:
        return [paper for paper in papers if arxiv.domain_of(paper.category) == domain]

    monkeypatch.setattr(arxiv, "select", in_order)
    monkeypatch.setattr(arxiv, "first_published", lambda ids: dict.fromkeys(ids, november))
    monkeypatch.setattr(arxiv, "first_version", lambda paper_id: (november, paper_id))
    monkeypatch.setattr(arxiv, "lookup", {paper.url: paper for paper in papers}.get)
    long_article = ARTICLE.replace(b"a claim.", b"a claim. " * 800)
    monkeypatch.setattr(arxiv, "cached_get", lambda *_, **__: long_article)
    urls = list(arxiv.find_domain(papers, "math", "2026-11", 20))
    assert urls == [papers[n].url for n in (0, 1, 4)]


@pytest.mark.parametrize(
    ("body", "disclosed"),
    [
        ("Intro.\n\n## Declaration of generative AI use\n\nNone.", True),
        ("Intro.\n\n## Use of artificial intelligence\n\nNone.", True),
        ("Intro.\n\n### 2.7 Explainable AI\n\nText.", False),
        ("The authors used Claude Opus 5.5 to revise some text in the paper.", True),
        ("ChatGPT suggested a method of proof which is the basis of the one given here.", True),
        ("We acknowledge the use of AI-Claude for improving the language.", True),
        ("Spectra were taken with Gemini North and used in this paper.", False),
        ("Claude Shannon's paper used entropy to measure text.", False),
        ("We fine-tune large language models on text.", False),
        # November papers that disclosed AI help and passed the screen before
        (
            "During the preparation of this work, the authors used OpenAI Prism to assist in the preparation"
            " and editing of this manuscript, and Google Gemini to improve the clarity and style of the"
            " English, as well as to double-check the mathematical computations and ensure accuracy.",
            True,
        ),
        (
            "As my first serious test of *Claude* [https://claude.ai], I fed Claude Opus 5.5 everything in"
            " this note up to the statement of Proposition 12 and asked it for a proof using the method of"
            " Sierpiński cones rather than the universal Kripke model of Bellissima [4].",
            True,
        ),
        (
            "## Declaration of generative AI and AI-assisted technologies in the manuscript preparation"
            " process\n\nDuring the preparation of this work, the authors used ChatGPT and Claude to"
            " support data visualisation code and language proofing.",
            True,
        ),
        (
            "*Declaration on the use of AI.* In the preparation of this paper the author used LLM tools for"
            " drawing the figures in TikZ from the author\u2019s own diagrams, and for editing the text to"
            " improve the presentation.",
            True,
        ),
        (
            "Statement on the Use of AI. We used AI to discuss possible approaches to the proofs and to check"
            " individual steps.",
            True,
        ),
        (
            "Use of AI tools. The authors used LLMs for proof-strategy discussions, exploratory computations,"
            " and editing.",
            True,
        ),
        # November papers that study or run LLMs, and pass
        ("We use gpt-5.4-nano OpenAI (2026) as the backbone for all agents in the main experiments.", False),
        (
            "Five-agent heterogeneous ensembles paired three Claude models (claude-sonnet-5-5,"
            " claude-haiku-5-5, claude-opus-5-5) with two GPT instances (openai.gpt-5.6-sol), while"
            " single-agent and homogeneous runs used Claude Sonnet.",
            False,
        ),
        (
            "Locally authenticated agent runners were used throughout; GPT token billing is uncaptured"
            " (reported dollar costs cover Claude usage only), and runner harness overhead adds roughly"
            " $18$\u2013$21\\mathrm{k}$ input tokens per call.",
            False,
        ),
    ],
)
def test_ai_disclosure(body: str, *, disclosed: bool) -> None:
    assert arxiv.ai_disclosure(body) is disclosed


def test_clean_drops_checklists() -> None:
    checklist = (
        b'<section class="ltx_section"><h2 class="ltx_title">NeurIPS Paper Checklist</h2><p>Q?</p></section>'
    )
    body, _ = latexml.clean(ARTICLE.replace(b"</article>", checklist + b"</article>"))
    assert "Checklist" not in body
    assert "Q?" not in body
