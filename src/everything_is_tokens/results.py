"""outputs/results/, the README's ranking and the domain page, from the cached scores. analysis.py turns
one (document, model) pair into numbers; everything here is a pandas aggregate of those pairs."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

from everything_is_tokens import analysis, inputs
from everything_is_tokens.chart import cost_chart, heatmap
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import cache, gpu_usd_per_hour

RESULTS = Path("outputs/results")
README = Path("README.md")
PAGE_TEMPLATE = Path(__file__).with_name("domains.html")
PAGE = Path("docs/index.html")  # GitHub Pages serves docs/ from main
START, END = "<!-- results:start -->", "<!-- results:end -->"
PAIR_COLUMNS = ["doc_id", "model", "score", "cross_entropy", "baseline", "seconds"]


def report() -> None:
    """Write pairs.csv, models.csv, the cost chart and the domain heat map to outputs/results/, the
    ranking into README.md, and the sortable domain page to docs/index.html."""
    models, documents = inputs.load()
    month = documents[0].published[:7]  # inputs.load checked that every document shares it
    scored = pairs(models, documents)
    ranked = model_table(scored, models)
    labels = {model.name: model.name if model.base else f"{model.name} (chat)" for model in models}
    domains = domain_table(scored).loc[ranked.index]

    RESULTS.mkdir(exist_ok=True)
    scored[PAIR_COLUMNS].to_csv(RESULTS / "pairs.csv", index=False)
    ranked.reset_index(names="model").to_csv(RESULTS / "models.csv", index=False)
    cost_chart(ranked.rename(index=labels), RESULTS / "cost_vs_score.svg")
    heatmap(
        domains.rename(index=labels),
        f"Score by domain: {len(documents)} documents first published in {month}. Each column runs from its"
        " lowest score (white) to its highest (blue); its best is bold.",
        RESULTS / "domains.svg",
    )
    block = ranking(ranked, labels) + tied(ties(scored, list(ranked.index)))
    README.write_text(replace_table(README.read_text(encoding="utf-8"), block), encoding="utf-8")
    PAGE.parent.mkdir(exist_ok=True)
    PAGE.write_text(domain_page(domains, models, len(documents), month), encoding="utf-8")


def pairs(models: list[Model], documents: list[Document]) -> pd.DataFrame:
    """One row per (document, model): its score, its cross-entropy per byte and the baseline's, and its
    timing. Raises, naming them, if any pair has no current cached score."""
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
                    "domain": document.doc_id.split("_")[0],
                    "model": model.name,
                    "score": analysis.score(cross_entropy, baseline),
                    "cross_entropy": cross_entropy,
                    "baseline": baseline,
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


def pooled(pairs: pd.DataFrame, by: str | list[str]) -> pd.Series:
    """Each group's score: 1 - its mean cross-entropy / its mean baseline, every document weighing the
    same (McFadden's pseudo-R2, pooled)."""
    means = pairs.groupby(by)[["cross_entropy", "baseline"]].mean()
    return 1 - means["cross_entropy"] / means["baseline"]  # analysis.score, over the group's means


def model_table(pairs: pd.DataFrame, models: list[Model]) -> pd.DataFrame:
    """One row per model, best first: its score, mean cross-entropy, documents, GPU seconds and cost.
    A model's load time is the median over its loads (one per run). usd is the month's run: one load
    and every document. usd_per_1000 is one load and 1,000 documents at the month's mean time each."""
    by_model = pairs.groupby("model")
    table = pd.DataFrame(
        {
            "score": pooled(pairs, "model"),
            "cross_entropy": by_model["cross_entropy"].mean(),
            "documents": by_model.size(),
            "load_seconds": pairs.drop_duplicates("call_id").groupby("model")["call_load_seconds"].median(),
            "scoring_seconds": by_model["seconds"].sum(),
        }
    )
    usd_per_hour = pd.Series({model.name: gpu_usd_per_hour(model.gpu) for model in models})
    table["usd"] = (table["load_seconds"] + table["scoring_seconds"]) * usd_per_hour / 3600
    per_1000 = table["load_seconds"] + 1000 * table["scoring_seconds"] / table["documents"]
    table["usd_per_1000"] = per_1000 * usd_per_hour / 3600
    return table.sort_values("score", ascending=False)


def domain_table(pairs: pd.DataFrame) -> pd.DataFrame:
    """Each model's score overall and in each domain, one row per model."""
    table = pooled(pairs, ["model", "domain"]).unstack("domain")
    table.columns = [str(domain).capitalize() for domain in table.columns]
    table.insert(0, "Overall", pooled(pairs, "model"))
    return table


def ranking(table: pd.DataFrame, labels: dict[str, str]) -> str:
    """The README's ranking, best first, as a Markdown table."""
    shown = pd.DataFrame(
        {
            "Rank": range(1, len(table) + 1),
            "Model": [labels[name] for name in table.index],
            "Score": table["score"].map("{:.3f}".format).to_numpy(),
            "Cost per 1,000 documents": table["usd_per_1000"].map("${:.2f}".format).to_numpy(),
        }
    )
    return shown.to_markdown(index=False, colalign=("right", "left", "right", "right"), disable_numparse=True)


def ties(pairs: pd.DataFrame, order: list[str], resamples: int = 10_000) -> list[int]:
    """The ranks (counting from 1) whose score difference from the next rank down has a 95% interval
    that includes 0, by a paired bootstrap that resamples the documents with replacement. It treats
    documents as independent, though several come from one source."""
    entropy = pairs.pivot(index="doc_id", columns="model", values="cross_entropy")[order].to_numpy()
    baseline = pairs.groupby("doc_id")["baseline"].first().to_numpy()
    rng = np.random.default_rng(0)
    scores = np.concatenate(
        [  # 1,000 resamples at a time keeps the (resamples x documents x models) array small
            1 - entropy[draws].mean(axis=1) / baseline[draws].mean(axis=1)[:, None]
            for draws in (
                rng.integers(len(baseline), size=(1000, len(baseline))) for _ in range(resamples // 1000)
            )
        ]
    )
    low, high = np.percentile(scores[:, :-1] - scores[:, 1:], [2.5, 97.5], axis=0)
    return [rank for rank, (lo, hi) in enumerate(zip(low, high, strict=True), start=1) if lo <= 0 <= hi]


def tied(ranks: list[int]) -> str:
    """The README's sentence naming the tied neighbors, if any."""
    if not ranks:
        return ""
    pairs = [f"{rank}\u2013{rank + 1}" for rank in ranks]
    listed = pairs[0] if len(pairs) == 1 else ", ".join(pairs[:-1]) + f" and {pairs[-1]}"
    return (
        f"\n\nFor ranks {listed}, the 95% interval of the score difference includes zero (a bootstrap over"
        " the documents, 10,000 resamples), so those neighbors may be in either order."
    )


def replace_table(readme: str, table: str) -> str:
    """The README with the text between its results markers replaced by table."""
    before, rest = readme.split(START)
    _, after = rest.split(END)
    return f"{before}{START}\n{table}\n{END}{after}"


def domain_page(domains: pd.DataFrame, models: list[Model], documents: int, month: str) -> str:
    """The sortable domain page: the template with the scores filled in."""
    base = {model.name: model.base for model in models}
    data = {
        "month": month,
        "documents": documents,
        "columns": list(domains.columns),
        "models": [
            {"name": name, "base": base[name], "scores": row}
            for name, row in zip(domains.index, domains.to_numpy().tolist(), strict=True)
        ],
    }
    return PAGE_TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(data))
