# blackbox-bpb

Log loss of open models on fresh documents, scored with vLLM on Modal.

## Monthly run

1. Replace `documents/` with this month's documents: `make collect MONTH=YYYY-MM` runs every source in `src/blackbox_bpb/sources/`, up to 50 documents per domain (`make collect MONTH=YYYY-MM SOURCES=arxiv` runs one). Raw downloads are cached in `.cache/`; clear a source's folder to refetch. Read a few documents per source before scoring. Each document is `# Title`, then the full text as Markdown, with no author line; a leading front-matter block (URL, first publication, source, domain, license) is kept but not scored. Every document must postdate every model's training data.
2. Edit `models.toml`: one table per model, named by its short name, with the Hugging Face repo, a pinned revision, the Modal GPU (`"H100!"`, or `"H200:2"` to split a bigger model), the start token and `trust_remote_code`. For a new model, `make calibrate HF=org/name` prints the entry: it scores `calibration.md` from every start or end-of-text token the tokenizer and config name, and picks the one with the lowest log loss.
3. Run `make`. A pair already in `scores/` is skipped if its text, its model's entry and the scoring code are unchanged; the rest run on Modal, one container per model. Editing a document or a model's entry rescores just those pairs.

## Documents

Full-length documents first published in the month, from openly licensed sources where possible, about 50 per domain. Each source module says what it keeps and skips (translations, reposts, revisions of older text, disclosed AI writing).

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

## Outputs

- `scores/<doc_id>/<model>.json`: every token's log-prob, rank and the model's top guess, plus the model's entry, the scoring code's versions and timing. Not in git (about 1.3 GB per month for five models): a fresh checkout rescores everything.
- `results/pairs.csv`: nats per byte for each (document, model).
- `results/models.csv`: the table below.
- `results/targets.csv`: each document's words for the closed-model test: body words (not the title) with the highest median surprisal across models, among those at least one model's top guess got.

## Metric

Nats per byte, the log loss: a model's surprisal summed over every token of a document (teacher-forced, natural log), divided by the document's UTF-8 bytes, then averaged over documents. The title is scored as context. Lower is better. Dividing by bytes, not tokens, makes models with different tokenizers comparable. Cost of a full run: one model load plus scoring every document, in GPU time at Modal's H100 list price. A model's first download is extra.

## Results

<!-- results:start -->
| Rank | Model | Nats per byte | Documents | Cost of a full run |
| ---: | --- | ---: | ---: | ---: |
| 1 | gemma-4-31b | 0.338 | 646 | $1.52 |
| 2 | qwen3.8-27b | 0.359 | 646 | $1.27 |
| 3 | nemotron-3-nano-30b-base | 0.365 | 646 | $0.57 |
| 4 | marin-32b-base | 0.373 | 646 | $1.42 |
| 5 | olmo-3-32b | 0.376 | 646 | $1.49 |
<!-- results:end -->
