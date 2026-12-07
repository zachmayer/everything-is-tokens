# Outputs

- `results/`: `et report` makes these from `scores/`, except `hard-words.md`. In git.
  - `documents.csv`: each document's domain, bytes and baseline cross-entropy per byte.
  - `pairs.csv`: each (document, model)'s cross-entropy per byte and scoring seconds.
  - `models.csv`: the README table, with each model's rank range, load and scoring seconds, cost and size.
  - `example_score.json`: one pair as `scores/` keeps it: the first document, scored by apertus-8b, which `make one` reproduces.
  - `hard-words.md`: each of November 2026's posts with its score and ten hardest words. Not from `et report`: made once, with the Shannon Game's word code.
- `scores/`: one `<doc_id>/<model>.json` per pair, from `et score` or Modal. Not in git: 0.4 GB after November 2026, so a fresh clone needs `make all` before `et report`.
  - Each holds the log-probability of every token of the document, in the model's own tokens, with the model's spec, `SCORING` and the timing. Tokenizing the document with the model's pinned tokenizer shows which text each value belongs to.
  - A pair is rescored when its document's text changes, when `SCORING` changes, or when its model's `hf`, `revision`, `gpu`, `start_token` or `trust_remote_code` changes in `inputs/models.toml`. `SCORING`, in `src/everything_is_tokens/score/__init__.py`, names the vLLM and transformers versions, `SCORER_VERSION`, the dtype and the window.
- `cache/`: raw downloads from collection, one folder per source. Clear a source's folder to fetch it again. Not in git: 3 MB after November 2026.

`et report` also writes the README's ranking, and `docs/`, the page GitHub Pages serves: the ranking with each model's cross-entropy and size, and its charts in `docs/charts/`: `all.svg` against cost (the README's) and `all-size.svg` against size.
