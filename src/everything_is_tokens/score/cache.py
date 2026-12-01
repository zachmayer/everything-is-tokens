"""outputs/scores/: one JSON file per (document, model) pair, kept until the document's text, the model's
entry or SCORING changes. Scoring writes here wherever it runs, on your GPU or on Modal."""

import csv
import functools
import json
import tempfile
from collections.abc import Callable, Iterator
from pathlib import Path

from everything_is_tokens.analysis import cross_entropy
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import SCORING, ModelSpec, TextResult

SCORES = Path("outputs/scores")
COMMITTED = Path("outputs/results/pairs.csv")

# Scores a model's texts, in order: the engine on this machine, or the same engine on Modal.
Scorer = Callable[[ModelSpec, list[str]], Iterator[TextResult]]


def path(doc_id: str, model_name: str) -> Path:
    return SCORES / doc_id / f"{model_name}.json"


def cached(document: Document, model: Model) -> dict | None:
    """The pair's cached score, or None if there is none made from this exact text, this exact model
    entry and the current SCORING."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return None
    record = json.loads(file.read_text())
    current = (
        record["text_sha256"] == document.sha256
        and record["config_sha256"] == model.config_sha256
        and record["scoring"] == SCORING
    )
    return record if current else None


def missing(models: list[Model], documents: list[Document]) -> dict[Model, list[Document]]:
    """Each model's documents that have no current score, leaving out models with none."""
    todo = {model: [doc for doc in documents if cached(doc, model) is None] for model in models}
    return {model: docs for model, docs in todo.items() if docs}


def score(model: Model, documents: list[Document], scorer: Scorer) -> Iterator[str]:
    """Score the documents with the model, saving each pair as its result arrives; yields a line per
    pair, beside the committed result."""
    for result in scorer(model.spec, [doc.text for doc in documents]):
        document = documents[result["index"]]
        save(model, document, result)
        yield describe(model, document, result["logprobs"])


def check(model: Model, documents: list[Document], scorer: Scorer) -> Iterator[str]:
    """Score the documents with the model without saving anything, so a check never stands in for the
    benchmark's own scores; yields a line per pair, beside the committed result."""
    for result in scorer(model.spec, [doc.text for doc in documents]):
        yield describe(model, documents[result["index"]], result["logprobs"])


def save(model: Model, document: Document, result: TextResult) -> None:
    """One pair's JSON, written whole or not at all. seconds is the document's own scoring time; the
    model's load time is recorded beside it, not split across documents."""
    file = path(document.doc_id, model.name)
    file.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "config_sha256": model.config_sha256,
        "scoring": SCORING,
        "call_id": result["call_id"],
        "call_load_seconds": result["load_seconds"],
        "seconds": result["seconds"],
        "logprob": result["logprobs"],
    }
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record) + "\n")
    Path(partial.name).replace(file)


def describe(model: Model, document: Document, logprobs: list[float]) -> str:
    """A freshly scored pair's cross-entropy per byte beside the committed one in pairs.csv, so a rerun
    shows whether it reproduces the published result."""
    mine = cross_entropy(document.text, logprobs)
    line = f"{model.name}  {document.doc_id}  {mine:.5f} nats per byte"
    if (theirs := committed().get((document.doc_id, model.name))) is not None:
        line += f"; committed {theirs:.5f} ({abs(mine - theirs) / theirs:.3%} apart)"
    return line


@functools.cache
def committed() -> dict[tuple[str, str], float]:
    """Each (doc_id, model)'s cross-entropy per byte in the committed results, if there are any. Read
    with csv rather than pandas: this module runs in the Modal image, which has no pandas."""
    if not COMMITTED.exists():
        return {}
    with COMMITTED.open() as handle:
        return {(row["doc_id"], row["model"]): float(row["cross_entropy"]) for row in csv.DictReader(handle)}
