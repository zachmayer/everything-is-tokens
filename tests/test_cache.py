import json
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest

from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import SCORING, ModelSpec, TextResult, cache


def model(start_token: str = "<bos>") -> Model:
    return Model(
        "gemma",
        "google/gemma-4-31B",
        "abc123",
        "H100!",
        start_token,
        trust_remote_code=False,
        base=True,
        gated=False,
        size_gb=62.5,
        precision="bfloat16",
        moe=False,
    )


def document(text: str, doc_id: str = "doc") -> Document:
    return Document(doc_id, text, datetime(2026, 11, 2, tzinfo=UTC), "news")


def result(nats: float) -> TextResult:
    return TextResult(call_id="c", load_seconds=100.0, seconds=0.5, logprobs=[-nats])


def test_a_score_counts_only_for_the_same_text_model_entry_and_scoring(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    scored = document("# A\n\nbody")
    cache.save(model(), scored, result(2.0))
    assert cache.cached(scored, model()) is not None
    assert cache.cached(document("# A\n\nedited body"), model()) is None
    assert cache.cached(scored, model(start_token="<eos>")) is None
    file = cache.path("doc", "gemma")
    file.write_text(json.dumps(json.loads(file.read_text()) | {"scoring": "older scoring code"}))
    assert cache.cached(scored, model()) is None
    assert json.loads(file.read_text())["scoring"] != SCORING


def test_each_pair_has_its_own_file() -> None:
    assert cache.path("doc", "gemma") == Path("outputs/scores/doc/gemma.json")


def test_score_saves_each_result_and_missing_then_skips_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = [document("# A\n\nx", "a"), document("# B\n\ny", "b")]
    assert list(cache.missing([model()], documents)) == [model()]

    def scorer(_spec: ModelSpec, texts: list[str]) -> Iterator[TextResult]:
        yield from (result(1.0) for _ in texts)

    assert len(list(cache.score(model(), documents, scorer))) == len(documents)
    assert cache.missing([model()], documents) == {}


def test_check_scores_without_saving(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    documents = [document("# A\n\nx")]

    def scorer(_spec: ModelSpec, texts: list[str]) -> Iterator[TextResult]:
        yield from (result(1.0) for _ in texts)

    assert len(list(cache.check(model(), documents, scorer))) == 1
    assert list(cache.missing([model()], documents)) == [model()]


def test_describe_sets_a_new_score_beside_the_committed_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    cache.committed.cache_clear()
    Path("outputs/results").mkdir(parents=True)
    Path("outputs/results/pairs.csv").write_text("doc_id,model,cross_entropy\ndoc,gemma,0.2\n")
    ten_bytes = document("# A\n\nbody!")
    assert cache.describe(model(), ten_bytes, [-2.0]) == (
        "gemma  doc  0.20000 nats per byte; committed 0.20000 (0.000% apart)"
    )
    cache.committed.cache_clear()
