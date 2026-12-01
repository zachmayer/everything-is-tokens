---
name: monthly-run
description: Runs Everything is Tokens Benchmark's monthly update - lists and collects the documents first published in the month just ended, checks them, proposes newly eligible models, scores on Modal, and lands the results. Use when the user says "monthly run", "run December", "update the benchmark", or a month has ended since the documents' month. Do NOT use to change the score or the method (edit the code and METHOD_DETAILS.md by PR), or to add one model between runs (make calibrate, then make all).
---

# Monthly run

Every month the benchmark scores the panel on documents first published in the month just ended. Code finds, fetches and converts every document. You run that code, judge what it produces, and repair it when a source drifts.

**No model writes or edits document text, ever.** Model-written text is easier for models to predict, which is the contamination this benchmark exists to avoid. A wrong document is fixed in its collector, or dropped: delete its row from `inputs/documents.csv` and trash its file in `inputs/documents/`. Its text is never touched by hand or by an LLM.

## Steps

1. **Start.** On or after the 1st, `git pull --rebase` on `main`. MONTH is the month that just ended, as YYYY-MM. Clear last month's documents: `trash inputs/documents inputs/documents.csv`.
2. **Models.** Look for open-weight releases whose weights were committed in the month before MONTH (the last run considered everything earlier) that fit one H100 or H200 in bfloat16 and that the locked vLLM runs. Base checkpoints beat chat ones. A model's weights must be committed before MONTH began; scoring refuses one that isn't. Propose candidates to Zach with one line each; for each he picks, `make calibrate NAME=short-name HF=org/name` (`ARGS='--gpu H200'` above about 32B parameters; `--chat` for a chat-tuned model) and paste the printed entry into `inputs/models.toml`.
3. **Upgrade.** Zach upgrades the packages every month: a new month's documents are all unscored, so it costs nothing extra. `uv lock --upgrade` moves everything unpinned. To move vLLM or transformers, change their pins in `pyproject.toml`'s `gpu` extra (and the Mac wheels' URLs beside them) and `VLLM_VERSION` / `TRANSFORMERS_VERSION` in `src/everything_is_tokens/score/__init__.py`. Then bump `SCORER_VERSION`, set `GPU_PACKAGES_SHA256` to the hash `make check`'s failing test prints, and run `make modal-one`.
4. **Collect.** `make collect MONTH=YYYY-MM`: `et find` lists each source's documents in `inputs/documents.csv`, then `et collect` writes them. Each source prints its count; the target is 50 per domain. Rerun one source with `uv run et find --month YYYY-MM <source>` (it replaces that source's rows), then `uv run et collect --month YYYY-MM <source>` after trashing that source's documents.
5. **Check the documents.** Compare each domain's count with last month's: `ls inputs/documents | cut -d_ -f1 | uniq -c` now, `git ls-tree --name-only HEAD inputs/documents/ | cut -d/ -f3 | cut -d_ -f1 | uniq -c` before. Investigate a domain short of 50. Then open ten documents across sources beside their live `url:`: each should start and end where the source does, with no navigation, banners, cookie notices, or truncation.
6. **Repair.** A source that fails or drifts gets a code fix in `src/everything_is_tokens/collect/sources/`, with a test built from a saved raw response and its expected Markdown (see `tests/test_source_*.py`). Never loosen `check()` in `collect/__init__.py`, or another source's test, to make a source pass: a checker change is its own commit, and Zach reviews it.
7. **Score.** `make all` (Modal GPUs, about $30 for the panel), which ends with `et report`. If Modal preempts a model, run `make all` again; finished pairs are cached in `outputs/scores/`.
8. **Check the scores.** Open the five documents the models find hardest and easiest, by median cross-entropy per byte against the baseline: `uv run python -c "import pandas as pd; r = 'outputs/results/'; p = pd.read_csv(r + 'pairs.csv').merge(pd.read_csv(r + 'documents.csv'), on='doc_id'); s = (1 - p.cross_entropy / p.baseline).groupby(p.doc_id).median().sort_values(); print(s.head(), s.tail())"`. Very low suggests garbled text; very high suggests boilerplate, generated text, or text the models have already seen. Repair or drop, then `make all` again.
9. **Land.** The README's intro names the models' month and the documents' month, and `METHOD_DETAILS.md` the document count: update them. If a full run's cost has moved from about $20, update it in `modal/README.md` and this skill. `make check`, then commit `inputs/`, `outputs/results/`, `docs/` and `README.md`, and push to `main`. Last, `make prune` deletes the weights from Modal, keeping its Volume under the free 1 TiB until next month.

## Report

Lead with the month, the document count, and the top three models. Then: models added, sources repaired or short, documents dropped and why, Modal cost, and anything Zach must decide.
