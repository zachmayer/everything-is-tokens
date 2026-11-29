# blackbox-bpb

Log loss of open models on fresh documents, scored with vLLM on Modal.

## Monthly run

1. Replace `documents/` with this month's documents: one `<doc_id>.md` each, starting `# Title`, with no author line. A leading front-matter block between `---` lines (source URL, date) is kept but not scored. Every document must postdate every model's training data.
2. Edit `models.toml`: one table per model, named by its short name, with the Hugging Face repo, a pinned revision, the Modal GPU (`"H100!"`, or `"H200:2"` to split a bigger model), the start token and `trust_remote_code`. For a new model, `make calibrate HF=org/name` prints the entry: it scores `calibration.md` from every start or end-of-text token the tokenizer and config name, and picks the one with the lowest log loss.
3. Run `make`. A pair already in `scores/` is skipped if its text, its model's entry and the scoring code are unchanged; the rest run on Modal, one container per model. Editing a document or a model's entry rescores just those pairs.

## Outputs

- `scores/<doc_id>/<model>.json`: every token's log-prob, rank and the model's top guess, plus the model's entry, the scoring code's versions and timing.
- `results/pairs.csv`: nats per byte for each (document, model).
- `results/models.csv`: the table below.
- `results/targets.csv`: each document's words for the closed-model test: body words (not the title) with the highest median surprisal across models, among those at least one model's top guess got.

## Metric

Nats per byte, the log loss: a model's surprisal summed over every token of a document (teacher-forced, natural log), divided by the document's UTF-8 bytes, then averaged over documents. The title is scored as context. Lower is better. Dividing by bytes, not tokens, makes models with different tokenizers comparable. Cost of a full run: one model load plus scoring every document, in GPU time at Modal's H100 list price. A model's first download is extra.

## Results

<!-- results:start -->
| Rank | Model | Nats per byte | Documents | Cost of a full run |
| ---: | --- | ---: | ---: | ---: |
| 1 | gemma-4-31b | 0.391 | 5 | $0.16 |
| 2 | nemotron-3-nano-30b-base | 0.417 | 5 | $0.16 |
| 3 | qwen3-8-27b | 0.423 | 5 | $0.18 |
| 4 | olmo-3-32b | 0.436 | 5 | $0.09 |
| 5 | marin-32b-base | 0.459 | 5 | $0.11 |
<!-- results:end -->
