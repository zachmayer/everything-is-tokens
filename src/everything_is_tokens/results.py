"""outputs/results/, the README's ranking and its chart, from the cached scores. analysis.py turns one
(document, model) pair into numbers; everything here is a pandas aggregate of those pairs."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

from everything_is_tokens import analysis, inputs
from everything_is_tokens.chart import frontier_chart
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import cache, gpu_usd_per_hour

RESULTS = Path("outputs/results")
README = Path("README.md")
CHART = Path("docs/charts/all.svg")  # the README's: each model's score against its cost
EXAMPLE_MODEL = "apertus-8b"  # make one's default; its score of the first document goes in git as an example
START, END = "<!-- results:start -->", "<!-- results:end -->"
PAIR_COLUMNS = ["doc_id", "model", "cross_entropy", "seconds"]
DOCUMENT_COLUMNS = ["doc_id", "domain", "bytes", "baseline"]


def report() -> None:
    """Write documents.csv, pairs.csv, models.csv and example_score.json (one pair's raw scores, as
    outputs/scores/ keeps them) to outputs/results/, the ranking into README.md, and the README's chart
    of score against cost (docs/charts/all.svg)."""
    models, documents = inputs.load()
    scored = pairs(models, documents)
    labels = {model.name: model.name if model.base else f"{model.name} (chat)" for model in models}
    table = model_table(scored, models)
    table["rank_low"], table["rank_high"] = rank_ranges(scored, list(table.index))

    RESULTS.mkdir(exist_ok=True)
    scored.drop_duplicates("doc_id")[DOCUMENT_COLUMNS].to_csv(RESULTS / "documents.csv", index=False)
    scored[PAIR_COLUMNS].to_csv(RESULTS / "pairs.csv", index=False)
    (example,) = [model for model in models if model.name == EXAMPLE_MODEL]
    record = cache.cached(documents[0], example)
    (RESULTS / "example_score.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    table.reset_index(names="model").to_csv(RESULTS / "models.csv", index=False)
    README.write_text(
        replace_table(README.read_text(encoding="utf-8"), ranking(table, labels)), encoding="utf-8"
    )
    CHART.parent.mkdir(parents=True, exist_ok=True)
    # the chart's labels drop "-base" (only chat models are marked) to leave room in its crowded middle
    short = {model.name: labels[model.name].replace("-base", "", 1) for model in models}
    frontier_chart(table.rename(index=short), "usd_per_1000", CHART)


def pairs(models: list[Model], documents: list[Document]) -> pd.DataFrame:
    """One row per (document, model): the document's domain, bytes and baseline cross-entropy per byte,
    the model's cross-entropy per byte, and its timing. Raises, naming them, if any pair has no current
    cached score."""
    rows, unscored = [], []
    for document in documents:
        baseline = analysis.baseline_cross_entropy(document.text)
        for model in models:
            record = cache.cached(document, model)
            if record is None:
                unscored.append(f"{document.doc_id} x {model.name}")
                continue
            cross_entropy = analysis.cross_entropy(document.text, record["logprob"])
            rows.append(
                {
                    "doc_id": document.doc_id,
                    "domain": document.domain,
                    "bytes": len(document.text.encode("utf-8")),
                    "baseline": baseline,
                    "model": model.name,
                    "cross_entropy": cross_entropy,
                    "seconds": record["seconds"],
                    "call_id": record["call_id"],
                    "call_load_seconds": record["call_load_seconds"],
                }
            )
    if unscored:
        msg = (
            f"{len(unscored)} pairs have no score in outputs/scores/, for example {', '.join(unscored[:3])}. "
            "Score them first: make all (Modal) or et score (your GPU)."
        )
        raise ValueError(msg)
    return pd.DataFrame(rows)


def pooled(pairs: pd.DataFrame) -> pd.DataFrame:
    """Each model on all the documents as one text: its score, 1 - its total loss / the baseline's total
    loss (McFadden's pseudo-R2, pooled), and its cross-entropy per byte, total loss / total bytes. A long
    document counts for more than a short one."""
    nats = pairs[["cross_entropy", "baseline"]].mul(pairs["bytes"], axis=0)  # each pair's loss, not per byte
    totals = nats.assign(bytes=pairs["bytes"]).groupby(pairs["model"]).sum()
    return pd.DataFrame(
        {
            "score": 1 - totals["cross_entropy"] / totals["baseline"],
            "cross_entropy": totals["cross_entropy"] / totals["bytes"],
        }
    )


def model_table(pairs: pd.DataFrame, models: list[Model]) -> pd.DataFrame:
    """One row per model, best first: its score and cross-entropy per byte over all the documents as one
    text, documents, GPU seconds, cost and size. A model's load time is the median over its loads (one
    per run). usd is the month's run: one load and every document. usd_per_1000 is one load and 1,000
    documents at the month's mean time each."""
    by_model = pairs.groupby("model")
    table = pooled(pairs).assign(
        documents=by_model.size(),
        load_seconds=pairs.drop_duplicates("call_id").groupby("model")["call_load_seconds"].median(),
        scoring_seconds=by_model["seconds"].sum(),
    )
    usd_per_hour = pd.Series({model.name: gpu_usd_per_hour(model.gpu) for model in models})
    table["usd"] = (table["load_seconds"] + table["scoring_seconds"]) * usd_per_hour / 3600
    per_1000 = table["load_seconds"] + 1000 * table["scoring_seconds"] / table["documents"]
    table["usd_per_1000"] = per_1000 * usd_per_hour / 3600
    table["size_gb"] = pd.Series({model.name: model.size_gb for model in models})
    return table.sort_values("score", ascending=False)


