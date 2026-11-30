"""bpb score: score uncached (document, model) pairs on Modal. bpb report: outputs/results/ and the
README tables. bpb collect: a month's documents. bpb calibrate: a new model's models.toml entry."""

import csv
import importlib
import json
import re
import statistics
import tempfile
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import click
import modal

from blackbox_bpb import analysis, remote
from blackbox_bpb.chart import cost_chart
from blackbox_bpb.collect import check, doc_id, write
from blackbox_bpb.inputs import (
    CALIBRATION,
    CALIBRATIONS,
    DOCUMENTS,
    MODEL_KEYS,
    MODELS,
    RESULTS,
    Document,
    Model,
    cached_score,
    check_fresh,
    is_scored,
    parse_models,
    read_document,
    read_documents,
    score_path,
)
from blackbox_bpb.remote import TextResult

PAIR_COLUMNS = ["doc_id", "model", "score", "cross_entropy", "baseline", "seconds"]
MODEL_COLUMNS = [
    "model",
    "score",
    "cross_entropy",
    "documents",
    "load_seconds",
    "scoring_seconds",
    "usd",
    "usd_per_document",
]
README = Path("README.md")
TABLE_START, TABLE_END = "<!-- results:start -->", "<!-- results:end -->"


@click.group()
def main() -> None:
    """Log loss of open models on fresh documents."""


@main.command()
def score() -> None:
    """Score every (document, model) pair not yet in outputs/scores/. New weights download first on CPU-only
    containers; then one GPU container per model, all at once, each document's scores written as it
    finishes. A model that fails leaves the others' scores in place."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
    fresh(documents, models)
    todo = {
        model: missing
        for model in models
        if (missing := [doc for doc in documents if not is_scored(doc, model)])
    }
    if not todo:
        click.echo("Every pair is already scored.")
        return
    with modal.enable_output(), remote.app.run():
        fetched = remote.fetch.map([model.spec for model in todo], return_exceptions=True)
        failed: dict[Model, BaseException] = {
            model: result
            for model, result in zip(todo, fetched, strict=True)
            if isinstance(result, BaseException)
        }
        with ThreadPoolExecutor(max_workers=len(todo)) as pool:
            futures = {
                pool.submit(score_model, model, docs): model
                for model, docs in todo.items()
                if model not in failed
            }
            failed |= {futures[future]: error for future in futures if (error := future.exception())}
    if failed:
        raise click.ClickException(
            "Models failed:\n" + "\n".join(f"{model.name}: {error!r}" for model, error in failed.items())
        )


def score_model(model: Model, documents: list[Document]) -> None:
    call = remote.score.with_options(gpu=model.gpu)
    for result in call.remote_gen(model.spec, [doc.text for doc in documents]):
        write_score(model, documents[result["index"]], result)
        click.echo(f"{model.name}: {documents[result['index']].doc_id} ({result['seconds']:.1f} s)")


@main.command()
@click.argument("source")
@click.option("--month", required=True, help="YYYY-MM: only documents first published that month.")
@click.option("--limit", type=int, required=True, help="Most documents to write per domain.")
def collect(source: str, month: str, limit: int) -> None:
    """Write up to LIMIT documents per domain from SOURCE's MONTH to inputs/documents/, replacing SOURCE's
    documents from any earlier run once the new ones are written. SOURCE names a module in
    blackbox_bpb.sources; its DOMAINS lists the domains it serves."""
    module = importlib.import_module(f"blackbox_bpb.sources.{source}")
    DOCUMENTS.mkdir(exist_ok=True)
    written = {domain: [] for domain in module.DOMAINS}
    for item in module.collect(month, limit):
        if len(written[item.domain]) == limit:
            continue
        if (reason := check(item, month)) is not None:
            click.echo(f"skip {item.url}: {reason}")
            continue
        if DOCUMENTS / f"{doc_id(item)}.md" in written[item.domain]:
            click.echo(f"skip {item.url}: already written")
            continue
        written[item.domain].append(path := write(item, DOCUMENTS))
        click.echo(f"wrote {path}")
        if all(len(paths) == limit for paths in written.values()):
            break
    kept = {path for paths in written.values() for path in paths}
    for domain in module.DOMAINS:
        for stale in set(DOCUMENTS.glob(f"{domain}_{source}_*.md")) - kept:
            stale.unlink()
            click.echo(f"removed {stale}")
    click.echo(f"{source}: " + ", ".join(f"{len(paths)} {domain}" for domain, paths in written.items()))


@main.command()
@click.argument("name")
@click.argument("hf")
@click.option("--revision", help="A commit of the Hugging Face repo; default: its latest.")
@click.option("--gpu", default="H100!", show_default=True, help="A Modal GPU string.")
@click.option("--trust-remote-code", is_flag=True, help="Run the repo's own model code.")
@click.option("--chat", is_flag=True, help="A chat-tuned model rather than a pretrained base.")
def calibrate(  # noqa: PLR0913 -- one parameter per command-line option
    name: str, hf: str, revision: str | None, gpu: str, *, trust_remote_code: bool, chat: bool
) -> None:
    """Pick a model's start token: the one giving inputs/calibrations/calibration.md the lowest cross-entropy.
    Writes every candidate's loss and the weights' commit date to inputs/calibrations/<name>.json and prints
    the models.toml entry to paste."""
    revision = revision or latest_revision(hf)
    spec = remote.ModelSpec(
        hf=hf, revision=revision, gpu=gpu, start_token=None, trust_remote_code=trust_remote_code
    )
    text = read_document(CALIBRATION).text
    with modal.enable_output(), remote.app.run():
        remote.fetch.remote(spec)  # on a CPU container, so the GPU doesn't wait for the download
        candidates = remote.calibrate.with_options(gpu=gpu).remote(spec, text)
    record = {
        **spec,
        "weights_committed": weights_committed_on_hub(hf, revision),
        "start_token": candidates[0]["token"],
        "scoring": remote.SCORING,
        "candidates": candidates,
    }
    CALIBRATIONS.mkdir(exist_ok=True)
    (CALIBRATIONS / f"{name}.json").write_text(json.dumps(record, indent=2) + "\n")
    for candidate in candidates:
        click.echo(f"{candidate['nats']:10.2f} nats  {candidate['token']!r}")
    click.echo(f"\n[{json.dumps(name)}]")
    for key in MODEL_KEYS:
        click.echo(f"{key} = {json.dumps(not chat if key == 'base' else record[key])}")


def fresh(documents: list[Document], models: list[Model]) -> str:
    """check_fresh as a command-line error."""
    try:
        return check_fresh(documents, models)
    except ValueError as error:
        raise click.ClickException(str(error)) from error


def weights_committed_on_hub(hf: str, revision: str) -> str:
    """When the revision's weight files were last committed: the latest commit touching any of them."""
    url = f"https://huggingface.co/api/models/{hf}/tree/{revision}?recursive=true&expand=true"
    with urllib.request.urlopen(url, timeout=60) as response:
        files = json.load(response)
    return max(file["lastCommit"]["date"] for file in files if file["path"].endswith(".safetensors"))


