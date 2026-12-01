# Outputs

- `results/`: what `make report` builds from `scores/`. In git.
  - `pairs.csv`: score, cross-entropy and baseline for each (document, model).
  - `models.csv`: the README table, with load and scoring seconds and cost.
  - `cost_vs_score.svg`: the README chart.
  - `domains.svg`: each model's score in each domain, as a heat map.
- `scores/`: what `make` gets back from Modal, one `<doc_id>/<model>.json` per pair: the log-probability of every token of the document (in the model's own tokenization), plus the model's entry, the scoring code's versions and timing. Re-tokenizing the document with the pinned tokenizer recovers which text each value belongs to. A pair is rescored, on Modal's GPUs, only if its text, its model's entry or the scoring code changes. Not in git: 4.8 GB after November 2026.
- `cache/`: raw downloads from `make collect`, one folder per source. Clear a source's folder to refetch it. Not in git: 600 MB after November 2026.

[METHOD_DETAILS.md](../METHOD_DETAILS.md) says how each is made.
