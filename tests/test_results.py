import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from everything_is_tokens import analysis, results
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import TextResult, cache


def model(name: str) -> Model:
    return Model(
        name,
        f"org/{name}",
        "rev",
        "H100!",
        "<s>",
        trust_remote_code=False,
        base=True,
        gated=False,
        size_gb=1.0,
        precision="bfloat16",
        moe=False,
    )


def work_in(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Run in tmp_path, where the scores go, still reading the repo's baseline token counts."""
    monkeypatch.setattr(analysis, "ENGLISH", analysis.ENGLISH.resolve())
    monkeypatch.chdir(tmp_path)


def save(model: Model, document: Document, nats: float, seconds: float) -> None:
    cache.save(
        model,
        document,
        TextResult(call_id=model.name, load_seconds=100.0, seconds=seconds, logprobs=[-nats]),
    )


def test_pairs_and_models_pool_the_documents_and_rank_best_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [  # 8 bytes and 13
        Document("code_a_1", "# T\nword", domain="code"),
        Document("math_b_2", "# T\nword word", domain="math"),
    ]
    weak, strong = model("weak"), model("strong")
    save(weak, documents[0], 8, 0.1)
    save(weak, documents[1], 4, 0.1)
    save(strong, documents[0], 2, 0.2)
    save(strong, documents[1], 2, 0.2)
    pairs = results.pairs([weak, strong], documents)
    assert len(pairs) == 2 * len(documents)
    table = results.model_table(pairs, [weak, strong])
    assert list(table.index) == ["strong", "weak"]
    assert math.isclose(table.loc["weak", "cross_entropy"], (8 + 4) / (8 + 13))
    assert math.isclose(table.loc["strong", "scoring_seconds"], 0.4)
    assert math.isclose(table.loc["strong", "load_seconds"], 100.0)


def test_pairs_names_every_unscored_pair(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [Document("d1", "# T\nword"), Document("d2", "# T\nword")]
    save(model("strong"), documents[0], 2, 0.2)
    with pytest.raises(ValueError, match="d2 x strong"):
        results.pairs([model("strong")], documents)


def test_the_pooled_score_scores_the_documents_as_one_text() -> None:
    pairs = pd.DataFrame(  # a short document and one three times as long
        {"model": "m", "bytes": [10, 30], "cross_entropy": [1.0, 2.0], "baseline": [4.0, 4.0]}
    )
    pooled = results.pooled(pairs)
    assert math.isclose(pooled.loc["m", "score"], 1 - (10 + 60) / (40 + 120))  # not 1 - 1.5 / 4
    assert math.isclose(pooled.loc["m", "cross_entropy"], (10 + 60) / (10 + 30))


def test_the_ranking_is_a_markdown_table_best_first() -> None:
    table = pd.DataFrame(
        {
            "score": [0.87, 0.85],
            "cross_entropy": [0.334, 0.35],
            "usd_per_1000": [2.37, 0.9],
            "rank_low": [1, 1],
            "rank_high": [2, 2],
        },
        index=["big", "small"],
    )
    lines = results.ranking(table, {"big": "big", "small": "small (chat)"}).splitlines()
    assert [cell.strip() for cell in lines[0].strip("|").split("|")] == [
        "Rank",
        "Model",
        "Score",
        "Cost per 1,000 documents",
    ]
    assert [cell.strip() for cell in lines[3].strip("|").split("|")] == [
        "1\u20132",
        "small (chat)",
        "0.850",
        "$0.90",
    ]


def test_replace_table_rewrites_only_between_markers() -> None:
    readme = "intro\n<!-- results:start -->\nold\n<!-- results:end -->\noutro\n"
    assert (
        results.replace_table(readme, "new")
        == "intro\n<!-- results:start -->\nnew\n<!-- results:end -->\noutro\n"
    )


def test_replace_table_needs_the_markers() -> None:
    with pytest.raises(ValueError, match="unpack"):
        results.replace_table("no markers", "new")


def test_rank_ranges_tell_a_clear_lead_from_a_tie() -> None:
    rng = np.random.default_rng(1)
    rows = []
    for doc in range(40):
        difficulty, domain = rng.uniform(0.5, 1.5), ("code", "news")[doc % 2]
        for name, edge in (("leader", 0.0), ("twin_a", 0.2), ("twin_b", 0.2)):
            noise = rng.normal(0, 0.01)
            loss = difficulty + edge + noise
            rows.append(
                {"doc_id": f"d{doc}", "domain": domain, "bytes": 1000, "model": name, "cross_entropy": loss}
            )
    low, high = results.rank_ranges(pd.DataFrame(rows), ["leader", "twin_a", "twin_b"], resamples=2000)
    assert (low[0], high[0]) == (1, 1)
    assert (low[1:], high[1:]) == ([2, 2], [3, 3])


def test_rank_ranges_rank_each_resample_as_one_text() -> None:
    # One document per domain, so every resample is these two. The short one favours a by more per byte
    # than the long one favours b, but b's total loss is lower: 1,150 nats against 1,200.
    rows = [
        {"doc_id": "long", "domain": "law", "bytes": 1000, "model": "a", "cross_entropy": 1.1},
        {"doc_id": "long", "domain": "law", "bytes": 1000, "model": "b", "cross_entropy": 1.0},
        {"doc_id": "short", "domain": "news", "bytes": 100, "model": "a", "cross_entropy": 1.0},
        {"doc_id": "short", "domain": "news", "bytes": 100, "model": "b", "cross_entropy": 1.5},
    ]
    assert results.rank_ranges(pd.DataFrame(rows), ["a", "b"], resamples=50) == ([2, 1], [2, 1])
