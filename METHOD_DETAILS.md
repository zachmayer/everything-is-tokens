# Method details

How the documents are gathered and the models scored. [inputs/](inputs/README.md) and [outputs/](outputs/README.md) describe the files.

## Documents

About 50 full-length documents per domain, first published in the month and openly licensed where possible. `make collect MONTH=YYYY-MM` runs every module in `src/everything_is_tokens/sources/`; each module says what it keeps and skips (translations, reposts, revisions of older text, disclosed AI writing). Run it once the month is over: listings and pages keep changing, so the committed `inputs/documents/` is the reproducible input, not a later rerun.

| Domain | Source module | Sources |
| --- | --- | --- |
| code | `github` | Files added by merged pull requests in mature open-source repositories |
| math, science | `arxiv` | arXiv papers (v1 that month, CC licensed), from arXiv's HTML |
| biomed | `europepmc` | Open-access case reports and research articles (CC BY), JATS full text |
| social | `social` | Humanities and social-science articles (Europe PMC, arXiv econ, Nature HSSC) |
| law | `law` | US courts of appeals opinions; Federal Register rules |
| finance | `econ` | Federal Reserve speeches and notes; CRS reports; Monthly Labor Review |
| reference, multilingual | `wikipedia` | New Wikipedia articles: English; French, German, Spanish, Japanese, Chinese |
| news | `news` | Global Voices, The Conversation, ProPublica, 360info |
| dialogue | `dialogue` | UK committee evidence and Hansard; US Congressional Record |
| fiction | `fiction` | SCP Wiki, Backrooms wiki, Wanderers' Library |
| specs | `specs` | IETF -00 Internet-Drafts; open-source design proposals (KEPs, PEPs, RFCs) |

Collection checks that each document was first published in the month and is 4–256 KB, and that no images, internal links or HTML survive outside code and math.

### Papers

Papers (arXiv's LaTeXML HTML through `latexml.py`, Europe PMC and PMC JATS through `jats.py`, Nature HSSC pages) keep the authors' own text in reading order: the abstract (under `## Abstract`), the body's sections, appendices and acknowledgements, figure and table captions as paragraphs, tables as pipe tables (merged cells laid out on the grid) followed by their footnotes, math as its LaTeX, and the footnotes, in order, in a closing `## Notes` section. They drop the title block (authors, affiliations, `\thanks` and highlights notes, keywords, and on arXiv short loose paragraphs before the first section or after the last), reference lists, the journal's declarations (funding, competing interests, author contributions, data availability, ethics statements, publisher's notes), author biographies, images and supplementary files. An arXiv paper's title comes from its listing, with its TeX.

## Models

- **One GPU each:** every model fits one H100 or H200, which also means it runs on a 96 GB Mac or a 128 GB DGX Spark. `base` in `inputs/models.toml` marks pretrained checkpoints; a chat-tuned model is included only when it has no base checkpoint, and the README marks it.
- **Fresh enough:** a model scores a month's documents only if its weight files were committed to Hugging Face before the month began. `make calibrate` records that date in `inputs/calibrations/`, and `make score` and `make report` refuse a model committed later, or a `inputs/documents/` that mixes months.
- **Downloads** run on CPU-only containers before any GPU starts, into a Modal Volume that keeps the weights between runs; every file is checked against the pinned revision first.

## Scoring

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), in bfloat16 for every model (Marin's weights are float32 and are rounded), with prefix caching off. One document per call, so a score never depends on its batch.
- **What's scored:** everything from the `# Title` line on. The front matter isn't.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window has at least 2,047 tokens of context. Windows count tokens, so a tokenizer that packs more bytes per token sees more of the document. 4,096 tokens is Marin's limit; the other models handle far more, so long-context skill is left out by design.
- **Start token:** each window starts with the model's start-of-document token, which isn't scored. `make calibrate` picks it: the start or end-of-text token, among those the tokenizer and config name, that gives `inputs/calibrations/calibration.md` (an arXiv abstract that is not one of the documents) the lowest cross-entropy. The start token affects only the first few dozen tokens after it, so an abstract is enough to tell the candidates apart.
- **Exact text:** a model's tokens must decode back to the exact document; literal special-token strings are plain text.

## Cross-entropy

- **Per document:** surprisal (natural log) summed over every token, divided by the document's UTF-8 bytes: the document's average cross-entropy per byte. The sum is −ln of the probability the model gives the document as its own tokenizer splits it. Models split the same text into different tokens, but each total covers the whole document, so the totals compare, as two compressors' file sizes do. Dividing by bytes rather than tokens keeps the denominator the same for every model.
- **Per model:** the mean over documents, each weighted equally. Without the division, long documents would dominate: the longest tenth hold over a third of the bytes.

## Score

- **Baseline:** an order-zero Markov chain. The document is split with OpenAI's `cl100k_base` tokenizer (used by none of the models here), and each token costs −ln of its frequency in WikiText-103 (120M tokens of English Wikipedia; `inputs/baseline/cl100k_wikitext103.json`), with add-one smoothing so a token WikiText never uses costs a little more than its rarest one. Its cross-entropy per byte is the document's baseline: about 2.2 for prose, more for LaTeX, code and non-English text.
- **Per model:** 1 − (model cross-entropy ÷ baseline cross-entropy), each the mean over documents, so every document weighs the same: McFadden's pseudo-R², pooled. 0 means no better than English token frequencies, 1 means perfect, and a model worse than the baseline scores below 0. Models rank exactly by mean cross-entropy; the baseline sets only the scale, so it can't reorder them. Per domain, the same over the domain's documents.
- **Per document:** the same ratio for one document, in `pairs.csv`; `make audit` lists the extremes.
- **Across months:** the baseline is fixed, so scores compare as long as the document mix holds.

## Cost

Cost per 1,000 documents: one model load plus scoring every document, in GPU time at Modal list prices (`GPU_USD_PER_HOUR` in `remote.py`), scaled to 1,000 documents. Teacher forcing reads a document rather than generating it, but the cost tracks the model's size and speed. A model's first download is extra but costs no GPU time.