def rank_label(low: int, high: int) -> str:
    """A rank range as the tables show it: "3", or "4\u20135" when resamples disagree."""
    return f"{low}" if low == high else f"{low}\u2013{high}"


def ranking(table: pd.DataFrame, labels: dict[str, str]) -> str:
    """The README's ranking, best first, as a Markdown table."""
    shown = pd.DataFrame(
        {
            "Rank": [
                rank_label(low, high) for low, high in zip(table["rank_low"], table["rank_high"], strict=True)
            ],
            "Model": [labels[name] for name in table.index],
            "Score": table["score"].map("{:.3f}".format).to_numpy(),
            "Cost per 1,000 documents": table["usd_per_1000"].map("${:.2f}".format).to_numpy(),
        }
    )
    return shown.to_markdown(index=False, colalign=("right", "left", "right", "right"), disable_numparse=True)


def rank_ranges(
    pairs: pd.DataFrame, order: list[str], resamples: int = 10_000
) -> tuple[list[int], list[int]]:
    """Each model's rank as the middle 95% of its ranks over bootstrap resamples (documents drawn with
    replacement within each domain, every model scored on the same draws, as one text): (low, high), the
    same when every resample agrees. Within a draw every model shares the documents, so the lowest total
    loss is the best score. It treats documents as independent, though several come from one source."""
    nats = pairs.assign(nats=pairs["cross_entropy"] * pairs["bytes"])  # each pair's loss, not per byte
    document_loss = nats.pivot(index="doc_id", columns="model", values="nats")[order]
    domains = pairs.groupby("doc_id")["domain"].first().loc[document_loss.index].to_numpy()
    rng = np.random.default_rng(0)
    loss = np.zeros((resamples, len(order)))
    for domain in sorted(set(domains)):  # every resample keeps each domain's document count
        rows = np.flatnonzero(domains == domain)
        draws = rows[rng.integers(len(rows), size=(resamples, len(rows)))]
        loss += document_loss.to_numpy()[draws].sum(axis=1)
    ranks = loss.argsort(axis=1).argsort(axis=1) + 1
    low, high = np.quantile(ranks, [0.025, 0.975], axis=0, method="inverted_cdf")
    return low.astype(int).tolist(), high.astype(int).tolist()


def replace_table(readme: str, table: str) -> str:
    """The README with the text between its results markers replaced by table."""
    before, rest = readme.split(START)
    _, after = rest.split(END)
    return f"{before}{START}\n{table}\n{END}{after}"
