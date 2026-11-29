"""bpb score: run uncached (document, model) pairs on Modal. bpb report: results/ and the README table."""

import csv
import json
import re
import statistics
import tempfile
from pathlib import Path

import click
import modal

from blackbox_bpb import remote
from blackbox_bpb.analysis import nats_per_byte, targets
from blackbox_bpb.inputs import (
    DOCUMENTS,
    MODELS,
    RESULTS,
    Document,
    Model,
    is_scored,
    parse_models,
    read_documents,
    score_path,
)
from blackbox_bpb.remote import JobResult, TokenScores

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
    """Score every (document, model) pair not yet in scores/, one Modal container per model."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
    todo = {
        model: missing
        for model in models
        if (missing := [doc for doc in documents if not is_scored(doc, model.name)])
    }
    if not todo:
        click.echo("Every pair is already scored.")
        return
    jobs = [
        remote.Job(
            model_name=model.name,
            revision=cached_revision(model.name, documents),
            trust_remote_code=model.trust_remote_code,
            texts=[d.text for d in docs],
        )
        for model, docs in todo.items()
    ]
    failures = []
    with modal.enable_output(), remote.app.run():
        results = remote.score.map(jobs, return_exceptions=True)
        for (model, docs), result in zip(todo.items(), results, strict=True):
            if isinstance(result, BaseException):
                failures.append(f"{model.name}: {result!r}")
            else:
                write_scores(model, docs, result)
    if failures:
        raise click.ClickException("Models failed:\n" + "\n".join(failures))


def cached_revision(model_name: str, documents: list[Document]) -> str | None:
    """The revision this model's cached scores were made with, so new scores match them. To move a model
    to a newer revision, delete its score files."""
    for document in documents:
        path = score_path(document.doc_id, model_name)
        if path.exists():
            return json.loads(path.read_text())["model_revision"]
    return None


def write_scores(model: Model, documents: list[Document], result: JobResult) -> None:
    """One JSON per pair, written whole or not at all. seconds is the document's own scoring time; the
    call's download and load times are recorded beside it, not split across documents."""
    for document, text, seconds in zip(documents, result["texts"], result["text_seconds"], strict=True):
        path = score_path(document.doc_id, model.name)
        path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "doc_id": document.doc_id,
            "text_sha256": document.sha256,
            "model": model.name,
            "model_revision": result["model_revision"],
            "boundary_token": result["boundary_token"],
            "scoring": remote.SCORING,
            "transformers_version": result["transformers_version"],
            "gpu": remote.GPU,
            "call_id": result["call_id"],
            "call_download_seconds": result["download_seconds"],
            "call_load_seconds": result["load_seconds"],
            "seconds": seconds,
            **text,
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
    for model in models:
        for field in ("model_revision", "boundary_token", "scoring", "transformers_version"):
            values = {records[(doc.doc_id, model.name)][field] for doc in documents}
            if len(values) > 1:
                msg = f"{model.name} was scored with more than one {field} ({sorted(values)}); rescore it"
                raise ValueError(msg)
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
        calls = {
            records[(doc.doc_id, model.name)]["call_id"]: records[(doc.doc_id, model.name)][
                "call_load_seconds"
            ]
            for doc in documents
        }
        load = statistics.median(calls.values())
        scoring = sum(pair["seconds"] for pair in mine)
        model_rows.append(
            {
                "model": model.name,
                "nats_per_byte": statistics.fmean(pair["nats_per_byte"] for pair in mine),
                "documents": len(mine),
                "load_seconds": load,
                "scoring_seconds": scoring,
                "usd": (load + scoring) * remote.GPU_USD_PER_HOUR / 3600,
            }
        )
    return pairs, sorted(model_rows, key=lambda row: row["nats_per_byte"]), target_rows


@main.command()
def report() -> None:
    """Write results/pairs.csv, models.csv and targets.csv, and the README table, from scores/."""
    documents = read_documents(DOCUMENTS)
    models = parse_models(MODELS.read_text())
    missing = [
        f"{doc.doc_id} x {model.name}"
        for doc in documents
        for model in models
        if not is_scored(doc, model.name)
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
    README.write_text(replace_table(README.read_text(), markdown_table(model_rows)))
    click.echo(f"{len(models)} models x {len(documents)} documents: results/ and README.md updated.")


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def markdown_table(model_rows: list[dict]) -> str:
    lines = [
        "| Rank | Model | Nats per byte | Documents | Cost of a full run |",
        "| ---: | --- | ---: | ---: | ---: |",
    ]
    lines += [
        f"| {rank} | {row['model']} | {row['nats_per_byte']:.3f} | {row['documents']} | ${row['usd']:.2f} |"
        for rank, row in enumerate(model_rows, start=1)
    ]
    return "\n".join(lines)


def replace_table(readme: str, table: str) -> str:
    pattern = re.compile(f"{re.escape(TABLE_START)}.*?{re.escape(TABLE_END)}", re.DOTALL)
    if not pattern.search(readme):
        msg = f"README.md needs {TABLE_START} and {TABLE_END}"
        raise click.ClickException(msg)
    return pattern.sub(lambda _: f"{TABLE_START}\n{table}\n{TABLE_END}", readme)
