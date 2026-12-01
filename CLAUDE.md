# everything-is-tokens

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **Modal costs money:** `make all` scores every missing pair (the cost is in [modal/README.md](modal/README.md#costs)); `make modal-one` and `make calibrate` cost cents.
- **`outputs/scores/` is the cache:** never delete a score to rerun it without Zach's OK. [outputs/README.md](outputs/README.md) says what makes a pair rescore.
- **Bump `SCORER_VERSION`** when a code change could change a score: the cache key is `SCORING`, not the code.
