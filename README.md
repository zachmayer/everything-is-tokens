# blackbox-bpb

Log loss of open models on fresh documents, scored with vLLM on Modal.

## Monthly run

1. Replace `documents/` with this month's documents: one `<doc_id>.md` each, starting `# Title`, with no author line. A leading front-matter block between `---` lines (source URL, date) is kept but not scored. Every document must postdate every model's training data.
2. Edit `models.txt`: one Hugging Face model per line, each small enough for one H100.
3. Run `make`. Pairs already in `scores/` for the same text are skipped; the rest run on Modal, one container per model. Editing a document rescores it.

## Outputs

- `scores/<doc_id>/<model>.json`: every token's log-prob, rank and the model's top guess, plus the model revision and Modal cost.
- `results/pairs.csv`: bits per byte for each (document, model).
- `results/models.csv`: the table below.
- `results/targets.csv`: each document's words for the closed-model test, the highest median surprisal across models among words at least one model's top guess got.

## Metric

Bits per byte: a model's surprisal summed over every token of a document (teacher-forced, in bits), divided by the document's UTF-8 bytes, then averaged over documents. Lower is better. Dividing by bytes, not tokens, makes models with different tokenizers comparable.

## Results

<!-- results:start -->
| Rank | Model | Bits per byte | Documents | Modal cost |
| ---: | --- | ---: | ---: | ---: |
| 1 | google/gemma-4-31B | 0.560 | 5 | $0.17 |
| 2 | marin-community/marin-32b-base | 0.609 | 5 | $0.13 |
| 3 | Qwen/Qwen3.8-27B | 0.624 | 5 | $0.17 |
| 4 | allenai/Olmo-3-1125-32B | 0.631 | 5 | $0.08 |
| 5 | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 0.636 | 5 | $0.26 |
<!-- results:end -->