def latest_revision(hf: str) -> str:
    url = f"https://huggingface.co/api/models/{hf}"
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)["sha"]


def write_score(model: Model, document: Document, result: TextResult) -> None:
    """One pair's JSON, written whole or not at all. seconds is the document's own scoring time; the
    call's download and load times are recorded beside it, not split across documents."""
    path = score_path(document.doc_id, model.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "config_sha256": model.config_sha256,
        "scoring": remote.SCORING,
        "call_id": result["call_id"],
        "call_load_seconds": result["load_seconds"],
        "seconds": result["seconds"],
        "logprob": result["logprobs"],
    }
    with tempfile.NamedTemporaryFile("w", dir=path.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record) + "\n")
    Path(partial.name).replace(path)


def build_results(
    documents: list[Document], models: list[Model], load: Callable[[Document, Model], dict | None]
) -> tuple[list[dict], list[dict]]:
    """Rows per pair and per model (best first). load gives a pair's cached score, or None if it has
    none; only one document's scores are in memory at a time."""
    pairs, missing = [], []
    call_load_seconds: dict[str, dict[str, float]] = {model.name: {} for model in models}
    for doc in documents:
        baseline = analysis.baseline_cross_entropy(doc.text)
        for model in models:
            record = load(doc, model)
            if record is None:
                missing.append(f"{doc.doc_id} x {model.name}")
                continue
            call_load_seconds[model.name][record["call_id"]] = record["call_load_seconds"]
            entropy = analysis.cross_entropy(doc.text, record["logprob"])
            pairs.append(
                {
                    "doc_id": doc.doc_id,
                    "model": model.name,
                    "score": analysis.score(entropy, baseline),
                    "cross_entropy": entropy,
                    "baseline": baseline,
                    "seconds": record["seconds"],
                }
            )
    if missing:
        raise click.ClickException("Unscored pairs; run bpb score:\n" + "\n".join(missing))
    model_rows = []
    for model in models:
        mine = [pair for pair in pairs if pair["model"] == model.name]
        load_seconds = statistics.median(call_load_seconds[model.name].values())
        usd = (
            (load_seconds + sum(pair["seconds"] for pair in mine)) * remote.gpu_usd_per_hour(model.gpu) / 3600
        )
        model_rows.append(
            {
                "model": model.name,
                "score": statistics.fmean(pair["score"] for pair in mine),
                "cross_entropy": statistics.fmean(pair["cross_entropy"] for pair in mine),
                "documents": len(mine),
                "load_seconds": load_seconds,
                "scoring_seconds": sum(pair["seconds"] for pair in mine),
                "usd": usd,
                "usd_per_document": usd / len(mine),
            }
        )
    return pairs, sorted(model_rows, key=lambda row: -row["score"])


