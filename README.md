# blackbox-bpb

Estimate closed models' pretraining loss (bits per byte) from black-box API calls, calibrated well enough to trust.

Starting point: the [Anpaure Pretraining Index](https://github.com/anpaure/pretraining-index) (ANPI). Models rank one real text continuation against seven decoys; ranking skill is mapped to log-BPB through models whose loss is known.

## To-do

- Decide on v2 (new API runs): multi-family decoys, own log-prob anchors, pre-registered analysis.

## Step 0: refit ANPI v1 with a lab offset

No API calls. Uses ANPI's archived rankings at a pinned commit.

1. Each model's AUC (share of decoys ranked below the real text) and d′, with a bootstrap over source URLs.
2. Parity: AUCs, item counts, both of ANPI's fitted rulers and its leave-one-lab-out error must match upstream, or the run stops.
3. Refit the open-model ruler, `log(BPB) ~ -d′`, with a random intercept per lab. Its SD is how far a whole lab sits off the line.
4. For the 11 models in Elie Bakouch's chart: the probability each is ahead of each other, from sampling alone and with the lab offset.
5. Repeat without the code items, which have a length shortcut.

```bash
make setup   # pinned R packages (renv)
make step0   # fetches upstream data, writes results/step0/summary.md
make check   # lint + tests
make refresh # when ANPI updates: re-pin upstream to its latest main and rerun
```

`results/step0/all/all_models.png` is the chart kept in the wiki's Black-Box Perplexity Experiment note. After `make refresh`, commit the new pin and replace the wiki attachment with the new PNG.

Reading the interval plot: each interval includes its lab's unknown offset, which two models from the same lab share. So same-lab gaps (Fable 5.2 vs Fable 5) are surer than the overlapping intervals suggest; use `chart_pairs.csv` for those.

## Pilot: one document, open models (vLLM on Modal)

`make pilot DOC=<doc_id>` scores one ANPI corpus document with up to 5 open models on Modal H100s. One teacher-forced pass per model gives the log-prob of every real token; tokens roll up to whitespace words so models with different tokenizers compare. Outputs land in `pilot/results/<doc_id>/`: `tokens.csv`, `words.csv`, `models.csv` (bits per byte), and `selection.csv` (hard-but-knowable words: the median surprisal across models, among words at least one model's top guess got), and `highlights.html`.
