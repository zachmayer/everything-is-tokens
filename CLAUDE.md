# everything-is-tokens

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **Modal costs money:** `make all` scores every (document, model) pair not yet in `outputs/scores/` (about $30 for a new month); `make modal-one` and `make calibrate` cost cents. `outputs/scores/` is the cache: never delete a score to rerun it without Zach's OK. Changing a model's entry in `inputs/models.toml` (any key but `base`) rescores that model; so does a change to `SCORING` in `src/everything_is_tokens/score/__init__.py`.
- **Scoring code changes need `SCORER_VERSION` bumped** when they could change a score; the cache key is `SCORING`, not the code.