@main.command()
def report() -> None:
    """Write outputs/results/ (pairs.csv, models.csv, domains.md, cost_vs_score.svg) and the README
    ranking, from outputs/scores/."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
    month = fresh(documents, models)
    pairs, model_rows = build_results(documents, models, cached_score)
    RESULTS.mkdir(exist_ok=True)
    write_csv(RESULTS / "pairs.csv", pairs, PAIR_COLUMNS)
    write_csv(RESULTS / "models.csv", model_rows, MODEL_COLUMNS)
    cost_chart(model_rows, RESULTS / "cost_vs_score.svg")
    (RESULTS / "domains.md").write_text(domain_table(model_rows, pairs, month))
    ranking = ranking_table(model_rows, models, len(documents), month)
    README.write_text(replace_table(README.read_text(), ranking))
    click.echo(f"{len(models)} models x {len(documents)} documents: outputs/results/ and README.md updated.")


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def ranking_table(model_rows: list[dict], models: list[Model], documents: int, month: str) -> str:
    """The README's ranking."""
    base = {model.name: model.base for model in models}
    lines = [
        f"{documents} documents first published in {month}.",
        "",
        "| Rank | Model | Base | Score | Cross-entropy per byte | Cost per document |",
        "| ---: | --- | :---: | ---: | ---: | ---: |",
    ]
    lines += [
        f"| {rank} | {row['model']} | {'✓' if base[row['model']] else 'chat'} | {row['score']:.3f} "
        f"| {row['cross_entropy']:.3f} | {100 * row['usd_per_document']:.2f}¢ |"
        for rank, row in enumerate(model_rows, start=1)
    ]
    return "\n".join(lines)


def domain_table(model_rows: list[dict], pairs: list[dict], month: str) -> str:
    """outputs/results/domains.md: each model's mean score in each domain (the doc_id's prefix)."""
    by_domain: dict[tuple[str, str], list[float]] = {}
    for pair in pairs:
        by_domain.setdefault((pair["model"], pair["doc_id"].split("_")[0]), []).append(pair["score"])
    domains = sorted({domain for _, domain in by_domain})
    lines = [
        f"# Scores by domain, {month}",
        "",
        "| Model | " + " | ".join(domains) + " |",
        "| --- | " + " | ".join("---:" for _ in domains) + " |",
    ]
    lines += [
        f"| {row['model']} | "
        + " | ".join(f"{statistics.fmean(by_domain[(row['model'], domain)]):.3f}" for domain in domains)
        + " |"
        for row in model_rows
    ]
    return "\n".join(lines) + "\n"


def replace_table(readme: str, table: str) -> str:
    pattern = re.compile(f"{re.escape(TABLE_START)}.*?{re.escape(TABLE_END)}", re.DOTALL)
    if not pattern.search(readme):
        msg = f"README.md needs {TABLE_START} and {TABLE_END}"
        raise click.ClickException(msg)
    return pattern.sub(lambda _: f"{TABLE_START}\n{table}\n{TABLE_END}", readme)
