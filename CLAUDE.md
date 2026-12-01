# everything-is-tokens

- **Merge level: push to main** (global CLAUDE.md, Git rule 3; Zach, 2026-11-28). Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **`make all`, `make modal-one` and `make calibrate` spend money** on Modal GPUs, for any (document, model) pair not yet in `outputs/scores/`. `outputs/scores/` is the cache: never delete a score to rerun it without Zach's OK. Changing a model's entry in `inputs/models.toml` (any key but `base`) rescores that model; so does a change to `SCORING` in `src/everything_is_tokens/score/__init__.py`.
- **Scoring code changes need `SCORER_VERSION` bumped** when they could change a score; the cache key is `SCORING`, not the code.
