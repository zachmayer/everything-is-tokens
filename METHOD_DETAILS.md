# Method details

How the documents are collected and the models scored. [modal/](modal/README.md) covers running on Modal.

*Written by Claude Opus 5.5.*

## Documents

The target is 50 full-length documents in each of 13 domains, all first published in the month. November 2026 has 557. Collecting runs once the month is over:

1. `et find --month YYYY-MM` runs each source module in `src/everything_is_tokens/collect/sources/` and lists its documents in `inputs/documents.csv`: one row per document, with its domain, source, URL and file name. Add a row and you add a document.
2. `et collect --month YYYY-MM` fetches every row and writes it to `inputs/documents/` as Markdown.

Collecting needs `gh auth login` (for GitHub) and `pdftotext` (`make install` installs it). Sources change over time, so the committed documents are the benchmark's input, not a rerun.

| Domain | Source module | Sources |
| --- | --- | --- |
| code | `github` | Files added by merged pull requests in mature open-source repositories |
| math, science | `arxiv` | arXiv papers (v1 that month, CC licensed), from arXiv's HTML |
| biomed | `europepmc` | Open-access case reports and research articles (CC BY or CC0) |
| social | `social` | Humanities and social-science articles (Europe PMC, arXiv econ, Nature's Humanities and Social Sciences Communications) |
| law | `law` | US courts of appeals opinions; Federal Register rules and proposed rules (summary and discussion, not the regulatory text) |
| finance | `econ` | Federal Reserve speeches, notes and FOMC minutes; Congressional Research Service reports; Monthly Labor Review |
| reference, multilingual | `wikipedia` | New Wikipedia articles: English; French, German, Spanish, Japanese, Chinese |
| news | `news` | Global Voices, 360info |
| dialogue | `dialogue` | UK committee evidence and Hansard; US Congressional Record |
| fiction | `fiction` | SCP Wiki, Backrooms wiki, Wanderers' Library |
| specs | `specs` | Design proposals from open-source projects (PEPs, Rust RFCs, KEPs, EIPs, BIPs and others) |

Every document is 4–256 KB, has less than a quarter of its text repeated verbatim, and has no images or leftover HTML outside code and math. The source modules skip translations, reposts, earlier drafts (a code file or proposal with commits from before the month) and text that says an AI helped write it. That AI check is crude: it looks for an AI tool named as used in papers, code and specs, and for Wikipedia's AI-generated tag. News, fiction, law, finance and dialogue get no AI check. A new document can still quote older text or reuse a paragraph.

Each document keeps its source's license, named in its front matter with the authors where the license asks for them. Every source's license allows modified copies, since converting to Markdown changes the text's format.

### Papers

Papers keep the authors' text in reading order: the abstract (under `## Abstract`), the sections, appendices and acknowledgements, figure and table captions, tables as pipe tables, math as LaTeX, and footnotes in a closing `## Notes` section. They drop the title block, references, the journal's declarations (funding, competing interests and the like), author bios, images and supplementary files.

The November 2026 papers predate some of this: their arXiv papers lack footnotes, their Europe PMC papers lack acknowledgements, only the biomed papers have the `## Abstract` heading, and a table with merged cells can show values under the wrong header.

## Models

- **One GPU each:** every model fits on one H100 or H200 in bfloat16. Marin's float32 weights are rounded to bfloat16; gpt-oss-120b keeps its 4-bit MXFP4 experts. The biggest, kimi-linear-48b-a3b-base, has 96 GB of weights and needs an H200.
- **Base models first:** a model's pretrained base checkpoint is used when there is one. A chat-tuned model gets in only when there's no base, and the results mark it "(chat)".
- **Fresh:** a model's weights must have been committed to Hugging Face before the month began. `et calibrate` records that date in `inputs/calibrations/`, and scoring refuses a model committed later.
- **Model code:** kimi-linear-48b-a3b-base and ling-3.0-tiny-base run Python from their Hugging Face repos, at the pinned commit. On Modal, their GPU containers see the weights read-only and have no network.

## Scoring

The scoring code is `src/everything_is_tokens/score/engine.py`, and it runs the same way on Modal and on your own GPU.

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), with prefix caching off and one document per call, so a score never depends on its batch.
- **What's scored:** everything from the `# Title` line on. The front matter isn't scored.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window sees at least 2,047 tokens of context. 4,096 tokens is Marin's limit, so long-context skill is left out on purpose.
- **Start token:** each window starts with one special token, which isn't scored. `make calibrate` picks it: of the start- and end-of-text tokens the tokenizer and config name, the one that gives `inputs/calibrations/calibration.md` (an arXiv abstract that isn't one of the documents) the lowest logloss.
- **Exact text:** a model's tokens must decode back to the exact document.
- **On a Mac:** `make one` runs vLLM on the Mac's GPU through vllm-metal. On apertus-8b, the first two documents land within 0.07% of the H100 scores. Saved scores only come from NVIDIA GPUs.
- **Checked against transformers:** a one-off check on the first document. Hugging Face transformers agreed with vLLM within 0.08% for 13 models, and for Nemotron once a minimum Mamba time step that transformers 5.22 applies and vLLM doesn't is removed (fixed on transformers' main branch). GLM-4.7-Flash differed by 0.5%. Ling, Kimi Linear and gpt-oss-120b don't run correctly in transformers on one GPU, so for them the check is that vLLM gives two documents with the same first 1,300 tokens identical scores there.

## Score

- **Per document:** the logloss (natural log) summed over every token, divided by the document's UTF-8 bytes. Models split the text into different tokens, but every total covers the whole document, so the totals compare the way two compressors' file sizes do.
- **Baseline:** an order-zero Markov chain. It splits the document with OpenAI's `cl100k_base` tokenizer (which none of these models use) and charges each token −ln of its frequency in WikiText-103 (120M tokens of English Wikipedia, `inputs/baseline/cl100k_wikitext103.json`), with add-one smoothing. It costs about 2 nats per byte on English prose and 3 to 4.5 on LaTeX, code and non-English text.
- **Per model:** 1 − (mean model logloss ÷ mean baseline logloss) over all the documents, each weighing the same: McFadden's pseudo-R², pooled. Models rank exactly by mean logloss; the baseline sets the scale but can't reorder them.
- **Within a domain, not across:** the baseline predicts code, LaTeX and non-English text badly, so every model scores higher there. Domain scores rank models, not domains.
- **Logloss per token:** each model's total logloss over all the documents divided by its total tokens, in its own tokenizer. Tokenizers differ, so it doesn't rank the models; it's there to compare with labs' published log-perplexity.
- **Rank ranges:** the documents are resampled with replacement within each domain, 10,000 times, and the models ranked each time. A rank like 4–5 is the middle 95% of a model's ranks. This treats documents as independent, though several share a source.
- **Across months:** the baseline is fixed, so scores compare as long as the mix of documents holds.

## Cost

Cost per 1,000 documents is the GPU time to load the model once and score 1,000 documents at its average time per document, at Modal's list prices (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`). Container startup isn't counted. This harness scores one document at a time without CUDA graphs, so a server batching documents would cost less.
