"""The experiment's inputs (inputs/documents/*.md, models.toml) and where each score is cached."""

import hashlib
import json
import re
import tomllib
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from everything_is_tokens.remote import GPU_USD_PER_HOUR, SCORING, ModelSpec

DOCUMENTS = Path("inputs/documents")
MODELS = Path("inputs/models.toml")
SCORES = Path("outputs/scores")
RESULTS = Path("outputs/results")
CALIBRATION = Path(
    "inputs/calibrations/calibration.md"
)  # a fixed text for picking start tokens, not a test document
CALIBRATIONS = Path("inputs/calibrations")

MODEL_KEYS: dict[str, type] = {
    "hf": str,
    "revision": str,
    "gpu": str,
    "start_token": str,
    "trust_remote_code": bool,
    "base": bool,
}


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str
    published: str = ""  # the front matter's first-publication timestamp

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Model:
    name: str  # the short name in reports and score paths
    hf: str
    revision: str
    gpu: str
    start_token: str
    trust_remote_code: bool
    base: bool  # a pretrained checkpoint, not chat-tuned; for reports only, not part of the cache key

    @property
    def spec(self) -> ModelSpec:
        return ModelSpec(
            hf=self.hf,
            revision=self.revision,
            gpu=self.gpu,
            start_token=self.start_token,
            trust_remote_code=self.trust_remote_code,
        )

    @property
    def config_sha256(self) -> str:
        """Everything that decides the model's scores; changing any of it rescores the model."""
        return hashlib.sha256(json.dumps(self.spec, sort_keys=True).encode("utf-8")).hexdigest()


def front_matter(markdown: str) -> dict[str, str]:
    """The leading front-matter block's "key: value" lines, or {} if there is none."""
    lines = markdown.splitlines()
    if not lines or lines[0] != "---":
        return {}
    return dict(line.split(": ", 1) for line in lines[1 : lines.index("---", 1)] if ": " in line)


def scored_text(markdown: str) -> str:
    """Everything from the "# Title" line on, exactly. A leading front-matter block (between --- lines)
    and the blank lines after it aren't scored."""
    lines = markdown.splitlines(keepends=True)
    if lines and lines[0].rstrip("\n") == "---":
        closing = next(i for i, line in enumerate(lines[1:], start=1) if line.rstrip("\n") == "---")
        lines = lines[closing + 1 :]
    return "".join(lines).lstrip("\n")


def read_document(path: Path) -> Document:
    """A "# Title" line, then a body."""
    markdown = path.read_text()
    text = scored_text(markdown)
    title, _, body = text.partition("\n")
    if not title.startswith("# ") or not body.strip():
        msg = f"{path}: a document is a '# Title' line, then a body"
        raise ValueError(msg)
    return Document(path.stem, text, front_matter(markdown).get("published", ""))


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
    months = sorted({doc.published[:7] for doc in documents})
    if len(months) != 1 or not months[0]:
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
    """When the model's weight files were last committed, from its calibration record."""
    path = CALIBRATIONS / f"{model.name}.json"
    return datetime.fromisoformat(json.loads(path.read_text())["weights_committed"])


def parse_models(text: str) -> list[Model]:
    """One TOML table per model, named by its short name, with exactly the keys in MODEL_KEYS."""
    models = []
    for name, table in tomllib.loads(text).items():
        if table and all(isinstance(value, dict) for value in table.values()):
            msg = f'[{name}...] became nested tables: quote a name with dots, as ["qwen3.8-27b"]'
            raise ValueError(msg)
        if not re.fullmatch(r"[A-Za-z0-9._-]+", name):
            msg = f"Model name {name!r}: use letters, digits, '.', '_' or '-'"
            raise ValueError(msg)
        if set(table) != set(MODEL_KEYS):
            msg = f"[{name}] needs exactly {sorted(MODEL_KEYS)}; has {sorted(table)}"
            raise ValueError(msg)
        for key, kind in MODEL_KEYS.items():
            if not isinstance(table[key], kind):
                msg = f"[{name}] {key} should be a {kind.__name__}"
                raise TypeError(msg)
        if table["gpu"].rstrip("!") not in GPU_USD_PER_HOUR:
            msg = f"[{name}] gpu {table['gpu']!r}: one of {sorted(GPU_USD_PER_HOUR)}, with an optional '!'"
            raise ValueError(msg)
        models.append(Model(name=name, **table))
    if not models:
        msg = "No models"
        raise ValueError(msg)
    return models


def score_path(doc_id: str, model_name: str) -> Path:
    return SCORES / doc_id / f"{model_name}.json"


def cached_score(document: Document, model: Model) -> dict | None:
    """The pair's cached score, or None if there is none made from this exact text, this exact model
    configuration and the current scoring code."""
    path = score_path(document.doc_id, model.name)
    if not path.exists():
        return None
    record = json.loads(path.read_text())
    current = (
        record["text_sha256"] == document.sha256
        and record["config_sha256"] == model.config_sha256
        and record["scoring"] == SCORING
    )
    return record if current else None


def is_scored(document: Document, model: Model) -> bool:
    return cached_score(document, model) is not None
