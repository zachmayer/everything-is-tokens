# Method

## Scoring

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), in bfloat16 for every model (Marin's weights are float32 and are rounded), with prefix caching off. One document per call, so a score never depends on its batch.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window has at least 2,047 tokens of context. Windows count tokens, so a tokenizer that packs more bytes per token sees more of the document. 4,096 tokens is Marin's limit; the other models handle far more, so long-context skill is left out by design.
- **Start token:** each window starts with the model's start-of-document token, which isn't scored. `make calibrate` picks it: the start or end-of-text token, among those the tokenizer and config name, that gives `calibrations/calibration.md` (an arXiv abstract that is not one of the documents) the lowest log loss.
- **Exact text:** a model's tokens must decode back to the exact document; literal special-token strings are plain text.

## Log loss

- **Per document:** surprisal summed over every token, divided by the document's UTF-8 bytes. The sum is −log of the probability the model gives the document as its own tokenizer splits it, the usual stand-in for −log p(document).
- **Per model:** the mean over documents, each weighted equally. Without the division, long documents would dominate: the longest tenth hold over a third of the bytes.

## Models

- **One GPU each:** every model fits one H100 or H200, which also means it runs on a 96 GB Mac or a 128 GB DGX Spark. `base` in `models.toml` marks pretrained checkpoints; a chat-tuned model is included only when it has no base checkpoint, and the README marks it.
- **Fresh enough:** a model scores a month's documents only if its weight files were committed to Hugging Face before the month began. `make calibrate` records that date in `calibrations/`, and `bpb score` and `bpb report` refuse a model committed later, or a `documents/` that mixes months.
- **`models.toml`:** one table per model, named by its short name: the Hugging Face repo, a pinned revision, the Modal GPU, the start token and `trust_remote_code`. `make calibrate` prints a new model's entry. Changing an entry rescores that model.
- **Downloads** run on CPU-only containers before any GPU starts, into a Modal Volume that keeps the weights between runs; every file is checked against the pinned revision first.

## Cost

One model load plus scoring every document, in GPU time at Modal list prices (`GPU_USD_PER_HOUR` in `remote.py`). A model's first download is extra but costs no GPU time.

## Files

- `scores/<doc_id>/<model>.json`: every token's log-prob, rank and the model's top guess, plus the model's entry, the scoring code's versions and timing. A local cache, not in git (about 1.3 GB per month for five models): a pair is rescored only if its text, its model's entry or the scoring code changes.
- `results/pairs.csv`: log loss for each (document, model).
- `results/models.csv`: the README table, with load and scoring seconds.
- `results/cost_vs_log_loss.svg`: the README chart.
- `results/targets.csv`: each document's hardest words for the closed-model test: body words (not the title) with the highest median surprisal across models, among those at least one model's top guess got.
