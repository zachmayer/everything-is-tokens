import math
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd
import pytest

from everything_is_tokens import cross_entropy, report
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


def document(doc_id: str, text: str) -> Document:
    return Document(doc_id, text, datetime(2026, 11, 2, tzinfo=UTC), "news")


def work_in(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Run in tmp_path, where the scores go, still reading the repo's baseline token counts."""
    monkeypatch.setattr(cross_entropy, "BASELINE_COUNTS", cross_entropy.BASELINE_COUNTS.resolve())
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
    documents = [document("d1", "# T\nword"), document("d2", "# T\nword word")]  # 8 bytes and 13
    weak, strong = model("weak"), model("strong")
    save(weak, documents[0], 8, 0.1)
    save(weak, documents[1], 4, 0.1)
    save(strong, documents[0], 2, 0.2)
    save(strong, documents[1], 2, 0.2)
    pairs = report.pairs([weak, strong], documents)
    assert len(pairs) == 2 * len(documents)
    table = report.model_table(pairs, [weak, strong])
    assert list(table.index) == ["strong", "weak"]
    assert math.isclose(table.loc["weak", "cross_entropy"], (8 + 4) / (8 + 13))
    assert math.isclose(table.loc["strong", "scoring_seconds"], 0.4)
    assert math.isclose(table.loc["strong", "load_seconds"], 100.0)


def test_pairs_names_every_unscored_pair(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [document("d1", "# T\nword"), document("d2", "# T\nword")]
    save(model("strong"), documents[0], 2, 0.2)
    with pytest.raises(ValueError, match="d2 x strong"):
        report.pairs([model("strong")], documents)


def test_the_pooled_score_scores_the_documents_as_one_text() -> None:
    pairs = pd.DataFrame(  # a short document and one three times as long
        {"model": "m", "bytes": [10, 30], "cross_entropy": [1.0, 2.0], "baseline": [4.0, 4.0]}
    )
    pooled = report.pooled(pairs)
    assert math.isclose(pooled.loc["m", "score"], 1 - (10 + 60) / (40 + 120))  # not 1 - 1.5 / 4
    assert math.isclose(pooled.loc["m", "cross_entropy"], (10 + 60) / (10 + 30))


def test_the_ranking_is_a_markdown_table_best_first() -> None:
    table = pd.DataFrame(
        {
            "score": [0.87, 0.85],
            "cross_entropy": [0.334, 0.35],
            "usd_per_1000": [2.37, 0.9],
            "size_gb": [62.5, 13.75],
            "precision": ["bfloat16", "MXFP4"],
            "moe": [False, True],
        },
        index=["big", "small"],
    )
    lines = report.ranking(table, {"big": "big", "small": "small (chat)"}).splitlines()
    assert [cell.strip() for cell in lines[0].strip("|").split("|")] == [
        "Rank",
        "Model",
        "Score",
        "Size (GB)",
        "Cost per 1,000 documents",
        "Precision",
        "Mixture of experts",
    ]
    assert [cell.strip() for cell in lines[2].strip("|").split("|")] == [
        "1",
        "big",
        "0.870",
        "62.5",
        "$2.37",
        "bfloat16",
        "No",
    ]
    assert [cell.strip() for cell in lines[3].strip("|").split("|")] == [
        "2",
        "small (chat)",
        "0.850",
        "13.8",
        "$0.90",
        "MXFP4",
        "Yes",
    ]


def test_replace_table_rewrites_only_between_markers() -> None:
    readme = "intro\n<!-- results:start -->\nold\n<!-- results:end -->\noutro\n"
    assert (
        report.replace_table(readme, "new")
        == "intro\n<!-- results:start -->\nnew\n<!-- results:end -->\noutro\n"
    )


def test_replace_table_needs_the_markers() -> None:
    with pytest.raises(ValueError, match="unpack"):
        report.replace_table("no markers", "new")


def test_the_swap_gap_is_twice_the_standard_error_of_the_neighbours_score_gap() -> None:
    # b loses 0, 10, 0 and 10 nats more than a, against a baseline of 200 nats a document: a gap of 20 / 800,
    # which every document would share as 5 nats. The residuals are -5, 5, -5 and 5.
    loss = pd.DataFrame({"a": [100.0, 100.0, 100.0, 100.0], "b": [100.0, 110.0, 100.0, 110.0]})
    baseline = pd.Series([200.0, 200.0, 200.0, 200.0])
    assert math.isclose(report.swap_gap(loss, baseline), 2 * math.sqrt(4 / 3 * 100) / 800)


def test_a_gap_every_document_shares_cannot_swap() -> None:
    # b loses a tenth of the baseline more than a on every document, long or short
    loss = pd.DataFrame({"a": [100.0, 200.0, 300.0], "b": [120.0, 240.0, 310.0]})
    baseline = pd.Series([200.0, 400.0, 100.0])
    assert math.isclose(report.swap_gap(loss, baseline), 0.0, abs_tol=1e-12)


def test_the_swap_gap_is_the_median_over_neighbouring_pairs() -> None:
    noisy = pd.Series([120.0, 140.0, 120.0, 140.0])
    loss = pd.DataFrame({"a": 100.0, "b": 110.0, "c": noisy, "d": noisy + 10})
    baseline = pd.Series([200.0] * 4)
    one = report.swap_gap(loss[["b", "c"]], baseline)
    assert one > 0
    # a-b and c-d never move; b-c does: the median of 0, one and 0
    assert math.isclose(report.swap_gap(loss, baseline), 0.0, abs_tol=1e-12)
    assert math.isclose(report.swap_gap(loss[["a", "b", "c"]], baseline), one / 2)  # of two pairs: their mean


def test_the_swap_gap_matches_documents_by_name() -> None:
    loss = pd.DataFrame({"a": [100.0, 200.0], "b": [110.0, 240.0]}, index=["short", "long"])
    baseline = pd.Series({"long": 400.0, "short": 200.0})
    assert report.swap_gap(loss, baseline) == report.swap_gap(loss, baseline[["short", "long"]])


def test_the_pooled_swap_gap_is_of_the_models_losses_over_the_baselines() -> None:
    pairs = pd.DataFrame(  # a document of 100 bytes and one of 200
        {
            "doc_id": ["d1", "d1", "d2", "d2"],
            "model": ["a", "b", "a", "b"],
            "bytes": [100, 100, 200, 200],
            "cross_entropy": [1.0, 1.1, 1.0, 1.2],
            "baseline": [2.0, 2.0, 3.0, 3.0],
        }
    )
    loss = pd.DataFrame({"a": [100.0, 200.0], "b": [110.0, 240.0]}, index=["d1", "d2"])
    gap = report.pooled_swap_gap(pairs, ["a", "b"])
    assert gap > 0
    assert math.isclose(gap, report.swap_gap(loss, pd.Series({"d1": 200.0, "d2": 600.0})))


def test_the_swap_note_gives_the_gap_to_one_significant_figure() -> None:
    assert report.swap_note(0.00104) == (
        "Models within about 0.001 of each other could swap on another month's posts: the ranking is noisy."
    )
    assert "about 0.003 of" in report.swap_note(0.0026)
    assert "about 0.00005 of" in report.swap_note(0.000049)
