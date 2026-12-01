# Method details

How the documents are gathered and the models scored. [inputs/](inputs/README.md) and [outputs/](outputs/README.md) describe the files; [modal/](modal/README.md) covers running on Modal.

## Documents

Up to 50 full-length documents per domain, first published in the month and openly licensed where possible. November 2026 has 617: 41 code, 41 social, 45 math, 46 specs, 48 law, and 49–50 in each other domain. Collection runs once the month is over, in two steps:

1. `et find --month YYYY-MM` runs every module in `src/everything_is_tokens/collect/sources/` and writes each one's chosen documents, as URLs, to `inputs/urls/<source>.txt`. Each module says what it keeps and skips: translations, reposts, revisions of older text, and disclosed AI writing, among others. Papers, code and specs are screened for an AI assistant named as used, in a declaration, a commit, the acknowledgements or the text, and Wikipedia articles tagged as AI-generated are skipped; wording the screens don't know gets through, and news, fiction, law, finance and dialogue have no AI screen. A code file or proposal whose commits begin before the month counts as an earlier draft and is skipped, as is a Federal Register summary of an FCC document released in an earlier month.
2. `et collect --month YYYY-MM` fetches every listed URL and writes it to `inputs/documents/`. Adding a URL to a list adds that document.

Collection needs a logged-in GitHub CLI (`gh auth login`, for the code and specs sources) and Poppler's `pdftotext` on your `PATH` (for court opinions). Listings and pages keep changing, so the committed `inputs/documents/` is the reproducible input, not a later rerun. First published after a model's weights were committed means the document is new; a passage in it can still be older, as a quotation, a reused paragraph or a preprint the collectors didn't catch.

| Domain | Source module | Sources |
| --- | --- | --- |
| code | `github` | Files added by merged pull requests in mature open-source repositories |
| math, science | `arxiv` | arXiv papers (v1 that month, CC licensed), from arXiv's HTML |
| biomed | `europepmc` | Open-access case reports and research articles (CC BY or CC0), JATS full text |
| social | `social` | Humanities and social-science articles (Europe PMC, arXiv econ, Nature's Humanities and Social Sciences Communications) |
| law | `law` | US courts of appeals opinions; Federal Register rules and proposed rules (summary and discussion, not the regulatory text) |
| finance | `econ` | Federal Reserve speeches, notes and FOMC minutes; Congressional Research Service reports; Monthly Labor Review |
| reference, multilingual | `wikipedia` | New Wikipedia articles: English; French, German, Spanish, Japanese, Chinese |
| news | `news` | Global Voices, The Conversation, ProPublica, 360info |
| dialogue | `dialogue` | UK committee evidence and Hansard; US Congressional Record (dated by its arrival in GovInfo) |
| fiction | `fiction` | SCP Wiki, Backrooms wiki, Wanderers' Library |
| specs | `specs` | IETF -00 Internet-Drafts; design proposals from 16 open-source projects (PEPs, Rust RFCs, KEPs, EIPs, BIPs and others) |

Collection checks that each document was first published in the month and is 4–256 KB, and that no images, internal links, data URIs or the HTML tags `div`, `span`, `img`, `a`, `table`, `p` and `br` survive outside code and math.

### Papers

Papers (arXiv's LaTeXML HTML through `collect/latexml.py`, Europe PMC and PMC JATS through `collect/jats.py`, Humanities and Social Sciences Communications pages) keep the authors' own text in reading order:

- the abstract, under `## Abstract`;
- the body's sections, appendices and acknowledgements;
- figure and table captions, as paragraphs;
- tables, as pipe tables (merged cells laid out on the grid), followed by their footnotes. Humanities and Social Sciences Communications pages only link their tables, so there a table keeps just its caption;
- math, as its LaTeX;
- the footnotes, in order, in a closing `## Notes` section.

They drop the title block (authors, affiliations, `\thanks` and highlights notes, keywords, and on arXiv short loose paragraphs before the first section or after the last), reference lists, the journal's declarations (funding, competing interests, author contributions, data availability, ethics statements, publisher's notes; arXiv papers keep any the authors typeset as sections), author biographies, images and supplementary files. An arXiv paper's title comes from its listing, with its TeX.

The November 2026 documents predate these cleaners: their arXiv papers lack footnotes, their Europe PMC papers lack acknowledgements, only the biomed papers carry the `## Abstract` heading, and a table with merged cells can show values shifted under the wrong header. December's collection uses the cleaners as described.

## Models

- **One GPU each:** every model fits one H100 or H200 in bfloat16; the largest, kimi-linear-48b-a3b-base, has 96 GB of weights, so it takes an H200. `base` in `inputs/models.toml` marks pretrained checkpoints. A chat-tuned model is included only when it has no base checkpoint, and the results mark it "(chat)".
- **Fresh enough:** a model scores a month's documents only if its weight files were committed to Hugging Face before the month began. `et calibrate` records that date in `inputs/calibrations/`. Scoring and `et report` refuse a model committed later, and an `inputs/documents/` that mixes months.
- **Model code:** kimi-linear-48b-a3b-base and ling-3.0-tiny-base run Python from their Hugging Face repos (`trust_remote_code`), at the pinned commit. On Modal, GPU containers can read the weights Volume but not change it.
- **Downloads** run before any GPU starts (on Modal, on CPU-only containers into a Volume that keeps the weights between runs). Every file is checked against the pinned revision first.

## Scoring

The scoring code is `src/everything_is_tokens/score/engine.py`. It runs the same on Modal (`modal/app.py`) and on your GPU, where `et score`, `et check` and `et calibrate` need the pinned GPU packages, as in `make one`: `uv run --locked --with-requirements src/everything_is_tokens/score/requirements.txt et score`.

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), in bfloat16 for every model, with prefix caching off. Marin's float32 weights are rounded; gpt-oss-120b keeps its 4-bit MXFP4 expert weights. One document per call, so a score never depends on its batch.
- **Checked against transformers** (December 2026, a one-off check outside the repo): on the first document, Hugging Face transformers (bfloat16, the same tokens and start token) totals within 0.08% of vLLM for 13 models, and for Nemotron 3.5 too once transformers' floor on the Mamba time step, which vLLM doesn't apply, is removed. GLM-4.7-Flash differs by 0.5%. Ling 3.0, Kimi Linear and gpt-oss-120b don't run correctly in transformers on one GPU; for them, vLLM's scores are at least causal: two documents that share a beginning get identical log-probs there.
- **What's scored:** everything from the `# Title` line on, starting with the `#`. Every document has one: reading a document without it is an error. The front matter above it isn't scored.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window has at least 2,047 tokens of context. Windows count tokens, so a tokenizer that packs more bytes per token sees more of the document. 4,096 tokens is Marin's limit; the other models handle far more, so long-context skill is left out by design.
- **Start token:** each window starts with one special token, which isn't scored. `et calibrate` (on your GPU) or `make calibrate` (on Modal) picks it: of the beginning- and end-of-sequence tokens the tokenizer and `config.json` name (on some chat models these include end-of-turn tokens such as `<|im_end|>`), the one that gives `inputs/calibrations/calibration.md` (an arXiv abstract that is not one of the documents) the lowest cross-entropy. The start token affects only the first few dozen tokens after it, so an abstract is enough to tell the candidates apart.
- **Exact text:** a model's tokens must decode back to the exact document; literal special-token strings are plain text.

