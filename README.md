# blackbox-bpb

Log loss of open models on fresh documents, scored with vLLM on Modal.

## Monthly run

1. Replace `documents/` with this month's documents: one `<doc_id>.md` each, starting `# Title`, with no author line. A leading front-matter block between `---` lines (source URL, date) is kept but not scored. Every document must postdate every model's training data.
2. Edit `models.txt`: one Hugging Face model per line, each small enough for one H100.
3. Run `make`. Pairs already in `scores/` for the same text and scoring code are skipped; the rest run on Modal, one container per model, at the revision the model's cached scores used. Editing a document rescores it; to move a model to a newer revision, delete its score files.

## Outputs

- `scores/<doc_id>/<org>/<model>.json`: every token's log-prob, rank and the model's top guess, plus the model revision, the token each document starts from, versions and timing.
- `results/pairs.csv`: nats per byte for each (document, model).
- `results/models.csv`: the table below.
- `results/targets.csv`: each document's words for the closed-model test: body words (not the title) with the highest median surprisal across models, among those at least one model's top guess got.

## Metric

Nats per byte, the log loss: a model's surprisal summed over every token of a document (teacher-forced, natural log), divided by the document's UTF-8 bytes, then averaged over documents. The title is scored as context. Lower is better. Dividing by bytes, not tokens, makes models with different tokenizers comparable. Cost of a full run: one model load plus scoring every document, in GPU time at Modal's H100 list price. A model's first download is extra.

## Results

<!-- results:start -->
| Rank | Model | Nats per byte | Documents | Cost of a full run |
| ---: | --- | ---: | ---: | ---: |
| 1 | google/gemma-4-31B | 0.391 | 5 | $0.12 |
| 2 | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 0.417 | 5 | $0.14 |
| 3 | allenai/Olmo-3-1125-32B | 0.436 | 5 | $0.09 |
| 4 | marin-community/marin-32b-base | 0.459 | 5 | $0.22 |
| 5 | Qwen/Qwen3.8-27B | 0.473 | 5 | $0.19 |
<!-- results:end -->
