"""What a run reads: the month's documents (inputs/documents/*.md) and the models (inputs/models.toml)."""

import hashlib
import json
import re
import tomllib
from collections.abc import Collection
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import get_type_hints

from everything_is_tokens.score import GPU_USD_PER_HOUR, ModelSpec

DOCUMENTS = Path("inputs/documents")
MODELS = Path("inputs/models.toml")
CALIBRATIONS = Path("inputs/calibrations")


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str  # what's scored: everything from the "# Title" line on
    published: datetime  # first, in UTC
    domain: str

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Model:
    """A table of inputs/models.toml, whose header says what each key means. Its name is the table's."""

    name: str
    hf: str
    revision: str
    gpu: str
    start_token: str | None  # None only when calibrating
    trust_remote_code: bool
    base: bool
    gated: bool
    size_gb: float
    precision: str
    moe: bool

    @property
    def spec(self) -> ModelSpec:
        """Everything about the model that decides its scores: part of every cache key."""
        return ModelSpec(
            hf=self.hf,
            revision=self.revision,
            gpu=self.gpu,
            start_token=self.start_token,
            trust_remote_code=self.trust_remote_code,
        )


MODEL_KEYS = {key: kind for key, kind in get_type_hints(Model).items() if key != "name"}


def split_front_matter(markdown: str) -> tuple[dict[str, str], str]:
    """A document file's front matter (the "key: value" lines between its leading --- lines, if any) and
    its scored text: everything from the "# Title" line on, exactly."""
    lines = markdown.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\n") != "---":
        return {}, markdown.lstrip("\n")
    closing = [line.rstrip("\n") for line in lines].index("---", 1)
    front = dict(line.rstrip("\n").split(": ", 1) for line in lines[1:closing] if ": " in line)
    return front, "".join(lines[closing + 1 :]).lstrip("\n")


def read_document(path: Path) -> Document:
    """Front matter, a "# Title" line, then a body."""
    front, text = split_front_matter(path.read_text(encoding="utf-8"))
    title, _, body = text.partition("\n")
    if not title.startswith("# ") or not body.strip():
        msg = f"{path}: a document is a '# Title' line, then a body"
        raise ValueError(msg)
    return Document(path.stem, text, datetime.fromisoformat(front["published"]), front["domain"])


def read_documents(directory: Path) -> list[Document]:
    """Every <doc_id>.md in the directory; there must be at least one."""
    documents = [read_document(path) for path in sorted(directory.glob("*.md"))]
    if not documents:
        msg = f"No documents in {directory}/"
        raise ValueError(msg)
    return documents


def check_fresh(documents: list[Document], models: list[Model]) -> str:
    """The one month (YYYY-MM) all the documents were first published in. Raises unless there is
    exactly one, and unless every model's weights were committed before it began: a model can't have
    trained on text published after its weights existed."""
    months = sorted({f"{doc.published:%Y-%m}" for doc in documents})
    if len(months) != 1:
        msg = f"inputs/documents/ should hold one month's documents; first published in {months}"
        raise ValueError(msg)
    start = datetime.strptime(months[0], "%Y-%m").replace(tzinfo=UTC)
    late = [
        f"{model.name} ({committed:%Y-%m-%d})"
        for model in models
        if (committed := weights_committed(model)) >= start
    ]
    if late:
        msg = (
            f"Weights committed after {months[0]} began, so not eligible for its documents: {', '.join(late)}"
        )
        raise ValueError(msg)
    return months[0]


def weights_committed(model: Model) -> datetime:
    """When the model's weight files were last committed, from its calibration record, which must be of
    the same repo and revision: a changed revision needs a new calibration."""
    path = CALIBRATIONS / f"{model.name}.json"
    if not path.exists():
        msg = f"{model.name} has no {path}: run et calibrate (or make calibrate)"
        raise ValueError(msg)
    record = json.loads(path.read_text())
    if (record["hf"], record["revision"]) != (model.hf, model.revision):
        calibrated = f"{record['hf']}@{record['revision']}"
        msg = f"{path} calibrates {calibrated}, not {model.hf}@{model.revision}: recalibrate"
        raise ValueError(msg)
    return datetime.fromisoformat(record["weights_committed"])


def check_name_and_gpu(name: str, gpu: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9._-]+", name):
        msg = f"Model name {name!r}: use letters, digits, '.', '_' or '-'"
        raise ValueError(msg)
    if gpu.rstrip("!") not in GPU_USD_PER_HOUR:
        msg = f"[{name}] gpu {gpu!r}: one of {sorted(GPU_USD_PER_HOUR)}, with an optional '!'"
        raise ValueError(msg)


def parse_models(text: str) -> list[Model]:
    """One TOML table per model, named by its short name, with every other field of Model as a key."""
    models = []
    for name, table in tomllib.loads(text).items():
        if table and all(isinstance(value, dict) for value in table.values()):
            msg = f'[{name}...] became nested tables: quote a name with dots, as ["qwen3.8-27b"]'
            raise ValueError(msg)
        if set(table) != set(MODEL_KEYS):
            msg = f"[{name}] needs exactly {sorted(MODEL_KEYS)}; has {sorted(table)}"
            raise ValueError(msg)
        for key, kind in MODEL_KEYS.items():
            if not isinstance(table[key], kind):
                msg = f"[{name}] {key} should be {kind}"
                raise ValueError(msg)  # noqa: TRY004 -- a bad input file, reported like the others
        if not re.fullmatch(r"[0-9a-f]{40}", table["revision"]):
            msg = f"[{name}] revision {table['revision']!r}: a full commit hash, so the weights can't move"
            raise ValueError(msg)
        check_name_and_gpu(name, table["gpu"])
        models.append(Model(name=name, **table))
    if not models:
        msg = "No models"
        raise ValueError(msg)
    return models


def load(names: Collection[str] = (), limit: int | None = None) -> tuple[list[Model], list[Document]]:
    """The models (only those named, if any) and the month's documents (only the first limit, if
    given), after check_fresh."""
    models = parse_models(MODELS.read_text())
    if unknown := set(names) - {model.name for model in models}:
        msg = f"No such model in {MODELS}: {', '.join(sorted(unknown))}"
        raise ValueError(msg)
    chosen = [model for model in models if not names or model.name in names]
    documents = read_documents(DOCUMENTS)
    check_fresh(documents, chosen)
    return chosen, documents[:limit]