## Cross-entropy

- **Per document:** surprisal (natural log) summed over every token, divided by the document's UTF-8 bytes: the document's average cross-entropy per byte. For a document that fits one window, the sum is −ln of the probability the model gives the document as its own tokenizer splits it. In a longer one (about half of them), each token is conditioned on its own window only. Models split the same text into different tokens, but each total covers the whole document, so the totals compare, as two compressors' file sizes do. Dividing by bytes rather than tokens keeps the denominator the same for every model.
- **Per model:** the mean over documents, each weighted equally. Without the division, long documents would dominate: the longest tenth hold over a third of the bytes.

## Score

- **Baseline:** an order-zero Markov chain. The document is split with OpenAI's `cl100k_base` tokenizer (used by none of the models here), and each token costs −ln of its frequency in WikiText-103 (120M tokens of English Wikipedia; `inputs/baseline/cl100k_wikitext103.json`), with add-one smoothing so a token WikiText never uses costs a little more than its rarest one. Its cross-entropy per byte is the document's baseline: about 2 for prose (1.8 for news and dialogue, 2.2 for biomed and fiction), and 3 to 4.5 for LaTeX, code and non-English text.
- **Per model:** 1 − (model cross-entropy ÷ baseline cross-entropy), each the mean over documents, so every document weighs the same: McFadden's pseudo-R², pooled. 0 means no better than English token frequencies, 1 means perfect, and a model worse than the baseline scores below 0. Models rank exactly by mean cross-entropy; the baseline sets only the scale, so it can't reorder them. Per domain, the same over the domain's documents.
- **Within a domain, not across:** the baseline predicts code, LaTeX and non-English text badly, so every model scores higher on them. A domain's scores rank models; they don't rank domains.
- **Ties:** `et report` resamples the documents with replacement 10,000 times and calls two neighbors in the ranking tied when the 95% interval of their score difference includes zero. The bootstrap treats documents as independent, though several share a source, which can widen or narrow the true intervals.
- **Per document:** the same ratio for one document, in `outputs/results/pairs.csv`.
- **Across months:** the baseline is fixed, so scores compare as long as the document mix holds.

## Cost

Cost per 1,000 documents: the GPU time to load the model once and score 1,000 documents at its mean time per document that month, at Modal list prices (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`). Container startup isn't counted. The timings are the ones saved with each score: run `et score` on your own GPU and the report prices your GPU's seconds at the model's Modal rate. This is the cost of this harness, which scores one document at a time without CUDA graphs; a server batching documents would cost less, by an amount not measured here. A model's first download is extra but costs no GPU time.
