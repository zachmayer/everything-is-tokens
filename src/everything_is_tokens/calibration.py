"""Adding a model: its inputs/models.toml entry, with the start token that predicts a fixed text best."""

import hashlib
import json
from collections.abc import Callable
from dataclasses import asdict, replace
from datetime import datetime

from huggingface_hub import HfApi, RepoFile
from huggingface_hub.utils import filter_repo_objects

from everything_is_tokens.inputs import CALIBRATIONS, Model, check_name_and_gpu, split_front_matter
from everything_is_tokens.score import Candidate, ModelSpec, skipped_files

CALIBRATION_TEXT = CALIBRATIONS / "calibration.md"  # a post from before the month: not one of the documents

# Tries each plausible start token of a model on a text, best first: the engine on this machine, or the
# same engine on Modal.
Calibrator = Callable[[ModelSpec, str], list[Candidate]]


def new_model(  # noqa: PLR0913 -- one parameter per command-line option
    name: str,
    hf: str,
    revision: str | None,
    gpu: str,
    precision: str,
    *,
    trust_remote_code: bool,
    base: bool,
    moe: bool,
) -> tuple[Model, datetime]:
    """A model to calibrate, at the commit the revision (a branch, tag or hash; None for the main branch)
    points to now, and when its weights were last committed. Checks the name and GPU, and asks Hugging
    Face, before any download or GPU time is spent."""
    check_name_and_gpu(name, gpu)
    hub = HfApi()
    info = hub.model_info(hf, revision=revision)
    files = hub.list_repo_tree(hf, revision=info.sha, recursive=True, expand=True)
    weights = [file for file in files if isinstance(file, RepoFile) and file.path.endswith(".safetensors")]
    downloaded = filter_repo_objects(weights, ignore_patterns=skipped_files(hf), key=lambda file: file.path)
    model = Model(
        name=name,
        hf=hf,
        revision=info.sha,  # ty: ignore[invalid-argument-type] -- Hugging Face always says
        gpu=gpu,
        start_token=None,
        trust_remote_code=trust_remote_code,
        base=base,
        gated=bool(info.gated),
        size_gb=round(sum(file.size for file in downloaded) / 1e9, 1),
        precision=precision,
        moe=moe,
    )
    # expand=True asks for each file's last commit
    return model, max(file.last_commit.date for file in weights)  # ty: ignore[missing-union-attribute]


def calibrate(model: Model, weights_committed: datetime, calibrator: Calibrator) -> str:
    """Pick the model's start token, and write it, every candidate's loss and when the weights were committed
    to inputs/calibrations/<name>.json. Returns the candidates and the models.toml entry, to print."""
    _, text = split_front_matter(CALIBRATION_TEXT.read_text(encoding="utf-8"))
    candidates = calibrator(model.spec, text)
    model = replace(model, start_token=candidates[0]["token"])
    record = {
        **model.spec,
        "weights_committed": weights_committed.isoformat(),
        "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
        "candidates": candidates,
    }
    (CALIBRATIONS / f"{model.name}.json").write_text(json.dumps(record, indent=2) + "\n")
    entry = asdict(model)
    lines = [f"{candidate['nats']:10.2f} nats  {candidate['token']!r}" for candidate in candidates]
    lines += ["", f"[{json.dumps(entry.pop('name'))}]"]
    lines += [f"{key} = {json.dumps(value)}" for key, value in entry.items()]
    return "\n".join(lines)
