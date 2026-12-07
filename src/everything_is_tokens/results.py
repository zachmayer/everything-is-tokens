"""outputs/results/, the README's ranking and the domain page, from the cached scores. analysis.py turns
one (document, model) pair into numbers; everything here is a pandas aggregate of those pairs."""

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
PAGE_TEMPLATE = Path(__file__).with_name("page.html")
PAGE = Path("docs/index.html")  # GitHub Pages serves docs/ from main
# For all documents, and each domain when there are several: <key>.svg against cost (all.svg is the
# README's), <key>-size.svg against size
CHARTS = Path("docs/charts")
EXAMPLE_MODEL = "apertus-8b"  # make one's default; its score of the first document goes in git as an example
START, END = "<!-- results:start -->", "<!-- results:end -->"
PAIR_COLUMNS = ["doc_id", "model", "cross_entropy", "seconds"]
DOCUMENT_COLUMNS = ["doc_id", "domain", "bytes", "baseline"]


def report() -> None:
    """Write documents.csv, pairs.csv, models.csv and example_score.json (one pair's raw scores, as
    outputs/scores/ keeps them) to outputs/results/, the ranking into README.md, and the domain page
    (docs/index.html) with a cost chart and a size chart for each of its views (docs/charts/)."""
    models, documents = inputs.load()
    month = documents[0].published[:7]  # inputs.load checked that every document shares it
    scored = pairs(models, documents)
    labels = {model.name: model.name if model.base else f"{model.name} (chat)" for model in models}
    tables = views(scored, models)

    RESULTS.mkdir(exist_ok=True)
    scored.drop_duplicates("doc_id")[DOCUMENT_COLUMNS].to_csv(RESULTS / "documents.csv", index=False)
    scored[PAIR_COLUMNS].to_csv(RESULTS / "pairs.csv", index=False)
    (example,) = [model for model in models if model.name == EXAMPLE_MODEL]
    record = cache.cached(documents[0], example)
    (RESULTS / "example_score.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    tables["all"].reset_index(names="model").to_csv(RESULTS / "models.csv", index=False)
    README.write_text(
        replace_table(README.read_text(encoding="utf-8"), ranking(tables["all"], labels)), encoding="utf-8"
    )
    CHARTS.mkdir(parents=True, exist_ok=True)
    # the chart's labels drop "-base" (only chat models are marked) to leave room in its crowded middle
    short = {model.name: labels[model.name].replace("-base", "", 1) for model in models}
    for key, table in tables.items():
        frontier_chart(table.rename(index=short), "usd_per_1000", CHARTS / f"{key}.svg")
        frontier_chart(table.rename(index=short), "size_gb", CHARTS / f"{key}-size.svg")
    PAGE.write_text(domain_page(tables, scored, models, month), encoding="utf-8")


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


def pooled(pairs: pd.DataFrame, by: str | list[str]) -> pd.Series:
    """Each group's score: 1 - its mean cross-entropy / its mean baseline, every document weighing the
    same (McFadden's pseudo-R2, pooled)."""
    means = pairs.groupby(by)[["cross_entropy", "baseline"]].mean()
    return 1 - means["cross_entropy"] / means["baseline"]


def model_table(pairs: pd.DataFrame, models: list[Model]) -> pd.DataFrame:
    """One row per model, best first: its score, mean cross-entropy, documents, GPU seconds, cost and size.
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
    table["size_gb"] = pd.Series({model.name: model.size_gb for model in models})
    return table.sort_values("score", ascending=False)


def views(pairs: pd.DataFrame, models: list[Model]) -> dict[str, pd.DataFrame]:
    """The model table, with each model's rank range, for all the documents ("all") and, when they span
    more than one domain, for each domain's documents alone: a lone domain's table would repeat "all"."""
    subsets = {"all": pairs}
    if pairs["domain"].nunique() > 1:
        subsets |= {str(domain): group for domain, group in pairs.groupby("domain")}
    tables = {}
    for key, subset in subsets.items():
        table = model_table(subset, models)
        table["rank_low"], table["rank_high"] = rank_ranges(subset, list(table.index))
        tables[key] = table
    return tables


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
    replacement within each domain, every model scored on the same draws): (low, high), the same when
    every resample agrees. Within a draw every model shares the baseline, so the lowest summed
    cross-entropy is the best score. It treats documents as independent, though several come from one
    source."""
    entropy = pairs.pivot(index="doc_id", columns="model", values="cross_entropy")[order]
    domains = pairs.groupby("doc_id")["domain"].first().loc[entropy.index].to_numpy()
    rng = np.random.default_rng(0)
    loss = np.zeros((resamples, len(order)))
    for domain in sorted(set(domains)):  # every resample keeps each domain's document count
        rows = np.flatnonzero(domains == domain)
        draws = rows[rng.integers(len(rows), size=(resamples, len(rows)))]
        loss += entropy.to_numpy()[draws].sum(axis=1)
    ranks = loss.argsort(axis=1).argsort(axis=1) + 1
    low, high = np.quantile(ranks, [0.025, 0.975], axis=0, method="inverted_cdf")
    return low.astype(int).tolist(), high.astype(int).tolist()


def replace_table(readme: str, table: str) -> str:
    """The README with the text between its results markers replaced by table."""
    before, rest = readme.split(START)
    _, after = rest.split(END)
    return f"{before}{START}\n{table}\n{END}{after}"


def domain_page(tables: dict[str, pd.DataFrame], pairs: pd.DataFrame, models: list[Model], month: str) -> str:
    """The domain page: the template with each view's ranking filled in, and for its Custom view each
    domain's means, from which the page recomputes the All table's numbers under any domain weights.
    Numbers go in unrounded; the page rounds them as the README does."""
    chat = {model.name: not model.base for model in models}
    documents = pairs.drop_duplicates("doc_id").groupby("domain")
    means = pairs.groupby(["model", "domain"])[["cross_entropy", "seconds"]].mean()
    domains = [str(domain) for domain in documents.groups]
    views = [
        {
            "key": key,
            "label": "All" if key == "all" else key.capitalize(),
            "documents": int(table["documents"].iloc[0]),
            "rows": [
                {
                    "rank": rank_label(int(low), int(high)),
                    "model": str(name),
                    "chat": chat[str(name)],
                    "score": float(score),
                    "cross_entropy": float(cross_entropy),
                    "usd": float(usd),
                    "size_gb": float(size_gb),
                }
                for name, low, high, score, cross_entropy, usd, size_gb in zip(
                    table.index,
                    table["rank_low"],
                    table["rank_high"],
                    table["score"],
                    table["cross_entropy"],
                    table["usd_per_1000"],
                    table["size_gb"],
                    strict=True,
                )
            ],
        }
        for key, table in tables.items()
    ]
    custom = {
        "domains": [
            {
                "key": domain,
                "label": domain.capitalize(),
                "documents": int(documents.size()[domain]),
                "baseline": float(documents["baseline"].mean()[domain]),
            }
            for domain in domains
        ],
        "models": [
            {
                "model": model.name,
                "chat": not model.base,
                "load_seconds": float(tables["all"].loc[model.name, "load_seconds"]),
                "usd_per_hour": gpu_usd_per_hour(model.gpu),
                "size_gb": model.size_gb,
                "cross_entropy": {d: float(means.loc[(model.name, d), "cross_entropy"]) for d in domains},
                "seconds": {d: float(means.loc[(model.name, d), "seconds"]) for d in domains},
            }
            for model in models
        ],
    }
    data = {"month": month, "views": views, "custom": custom}
    return PAGE_TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(data))
