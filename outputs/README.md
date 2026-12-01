# Outputs

- `results/`: what `et report` builds from `scores/`. In git.
  - `pairs.csv`: score, cross-entropy per byte, baseline and scoring seconds for each (document, model).
  - `models.csv`: the README table, with load and scoring seconds and cost.
  - `cost_vs_score.svg`: the README chart.
  - `domains.svg`: each model's score in each domain, as a heat map.
- `scores/`: one `<doc_id>/<model>.json` per pair, from `et score` or Modal: the log-probability of every token of the document (in the model's own tokenization), plus the model's entry, the scoring versions and timing. Re-tokenizing the document with the pinned tokenizer recovers which text each value belongs to. A pair is rescored only when its text, its model's entry (any key but `base`) or `SCORING` changes; `SCORING` (in `src/everything_is_tokens/score/__init__.py`) names the vLLM and transformers versions, `SCORER_VERSION`, the dtype and the window. Not in git (its `.gitignore` ignores everything but itself): 4.8 GB after November 2026, so `et report` on a fresh clone needs `make all` (or `et score`) first.
- `cache/`: raw downloads from collection, one folder per source. Clear a source's folder to fetch it again. Not in git, by its own `.gitignore`: 600 MB after November 2026.

`et report` also writes the ranking in the top-level README and `docs/index.html`, the sortable domain page that GitHub Pages serves. [METHOD_DETAILS.md](../METHOD_DETAILS.md) says how each number is made.
