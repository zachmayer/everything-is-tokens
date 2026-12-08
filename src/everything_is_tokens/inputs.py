"""What a run reads, the month's documents (inputs/documents/*.md) and the models (inputs/models.toml),
and the calibration that adds a model."""

import fnmatch
import hashlib
import json
import re
import tomllib
import urllib.request
from collections.abc import Collection
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from everything_is_tokens.score import GPU_USD_PER_HOUR, Candidate, ModelSpec, skipped_files

DOCUMENTS = Path("inputs/documents")
MODELS = Path("inputs/models.toml")
CALIBRATIONS = Path("inputs/calibrations")
CALIBRATION = CALIBRATIONS / "calibration.md"  # a fixed text for picking start tokens, not a test document
NAME = r"[A-Za-z0-9._-]+"  # a model's short name: its models.toml table, its file names, its rows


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
    name: str  # the short name in reports and score paths
    hf: str
    revision: str
    gpu: str
    start_token: str
    trust_remote_code: bool
    base: bool  # a pretrained checkpoint, not chat-tuned; for reports only, not part of the cache key
    gated: bool  # its download needs an accepted licence and a Hugging Face token; not part of the cache key
    size_gb: float  # its weights as scored, in GB, which a GPU must hold; not part of the cache key
    precision: str  # how those weights are stored, as "bfloat16" or "FP8"; for reports only
    moe: bool  # a mixture of experts; for reports only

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


# A models.toml table's keys and their types: every Model field but its name, which is the table's.
MODEL_KEYS: dict[str, type] = {
    "hf": str,
    "revision": str,
    "gpu": str,
    "start_token": str,
    "trust_remote_code": bool,
    "base": bool,
    "gated": bool,
    "size_gb": float,
    "precision": str,
    "moe": bool,
}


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


def calibration_text() -> str:
    _, text = split_front_matter(CALIBRATION.read_text(encoding="utf-8"))
    return text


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
    if not re.fullmatch(NAME, name):
        msg = f"Model name {name!r}: use letters, digits, '.', '_' or '-'"
        raise ValueError(msg)
    if gpu.rstrip("!") not in GPU_USD_PER_HOUR:
        msg = f"[{name}] gpu {gpu!r}: one of {sorted(GPU_USD_PER_HOUR)}, with an optional '!'"
        raise ValueError(msg)


def parse_models(text: str) -> list[Model]:
    """One TOML table per model, named by its short name, with exactly the keys in MODEL_KEYS."""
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
                msg = f"[{name}] {key} should be a {kind.__name__}"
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


def new_spec(
    name: str, hf: str, revision: str | None, gpu: str, *, trust_remote_code: bool
) -> tuple[ModelSpec, str, float]:
    """A model to calibrate, at the commit the given revision (a branch, tag or hash; default the main
    branch) points to now, when its weights were committed and their size in GB. Checks the name and GPU,
    and asks Hugging Face, before any download or GPU time is spent."""
    check_name_and_gpu(name, gpu)
    commit = commit_of(hf, revision or "main")
    spec = ModelSpec(hf=hf, revision=commit, gpu=gpu, start_token=None, trust_remote_code=trust_remote_code)
    return spec, *weights_on_hub(hf, commit)


def save_calibration(  # noqa: PLR0913 -- the calibration, plus models.toml's five keys it doesn't hold
    name: str,
    spec: ModelSpec,
    committed: str,
    candidates: list[Candidate],
    *,
    base: bool,
    gated: bool,
    size_gb: float,
    precision: str,
    moe: bool,
) -> str:
    """Write inputs/calibrations/<name>.json: the best start token, every candidate's loss and when the
    weights were committed. Returns the candidates and the models.toml entry, to print."""
    record = {
        **spec,
        "weights_committed": committed,
        "start_token": candidates[0]["token"],
        "candidates": candidates,
    }
    CALIBRATIONS.mkdir(exist_ok=True)
    (CALIBRATIONS / f"{name}.json").write_text(json.dumps(record, indent=2) + "\n")
    lines = [f"{candidate['nats']:10.2f} nats  {candidate['token']!r}" for candidate in candidates]
    lines += ["", f"[{json.dumps(name)}]"]
    flags = {"base": base, "gated": gated, "size_gb": size_gb, "precision": precision, "moe": moe}
    lines += [f"{key} = {json.dumps(flags[key] if key in flags else record[key])}" for key in MODEL_KEYS]
    return "\n".join(lines)


def gated_on_hub(hf: str) -> bool:
    """Whether the Hugging Face repo asks for an accepted licence before its files download."""
    with urllib.request.urlopen(f"https://huggingface.co/api/models/{hf}", timeout=30) as response:
        return json.load(response)["gated"] is not False


def commit_of(hf: str, revision: str) -> str:
    """The full commit hash a branch, tag or hash of the Hugging Face repo points to."""
    url = f"https://huggingface.co/api/models/{hf}/revision/{revision}"
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)["sha"]


def weights_on_hub(hf: str, revision: str) -> tuple[str, float]:
    """When the revision's weight files were last committed (the latest commit touching any of them) and
    the size in GB of the ones a run downloads, over every page of the repo's file listing."""
    url: str | None = f"https://huggingface.co/api/models/{hf}/tree/{revision}?recursive=true&expand=true"
    files = []
    while url:
        with urllib.request.urlopen(url, timeout=60) as response:
            files += json.load(response)
            next_page = re.search(r'<([^>]+)>;\s*rel="next"', response.headers.get("Link", ""))
        url = next_page and next_page.group(1)
    weights = [file for file in files if file["path"].endswith(".safetensors")]
    loaded = [w for w in weights if not any(fnmatch.fnmatch(w["path"], p) for p in skipped_files(hf))]
    return max(w["lastCommit"]["date"] for w in weights), round(sum(w["size"] for w in loaded) / 1e9, 1)
