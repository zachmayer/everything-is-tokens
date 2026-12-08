from collections.abc import Iterator
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest
from huggingface_hub import HfApi, ModelInfo, RepoFile, RepoFolder

from everything_is_tokens.calibration import calibrate, new_model
from everything_is_tokens.inputs import Model, parse_models, weights_committed
from everything_is_tokens.score import Candidate, ModelSpec

COMMIT = "a" * 40
GEMMA = Model(
    "gemma",
    "google/gemma-4-31B",
    COMMIT,
    "H100!",
    "<bos>",
    trust_remote_code=False,
    base=True,
    gated=True,
    size_gb=62.5,
    precision="bfloat16",
    moe=False,
)


def weights(path: str, gigabytes: float, day: int) -> RepoFile:
    commit = {"id": COMMIT, "title": "Upload", "date": f"2026-10-{day:02}T00:00:00.000Z"}
    return RepoFile(path=path, size=int(gigabytes * 1e9), oid="", lastCommit=commit)


def test_a_new_model_is_what_hugging_face_says_it_is(monkeypatch: pytest.MonkeyPatch) -> None:
    def model_info(_hub: HfApi, hf: str, *, revision: str | None) -> ModelInfo:
        assert revision is None
        return ModelInfo(id=hf, sha=COMMIT, gated="manual")

    def list_repo_tree(
        _hub: HfApi, _hf: str, *, revision: str, recursive: bool, expand: bool
    ) -> Iterator[RepoFile | RepoFolder]:
        assert (revision, recursive, expand) == (COMMIT, True, True)
        yield RepoFolder(path="original", oid="", lastCommit=None)
        yield weights("original/model.safetensors", 62.5, day=3)  # a copy no run downloads
        yield weights("model-00001-of-00002.safetensors", 40.04, day=2)
        yield weights("model-00002-of-00002.safetensors", 22.46, day=1)
        yield weights("README.md", 0.001, day=9)

    monkeypatch.setattr(HfApi, "model_info", model_info)
    monkeypatch.setattr(HfApi, "list_repo_tree", list_repo_tree)
    model, committed = new_model(
        "gemma",
        "google/gemma-4-31B",
        None,
        "H100!",
        "bfloat16",
        trust_remote_code=False,
        base=True,
        moe=False,
    )
    assert model == replace(GEMMA, start_token=None)
    assert committed == datetime(2026, 10, 3, tzinfo=UTC)


def test_a_new_models_name_and_gpu_are_checked_before_hugging_face_is_asked() -> None:
    with pytest.raises(ValueError, match="Model name"):
        new_model("gemma 4", "x/y", None, "H100!", "bfloat16", trust_remote_code=False, base=True, moe=False)
    with pytest.raises(ValueError, match="gpu"):
        new_model("gemma", "x/y", None, "B200", "bfloat16", trust_remote_code=False, base=True, moe=False)


def test_a_calibration_keeps_the_best_start_token_and_prints_the_models_entry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    Path("inputs/calibrations").mkdir(parents=True)
    Path("inputs/calibrations/calibration.md").write_text("---\nurl: u\n---\n\n# Title\n\nText.\n")

    def calibrator(spec: ModelSpec, text: str) -> list[Candidate]:
        assert spec == GEMMA.spec | {"start_token": None}
        assert text == "# Title\n\nText.\n"
        return [Candidate(token="<bos>", nats=1.0), Candidate(token="<eos>", nats=2.0)]

    committed = datetime(2026, 10, 3, tzinfo=UTC)
    printed = calibrate(replace(GEMMA, start_token=None), committed, calibrator)
    assert parse_models(printed[printed.index("[") :]) == [GEMMA]
    assert weights_committed(GEMMA) == committed
