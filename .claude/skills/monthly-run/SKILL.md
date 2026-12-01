---
name: monthly-run
description: Runs Everything is Tokens Benchmark's monthly update - lists and collects the documents first published in the month just ended, checks them, proposes newly eligible models, scores on Modal, and lands the results. Use when the user says "monthly run", "run December", "update the benchmark", or a month has ended since the documents' month. Do NOT use to change the score or the method (edit the code and METHOD_DETAILS.md by PR), or to add one model between runs (make calibrate, then make all).
---

# Monthly run

Every month the benchmark scores the panel on documents first published in the month just ended. Code finds, fetches and converts every document. You run that code, judge what it produces, and repair it when a source drifts.

**No model writes or edits document text, ever.** Model-written text is easier for models to predict, which is the contamination this benchmark exists to avoid. A wrong document is fixed in its collector, or dropped: delete its row from `inputs/documents.csv` and trash its file in `inputs/documents/`. Its text is never touched by hand or by an LLM.

## Steps

1. **Start.** On or after the 1st, `git pull --rebase` on `main`. MONTH is the month that just ended, as YYYY-MM.
2. **Upgrade.** Zach upgrades the packages every month: a new month's documents are all unscored, so it costs nothing extra.
   - `uv lock --upgrade` moves everything unpinned.
   - To move vLLM or transformers, change their pins in `pyproject.toml`'s `gpu` extra (and the Mac wheels' URLs beside them) and `VLLM_VERSION` / `TRANSFORMERS_VERSION` in `src/everything_is_tokens/score/__init__.py`.
   - `make check`. If the lock test fails, the scoring stack moved: bump `SCORER_VERSION` and set `GPU_PACKAGES_SHA256` to the hash the test prints.
   - December 2026's run only: first add `GPU_PACKAGES_SHA256` to `SCORING` in `src/everything_is_tokens/score/__init__.py` (Zach agreed 2026-12-01). From then on a changed hash rescores by itself, so drop the `SCORER_VERSION` bump from the bullet above, and this bullet.
   - `make modal-one` scores last month's first document with the new stack, beside its committed result.
3. **Models.** Look for open-weight releases whose weights were committed in the month before MONTH (the last run considered everything earlier) that fit one H100 or H200 in bfloat16 and that the locked vLLM runs. Base checkpoints beat chat ones. Scoring refuses a model whose weights were committed after MONTH began. Propose candidates to Zach with one line each. For each he picks, run `make calibrate NAME=short-name HF=org/name` (`ARGS='--gpu H200'` above about 32B parameters; `--chat` for a chat-tuned model) and paste the printed entry into `inputs/models.toml`.
4. **Collect.** Clear last month's documents: `trash inputs/documents inputs/documents.csv`. Then `make collect MONTH=YYYY-MM`: `et find` lists each source's documents in `inputs/documents.csv`, then `et collect` writes them. Each source prints its count; the target is 50 per domain. To redo one source, trash its documents, then run `uv run et find --month YYYY-MM <source>` (it replaces that source's rows) and `uv run et collect --month YYYY-MM <source>`.
5. **Check the documents.** Compare each domain's count with last month's: `ls inputs/documents | cut -d_ -f1 | uniq -c` now, `git ls-tree --name-only HEAD inputs/documents/ | cut -d/ -f3 | cut -d_ -f1 | uniq -c` before. Investigate a domain short of 50. Then open ten documents across sources beside their live `url:`: each should start and end where the source does, with no navigation, banners, cookie notices, or truncation.
6. **Repair.** A source that fails or drifts gets a code fix in `src/everything_is_tokens/collect/sources/`, with a test built from a saved raw response and its expected Markdown (see `tests/test_source_*.py`). Never loosen `check()` in `collect/__init__.py`, or another source's test, to make a source pass: a checker change is its own commit, and Zach reviews it.
7. **Score.** `make all` (its cost is in `modal/README.md`), which ends with `et report`. If Modal preempts a model, run `make all` again; finished pairs are cached in `outputs/scores/`.
8. **Check the scores.** Open the five documents the models find hardest and easiest, by median cross-entropy per byte against the baseline: `uv run python -c "import pandas as pd; r = 'outputs/results/'; p = pd.read_csv(r + 'pairs.csv').merge(pd.read_csv(r + 'documents.csv'), on='doc_id'); s = (1 - p.cross_entropy / p.baseline).groupby(p.doc_id).median().sort_values(); print(s.head(), s.tail())"`. Very low suggests garbled text; very high suggests boilerplate, generated text, or text the models have already seen. Repair or drop, then `make all` again.
9. **Land.**
   - Update the README intro's two months (the models' and the documents'), `METHOD_DETAILS.md`'s document count, and `modal/README.md`'s costs if the run's cost moved. Drop `METHOD_DETAILS.md`'s note on the previous month's documents.
   - `make check`, review `git status`, and commit everything the run changed: `inputs/`, `outputs/results/`, `docs/`, the READMEs, `METHOD_DETAILS.md` and any code fixes. Push to `main`.
   - Last, `make prune` deletes the weights' Volume on Modal; the next run makes it again.

## Report

Lead with the month, the document count, and the top three models. Then: models added, sources repaired or short, documents dropped and why, Modal cost, and anything Zach must decide.
