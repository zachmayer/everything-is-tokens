"""The experiment's inputs (documents/*.md, models.txt) and where each score is cached."""

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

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
    """The Markdown after any front matter (a leading block fenced by --- lines), which isn't scored."""
    if markdown.startswith("---\n"):
        markdown = markdown[markdown.index("\n---\n", 3) + len("\n---\n") :]
    return markdown.strip("\n")


def read_documents(directory: Path) -> list[Document]:
    """Every <doc_id>.md in the directory."""
    return [Document(path.stem, scored_text(path.read_text())) for path in sorted(directory.glob("*.md"))]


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
    return SCORES / doc_id / f"{model_name.replace('/', '__')}.json"


def is_scored(document: Document, model_name: str) -> bool:
    """A cached score counts only if it was made from this exact text."""
    path = score_path(document.doc_id, model_name)
    return path.exists() and json.loads(path.read_text())["text_sha256"] == document.sha256
