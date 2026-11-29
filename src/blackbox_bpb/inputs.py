"""The experiment's inputs (documents/*.md, models.txt) and where each score is cached."""

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from blackbox_bpb.remote import SCORING

DOCUMENTS = Path("documents")
MODELS = Path("models.txt")
SCORES = Path("scores")
RESULTS = Path("results")

MODEL_FLAGS = {"trust_remote_code"}


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Model:
    name: str
    trust_remote_code: bool


def scored_text(markdown: str) -> str:
    """Everything from the "# Title" line on, exactly. A leading front-matter block (between --- lines)
    and the blank lines after it aren't scored."""
    lines = markdown.splitlines(keepends=True)
    if lines and lines[0].rstrip("\n") == "---":
        closing = next(i for i, line in enumerate(lines[1:], start=1) if line.rstrip("\n") == "---")
        lines = lines[closing + 1 :]
    return "".join(lines).lstrip("\n")


def read_documents(directory: Path) -> list[Document]:
    """Every <doc_id>.md in the directory; there must be at least one, each a "# Title" line then a body."""
    documents = []
    for path in sorted(directory.glob("*.md")):
        text = scored_text(path.read_text())
        title, _, body = text.partition("\n")
        if not title.startswith("# ") or not body.strip():
            msg = f"{path}: a document is a '# Title' line, then a body"
            raise ValueError(msg)
        documents.append(Document(path.stem, text))
    if not documents:
        msg = f"No documents in {directory}/"
        raise ValueError(msg)
    return documents


def parse_models(text: str) -> list[Model]:
    """One Hugging Face model per line, optionally followed by trust_remote_code; # starts a comment."""
    models = []
    for line in text.splitlines():
        fields = line.split("#", 1)[0].split()
        if not fields:
            continue
        name, *flags = fields
        unknown = set(flags) - MODEL_FLAGS
        if unknown:
            msg = f"Unknown flag {sorted(unknown)} for {name}; allowed: {sorted(MODEL_FLAGS)}"
            raise ValueError(msg)
        if name in {model.name for model in models}:
            msg = f"{name} is listed twice"
            raise ValueError(msg)
        models.append(Model(name, "trust_remote_code" in flags))
    return models


def score_path(doc_id: str, model_name: str) -> Path:
    """scores/<doc_id>/<org>/<model>.json: the model's own name, so no two models can share a file."""
    return SCORES / doc_id / f"{model_name}.json"


def is_scored(document: Document, model_name: str) -> bool:
    """A cached score counts only if it was made from this exact text by the current scoring code."""
    path = score_path(document.doc_id, model_name)
    if not path.exists():
        return False
    record = json.loads(path.read_text())
    return record["text_sha256"] == document.sha256 and record["scoring"] == SCORING
