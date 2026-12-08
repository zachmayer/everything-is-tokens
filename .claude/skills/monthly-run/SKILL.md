---
name: monthly-run
description: Runs Everything is Tokens Benchmark's monthly update - lists and collects the documents first published in the month just ended, checks them, proposes newly eligible models, scores on Modal, and lands the results. Use when the user says "monthly run", "run December", "update the benchmark", or a month has ended since the documents' month. Do NOT use to change the score or the method (edit the code and METHOD_DETAILS.md by PR), or to add one model between runs (make calibrate, then make all).
---

# Monthly run

Every month the benchmark scores the panel on the posts Zvi Mowshowitz published on Don't Worry About the Vase in the month just ended. Code finds, fetches and converts every post. You run that code, judge what it produces, and repair it when Substack drifts.

**No model writes or edits document text, ever.** Model-written text is easier for models to predict, which is the contamination this benchmark exists to avoid. A wrong document is fixed in its collector, or dropped: delete its row from `inputs/documents.csv` and trash its file in `inputs/documents/`. Its text is never touched by hand or by an LLM.

## Steps

1. **Start.** On or after the 1st, `git pull --rebase` on `main`. MONTH is the month that just ended, as YYYY-MM.
2. **Upgrade.** Zach upgrades the packages every month: a new month's documents are all unscored, so it costs nothing extra.
   - `uv lock --upgrade` moves everything unpinned.
   - To move vLLM or transformers, change their pins in `pyproject.toml`'s `gpu` extra (and the Mac wheels' URLs beside them) and `VLLM_VERSION` / `TRANSFORMERS_VERSION` in `src/everything_is_tokens/score/__init__.py`.
   - `make check`. If the lock test fails, the scoring stack moved: bump `SCORER_VERSION` and set `GPU_PACKAGES_SHA256` to the hash the test prints.
   - December 2026's run only: first add `GPU_PACKAGES_SHA256` to `SCORING` in `src/everything_is_tokens/score/__init__.py` (Zach agreed 2026-12-01). From then on a changed hash rescores by itself, so drop the `SCORER_VERSION` bump from the bullet above, and this bullet.
   - `make modal-one` scores last month's first document with the new stack, beside its committed result.
3. **Models.** Look for open-weight releases whose weights were committed in the month before MONTH (the last run considered everything earlier) that fit one H100 or H200 in bfloat16 and that the locked vLLM runs. Base checkpoints beat chat ones. Scoring refuses a model whose weights were committed after MONTH began. Propose candidates to Zach with one line each. For each he picks, run `make calibrate NAME=short-name HF=org/name` (`ARGS='--gpu H200'` above about 32B parameters; `--chat` for a chat-tuned model; `--moe` for a mixture of experts, which its `config.json` shows by an expert count above zero; `--precision FP8`, or the release's own format, when the weights aren't bfloat16) and paste the printed entry into `inputs/models.toml`.
4. **Collect.** Clear last month's documents: `trash inputs/documents`. Then `make collect MONTH=YYYY-MM` writes the month's posts there and lists them in `inputs/documents.csv`, printing each post it skips with the reason, then its count. To redo it, trash `inputs/documents` and run it again.
5. **Check the documents.** Compare the count with the month's posts in the [archive](https://thezvi.substack.com/archive), and account for each post skipped. Then open five documents beside their live `url:`: each should start and end where the post does, keep its quotes, lists and links, and have no navigation, banners, subscribe buttons, or truncation.
6. **Repair.** When collecting fails or drifts, fix the code in `src/everything_is_tokens/collect/substack.py`, with a test built from a saved raw response and its expected Markdown (see `tests/test_collect.py`). A post skipped for an embed of a kind not in `EMBEDS`: add the kind, with a test, if it holds none of the author's text; if it does, bring it to Zach. A table Markdown can't hold fails `make collect`, after it has written the other posts: fix the conversion in `collect/markdown.py`, and collect again. Never loosen `rejection()` in `collect/item.py` to make a post pass: a checker change is its own commit, and Zach reviews it.
7. **Score.** `make all` (its cost is in `modal/README.md`), which ends with `et report`. If Modal preempts a model, run `make all` again; finished pairs are cached in `outputs/scores/`.
8. **Check the scores.** Open the five documents the models find hardest and easiest, by median cross-entropy per byte against the baseline: `uv run python -c "import pandas as pd; r = 'outputs/results/'; p = pd.read_csv(r + 'pairs.csv').merge(pd.read_csv(r + 'documents.csv'), on='doc_id'); s = (1 - p.cross_entropy / p.baseline).groupby(p.doc_id).median().sort_values(); print(s.head(), s.tail())"`. Very low suggests garbled text; very high suggests boilerplate, generated text, or text the models have already seen. Repair or drop, then `make all` again.
9. **Land.**
   - Update the README's sentence on the models' month and the posts' month and count, `METHOD_DETAILS.md`'s count and sizes of the posts, and the figures in `modal/README.md` (cost) and `outputs/README.md` (sizes) if they moved.
   - `METHOD_DETAILS.md`'s blind read, quoted and link shares and baseline costs were measured once, on November 2026's posts, and say so: leave them unless Zach asks for a new measurement.
   - `outputs/results/hard-words.md` lists November 2026's posts. Trash it, and drop its links from `METHOD_DETAILS.md` and `outputs/README.md`, unless the Shannon Game's code has made the new month's.
   - `make check`, review `git status`, and commit everything the run changed: `inputs/`, `outputs/results/`, `docs/`, the READMEs, `METHOD_DETAILS.md` and any code fixes. Push to `main`.
   - Last, `make prune` deletes the weights' Volume on Modal; the next run makes it again.

## Report

Lead with the month, the document count, and the top three models. Then: models added, posts skipped and why, repairs to the collector, Modal cost, and anything Zach must decide.
