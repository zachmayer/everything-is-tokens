"""The experiment's inputs (documents/*.md, models.toml) and where each score is cached."""

import hashlib
import json
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from blackbox_bpb.remote import SCORING, ModelSpec

DOCUMENTS = Path("documents")
MODELS = Path("models.toml")
SCORES = Path("scores")
RESULTS = Path("results")
CALIBRATION = Path("calibration.md")
CALIBRATIONS = Path("calibrations")

MODEL_KEYS: dict[str, type] = {
    "hf": str,
    "revision": str,
    "gpu": str,
    "start_token": str,
    "trust_remote_code": bool,
}


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str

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
    text = scored_text(path.read_text())
    title, _, body = text.partition("\n")
    if not title.startswith("# ") or not body.strip():
        msg = f"{path}: a document is a '# Title' line, then a body"
        raise ValueError(msg)
    return Document(path.stem, text)


def read_documents(directory: Path) -> list[Document]:
    """Every <doc_id>.md in the directory; there must be at least one."""
    documents = [read_document(path) for path in sorted(directory.glob("*.md"))]
    if not documents:
        msg = f"No documents in {directory}/"
        raise ValueError(msg)
    return documents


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
        models.append(Model(name=name, **table))
    if not models:
        msg = "No models"
        raise ValueError(msg)
    return models


def score_path(doc_id: str, model_name: str) -> Path:
    return SCORES / doc_id / f"{model_name}.json"


def is_scored(document: Document, model: Model) -> bool:
    """A cached score counts only if it was made from this exact text, this exact model configuration,
    and the current scoring code."""
    path = score_path(document.doc_id, model.name)
    if not path.exists():
        return False
    record = json.loads(path.read_text())
    return (
        record["text_sha256"] == document.sha256
        and record["config_sha256"] == model.config_sha256
        and record["scoring"] == SCORING
    )
