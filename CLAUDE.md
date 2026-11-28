# blackbox-bpb

- **Merge level: push to main** (global CLAUDE.md, Git rule 3; Zach, 2026-11-28). Claude may push or squash-merge its own work to `main` after `make check` passes.
- **Language: R.** Packages pinned with renv (`renv.lock`); restore with `make setup`.
- **`make check`** (lint + tests) before every push. No CI yet: the local run is the gate.
- **Upstream data is pinned** to an exact commit in the Makefile and fetched into `data/` (gitignored). Never commit upstream data.
