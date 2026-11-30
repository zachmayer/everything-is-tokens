---
name: monthly-run
description: Runs Zach Bench's monthly update - collects the documents first published in the month just ended, audits them against last month's, proposes newly eligible models, scores on Modal, and lands the results. Use when the user says "monthly run", "run December", "update the benchmark", or a month has ended since the documents' month. Do NOT use to change the score or the method (edit the code and docs/method.md by PR), or to add one model between runs (make calibrate, then make).
---

# Monthly run

Every month the benchmark scores the panel on documents first published in the month just ended. Code fetches and converts every document. You run that code, judge what it produces, and repair it when a source drifts.

**No model writes or edits document text, ever.** Model-written text is easier for models to predict, which is the contamination this benchmark exists to avoid. A wrong document is fixed in its collector, or dropped (`trash` the file); its text is never touched by hand or by an LLM.

## Steps

1. **Start.** On or after the 1st, `git pull --rebase` on `main`. MONTH is the month that just ended, as YYYY-MM.
2. **Models.** Look for open-weight releases since the last run that fit one H100 or H200 in bfloat16 and that the pinned vLLM runs (`src/blackbox_bpb/modal-requirements.txt`). Base checkpoints beat chat ones. A model's weights must be committed before MONTH began; `make report` refuses one that isn't. Propose candidates to Zach with one line each; for each he picks, `make calibrate NAME=short-name HF=org/name` (`ARGS='--gpu H200'` above about 32B parameters; `make help` lists the other flags) and paste the printed entry into `inputs/models.toml`. Upgrading vLLM or transformers rescores everything: Zach's call.
3. **Collect.** `make collect MONTH=YYYY-MM`. Each source prints its count per domain; the target is 50. Rerun one source with `SOURCES=name`.
4. **Audit the documents.** `make audit` compares each source's count and median size with last month's (git `HEAD`). Investigate a domain short of 50 or a median that moved by a third. Then open ten documents across sources beside their live `url:`: each should start and end where the source does, with no navigation, banners, cookie notices, or truncation.
5. **Repair.** A source that fails or drifts gets a code fix in `src/blackbox_bpb/sources/`, with a test built from a saved raw response and its expected Markdown (see `tests/test_source_*.py`). Never loosen `check()` in `collect.py`, or another source's test, to make a source pass: a checker change is its own commit, and Zach reviews it.
6. **Score.** `make` (Modal GPUs, about $20 for the panel). If Modal preempts a model, run `make` again; finished pairs are cached in `outputs/scores/`.
7. **Audit the scores.** `make audit` again: it now lists the five lowest- and highest-scoring documents. Very low suggests garbled text; very high suggests boilerplate, generated text, or text the models have already seen. Open each; repair or drop, then `make` again.
8. **Land.** `make check`, then commit `inputs/`, `outputs/results/` and `README.md`, and push to `main`. Republish the domain page: the Artifact tool's publish of `outputs/results/domains.html` with `url` https://claude.ai/artifact/GDMTPQV8o1sdswY6u8XZ3B (the README's "Scores by domain" link).

## Report

Lead with the month, the document count, and the top three models. Then: models added, sources repaired or short, documents dropped and why, Modal cost, and anything Zach must decide.
