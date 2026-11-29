"""The experiment's inputs (documents/*.json, models.txt) and where each score is cached."""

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


@dataclass(frozen=True)
class Model:
    name: str
    trust_remote_code: bool


def read_documents(directory: Path) -> list[Document]:
    """Every <doc_id>.json in the directory; only its text is scored."""
    return [
        Document(path.stem, json.loads(path.read_text())["text"]) for path in sorted(directory.glob("*.json"))
    ]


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
        models.append(Model(name, "trust_remote_code" in flags))
    return models


def score_path(doc_id: str, model_name: str) -> Path:
    return SCORES / doc_id / f"{model_name.replace('/', '__')}.json"
