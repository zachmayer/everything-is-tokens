"""bpb score: run uncached (document, model) pairs on Modal. bpb report: results/ and the README table.
bpb calibrate: a new model's models.toml entry."""

import csv
import importlib
import json
import re
import statistics
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import click
import modal

from blackbox_bpb import remote
from blackbox_bpb.analysis import nats_per_byte, targets
from blackbox_bpb.chart import cost_chart
from blackbox_bpb.collect import check, write
from blackbox_bpb.inputs import (
    CALIBRATION,
    CALIBRATIONS,
    DOCUMENTS,
    MODEL_KEYS,
    MODELS,
    RESULTS,
    Document,
    Model,
    is_scored,
    parse_models,
    read_document,
    read_documents,
    score_path,
)
from blackbox_bpb.remote import TextResult, TokenScores

TARGETS_PER_DOCUMENT = 3
PAIR_COLUMNS = ["doc_id", "model", "nats_per_byte", "seconds"]
MODEL_COLUMNS = ["model", "nats_per_byte", "documents", "load_seconds", "scoring_seconds", "usd"]
TARGET_COLUMNS = ["doc_id", "rank", "word_index", "char_start", "word", "median_nats", "got_by"]
README = Path("README.md")
TABLE_START, TABLE_END = "<!-- results:start -->", "<!-- results:end -->"


@click.group()
def main() -> None:
    """Log loss of open models on fresh documents."""


@main.command()
def score() -> None:
    """Score every (document, model) pair not yet in scores/. New weights download first on CPU-only
    containers; then one GPU container per model, all at once, each document's scores written as it
    finishes. A model that fails leaves the others' scores in place."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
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
    """Write up to LIMIT documents per domain from SOURCE's MONTH to documents/, replacing SOURCE's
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
def calibrate(name: str, hf: str, revision: str | None, gpu: str, *, trust_remote_code: bool) -> None:
    """Pick a model's start token: the one giving calibration.md the lowest log loss. Writes every
    candidate's loss to calibrations/<name>.json and prints the models.toml entry to paste."""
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
        click.echo(f"{key} = {json.dumps(record[key])}")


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
        "call_download_seconds": result["download_seconds"],
        "call_load_seconds": result["load_seconds"],
        "seconds": result["seconds"],
        **result["scores"],
    }
    with tempfile.NamedTemporaryFile("w", dir=path.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record) + "\n")
    Path(partial.name).replace(path)


def load_record(doc_id: str, model_name: str) -> dict:
    return json.loads(score_path(doc_id, model_name).read_text())


def token_scores(record: dict) -> TokenScores:
    return TokenScores(
        char_start=record["char_start"],
        char_end=record["char_end"],
        logprob=record["logprob"],
        rank=record["rank"],
        top_token=record["top_token"],
    )


def build_results(
    documents: list[Document], models: list[Model], records: dict[tuple[str, str], dict]
) -> tuple[list[dict], list[dict], list[dict]]:
    """Rows per pair, per model (best first) and per target word; records maps (doc_id, model) to its JSON."""
    pairs, target_rows = [], []
    for doc in documents:
        by_model = {model.name: token_scores(records[(doc.doc_id, model.name)]) for model in models}
        pairs += [
            {
                "doc_id": doc.doc_id,
                "model": model.name,
                "nats_per_byte": nats_per_byte(doc.text, by_model[model.name]),
                "seconds": records[(doc.doc_id, model.name)]["seconds"],
            }
            for model in models
        ]
        target_rows += [
            {"doc_id": doc.doc_id, "rank": rank, **vars(target), "got_by": " ".join(target.got_by)}
            for rank, target in enumerate(targets(doc.text, by_model, TARGETS_PER_DOCUMENT), start=1)
        ]
    model_rows = []
    for model in models:
        mine = [pair for pair in pairs if pair["model"] == model.name]
        mine_records = [records[(doc.doc_id, model.name)] for doc in documents]
        load = statistics.median({r["call_id"]: r["call_load_seconds"] for r in mine_records}.values())
        scoring = sum(pair["seconds"] for pair in mine)
        model_rows.append(
            {
                "model": model.name,
                "nats_per_byte": statistics.fmean(pair["nats_per_byte"] for pair in mine),
                "documents": len(mine),
                "load_seconds": load,
                "scoring_seconds": scoring,
                "usd": (load + scoring) * remote.gpu_usd_per_hour(model.gpu) / 3600,
            }
        )
    return pairs, sorted(model_rows, key=lambda row: row["nats_per_byte"]), target_rows


@main.command()
def report() -> None:
    """Write results/pairs.csv, models.csv, targets.csv and cost_vs_log_loss.svg, and the README table,
    from scores/."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
    missing = [
        f"{doc.doc_id} x {model.name}" for doc in documents for model in models if not is_scored(doc, model)
    ]
    if missing:
        raise click.ClickException("Unscored pairs; run bpb score:\n" + "\n".join(missing))
    records = {
        (doc.doc_id, model.name): load_record(doc.doc_id, model.name) for doc in documents for model in models
    }
    pairs, model_rows, target_rows = build_results(documents, models, records)
    RESULTS.mkdir(exist_ok=True)
    write_csv(RESULTS / "pairs.csv", pairs, PAIR_COLUMNS)
    write_csv(RESULTS / "models.csv", model_rows, MODEL_COLUMNS)
    write_csv(RESULTS / "targets.csv", target_rows, TARGET_COLUMNS)
    cost_chart(model_rows, RESULTS / "cost_vs_log_loss.svg")
    README.write_text(replace_table(README.read_text(), markdown_table(model_rows, len(documents))))
    click.echo(f"{len(models)} models x {len(documents)} documents: results/ and README.md updated.")


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def markdown_table(model_rows: list[dict], documents: int) -> str:
    lines = [
        f"Mean over {documents} documents, each weighted equally.",
        "",
        "| Rank | Model | Log loss (nats per byte) | Cost of a monthly run |",
        "| ---: | --- | ---: | ---: |",
    ]
    lines += [
        f"| {rank} | {row['model']} | {row['nats_per_byte']:.3f} | ${row['usd']:.2f} |"
        for rank, row in enumerate(model_rows, start=1)
    ]
    return "\n".join(lines)


def replace_table(readme: str, table: str) -> str:
    pattern = re.compile(f"{re.escape(TABLE_START)}.*?{re.escape(TABLE_END)}", re.DOTALL)
    if not pattern.search(readme):
        msg = f"README.md needs {TABLE_START} and {TABLE_END}"
        raise click.ClickException(msg)
    return pattern.sub(lambda _: f"{TABLE_START}\n{table}\n{TABLE_END}", readme)
