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
CHART = Path("docs/charts/all.svg")  # the README's: each model's score against its size
EXAMPLE_MODEL = "apertus-8b"  # make one's default; its score of the first document goes in git as an example
START, END = "<!-- results:start -->", "<!-- results:end -->"
PAIR_COLUMNS = ["doc_id", "model", "cross_entropy", "seconds"]
DOCUMENT_COLUMNS = ["doc_id", "domain", "bytes", "baseline"]


def report() -> None:
    """Write documents.csv, pairs.csv, models.csv and example_score.json (one pair's raw scores, as
    outputs/scores/ keeps them) to outputs/results/, the ranking into README.md, and the README's chart
    of score against size (docs/charts/all.svg)."""
    models, documents = inputs.load()
    scored = pairs(models, documents)
    labels = {model.name: model.name if model.base else f"{model.name} (chat)" for model in models}
    table = model_table(scored, models)
    ranked = f"{ranking(table, labels)}\n\n{swap_note(pooled_swap_gap(scored, list(table.index)))}"

    RESULTS.mkdir(exist_ok=True)
    scored.drop_duplicates("doc_id")[DOCUMENT_COLUMNS].to_csv(RESULTS / "documents.csv", index=False)
    scored[PAIR_COLUMNS].to_csv(RESULTS / "pairs.csv", index=False)
    (example,) = [model for model in models if model.name == EXAMPLE_MODEL]
    record = cache.cached(documents[0], example)
    (RESULTS / "example_score.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    table.reset_index(names="model").to_csv(RESULTS / "models.csv", index=False)
    README.write_text(replace_table(README.read_text(encoding="utf-8"), ranked), encoding="utf-8")
    CHART.parent.mkdir(parents=True, exist_ok=True)
    # the chart's labels drop "-base" (only chat models are marked) to leave room in its crowded middle;
    # a point's title has the room for the name the table shows
    short = {model.name: labels[model.name].replace("-base", "", 1) for model in models}
    frontier_chart(table.assign(label=table.index.map(labels)).rename(index=short), CHART)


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
    text, documents, GPU seconds, cost, size, precision and whether it is a mixture of experts. A model's
    load time is the median over its loads (one per run). usd is the month's run: one load and every
    document. usd_per_1000 is one load and 1,000 documents at the month's mean time each."""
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
    table["precision"] = pd.Series({model.name: model.precision for model in models})
    table["moe"] = pd.Series({model.name: model.moe for model in models})
    return table.sort_values("score", ascending=False)


def ranking(table: pd.DataFrame, labels: dict[str, str]) -> str:
    """The README's ranking, best first, as a Markdown table."""
    shown = pd.DataFrame(
        {
            "Rank": range(1, len(table) + 1),
            "Model": [labels[name] for name in table.index],
            "Score": table["score"].map("{:.3f}".format).to_numpy(),
            "Size (GB)": table["size_gb"].map("{:.1f}".format).to_numpy(),
            "Cost per 1,000 documents": table["usd_per_1000"].map("${:.2f}".format).to_numpy(),
            "Precision": table["precision"].to_numpy(),
            "Mixture of experts": table["moe"].map({True: "Yes", False: "No"}).to_numpy(),
        }
    )
    aligned = ("right", "left", "right", "right", "right", "left", "left")
    return shown.to_markdown(index=False, colalign=aligned, disable_numparse=True)


def swap_gap(numerators: pd.DataFrame, denominators: pd.Series) -> float:
    """How close in score two models must be for another month's documents to plausibly swap them: twice
    the standard error of the score gap between neighbours in the ranking, the median over the neighbouring
    pairs. Documents are the unit, treated as independent.

    A score is a ratio of totals over the documents: a model's loss over the baseline's, say, or its points
    over its questions. numerators has a row per document and a column per model, best first; denominators
    has a value per document. A gap between two scores is such a ratio too, so its error comes from the
    ratio's linearized residuals: how far each document's difference is from its share of the gap."""
    total = denominators.sum()
    # [document, pair]: the worse neighbour's numerator less the better's
    difference = np.diff(numerators.to_numpy(), axis=1)
    residual = difference - np.outer(denominators.loc[numerators.index], difference.sum(axis=0) / total)
    documents = len(numerators)
    error = np.sqrt(documents / (documents - 1) * (residual**2).sum(axis=0)) / total
    return float(2 * np.median(error))


def pooled_swap_gap(pairs: pd.DataFrame, order: list[str]) -> float:
    """The swap gap of the pooled score, with the models in order, best first."""
    by_pair = pairs.set_index(["doc_id", "model"])
    loss = (by_pair["cross_entropy"] * by_pair["bytes"]).unstack()
    baseline = (by_pair["baseline"] * by_pair["bytes"]).unstack()  # the same for every model
    return swap_gap(loss[order], baseline[order[0]])


def swap_note(gap: float) -> str:
    """The sentence under the README's ranking: the swap gap, to one significant figure."""
    about = np.format_float_positional(gap, precision=1, unique=False, fractional=False, trim="-")
    return (
        f"Models within about {about} of each other could swap on another month's posts: "
        "the ranking is noisy."
    )


def replace_table(readme: str, ranked: str) -> str:
    """The README with the text between its results markers replaced by ranked: the ranking and its note."""
    before, rest = readme.split(START)
    _, after = rest.split(END)
    return f"{before}{START}\n{ranked}\n{END}{after}"
