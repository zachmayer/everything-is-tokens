# Method

## Scoring

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), in bfloat16 for every model (Marin's weights are float32 and are rounded), with prefix caching off. One document per call, so a score never depends on its batch.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window has at least 2,047 tokens of context. Windows count tokens, so a tokenizer that packs more bytes per token sees more of the document. 4,096 tokens is Marin's limit; the other models handle far more, so long-context skill is left out by design.
- **Start token:** each window starts with the model's start-of-document token, which isn't scored. `make calibrate` picks it: the start or end-of-text token, among those the tokenizer and config name, that gives `inputs/calibrations/calibration.md` (an arXiv abstract that is not one of the documents) the lowest cross-entropy. The start token affects only the first few dozen tokens after it, so an abstract is enough to tell the candidates apart.
- **Exact text:** a model's tokens must decode back to the exact document; literal special-token strings are plain text.

## Cross-entropy

- **Per document:** surprisal (natural log) summed over every token, divided by the document's UTF-8 bytes: the document's average cross-entropy per byte. The sum is −ln of the probability the model gives the document as its own tokenizer splits it. Models split the same text into different tokens, but each total covers the whole document, so the totals compare, as two compressors' file sizes do. Dividing by bytes rather than tokens keeps the denominator the same for every model.
- **Per model:** the mean over documents, each weighted equally. Without the division, long documents would dominate: the longest tenth hold over a third of the bytes.

## Models

- **One GPU each:** every model fits one H100 or H200, which also means it runs on a 96 GB Mac or a 128 GB DGX Spark. `base` in `inputs/models.toml` marks pretrained checkpoints; a chat-tuned model is included only when it has no base checkpoint, and the README marks it.
- **Fresh enough:** a model scores a month's documents only if its weight files were committed to Hugging Face before the month began. `make calibrate` records that date in `inputs/calibrations/`, and `bpb score` and `bpb report` refuse a model committed later, or a `inputs/documents/` that mixes months.
- **`inputs/models.toml`:** one table per model, named by its short name: the Hugging Face repo, a pinned revision, the Modal GPU, the start token and `trust_remote_code`. `make calibrate` prints a new model's entry. Changing an entry rescores that model.
- **Downloads** run on CPU-only containers before any GPU starts, into a Modal Volume that keeps the weights between runs; every file is checked against the pinned revision first.

## Cost

Cost per document: one model load plus scoring every document, in GPU time at Modal list prices (`GPU_USD_PER_HOUR` in `remote.py`), divided by the number of documents. Teacher forcing reads a document rather than generating it, but the cost tracks the model's size and speed. A model's first download is extra but costs no GPU time.

## Files

- `outputs/scores/<doc_id>/<model>.json`: the log-probability of every token of the document (in the model's own tokenization), plus the model's entry, the scoring code's versions and timing. A local cache, not in git: a pair is rescored only if its text, its model's entry or the scoring code changes. Re-tokenizing the document with the pinned tokenizer recovers which text each value belongs to.
- `outputs/results/pairs.csv`: cross-entropy for each (document, model).
- `outputs/results/models.csv`: the README table, with load and scoring seconds and cost.
- `outputs/results/cost_vs_cross_entropy.svg`: the README chart.
