import math
from pathlib import Path

import pandas as pd
import pytest

from everything_is_tokens import results
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import TextResult, cache


def model(name: str) -> Model:
    return Model(name, f"org/{name}", "rev", "H100!", "<s>", trust_remote_code=False, base=True)


def save(model: Model, document: Document, nats: float, seconds: float) -> None:
    cache.save(
        model,
        document,
        TextResult(call_id=model.name, load_seconds=100.0, index=0, seconds=seconds, logprobs=[-nats]),
    )


def test_pairs_and_models_average_over_documents_and_rank_best_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = [Document("code_a_1", "# T\nword"), Document("math_b_2", "# T\nword")]  # 8 bytes each
    weak, strong = model("weak"), model("strong")
    save(weak, documents[0], 8, 0.1)
    save(weak, documents[1], 4, 0.1)
    save(strong, documents[0], 2, 0.2)
    save(strong, documents[1], 2, 0.2)
    pairs = results.pairs([weak, strong], documents)
    assert len(pairs) == 2 * len(documents)
    table = results.model_table(pairs, [weak, strong])
    assert list(table.index) == ["strong", "weak"]
    assert math.isclose(table.loc["weak", "cross_entropy"], (8 / 8 + 4 / 8) / 2)
    assert math.isclose(table.loc["strong", "scoring_seconds"], 0.4)
    assert math.isclose(table.loc["strong", "load_seconds"], 100.0)
    domains = results.domain_table(pairs)
    assert list(domains.columns) == ["Overall", "Code", "Math"]
    assert math.isclose(domains.loc["weak", "Code"], 1 - 1.0 / pairs.loc[0, "baseline"])


def test_pairs_names_every_unscored_pair(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    documents = [Document("d1", "# T\nword"), Document("d2", "# T\nword")]
    save(model("strong"), documents[0], 2, 0.2)
    with pytest.raises(ValueError, match="d2 x strong"):
        results.pairs([model("strong")], documents)


def test_the_pooled_score_divides_mean_losses_not_averages_ratios() -> None:
    pairs = pd.DataFrame({"model": ["m", "m"], "cross_entropy": [1.0, 1.0], "baseline": [2.0, 4.0]})
    assert math.isclose(results.pooled(pairs, "model")["m"], 1 - 1 / 3)


def test_the_ranking_is_a_markdown_table_best_first() -> None:
    table = pd.DataFrame(
        {"score": [0.87, 0.85], "usd_per_document": [0.00237, 0.0009]}, index=["big", "small"]
    )
    lines = results.ranking(table, {"big": "big", "small": "small (chat)"}).splitlines()
    assert [cell.strip() for cell in lines[0].strip("|").split("|")] == [
        "Rank",
        "Model",
        "Score",
        "Cost per 1,000 documents",
    ]
    assert [cell.strip() for cell in lines[3].strip("|").split("|")] == [
        "2",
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


def test_tied_names_each_pair_of_neighbors() -> None:
    assert results.tied([]) == ""
    assert "Ranks 5\u20136 are a statistical tie" in results.tied([5])
    assert "Ranks 5\u20136, 8\u20139 and 9\u201310 are statistical ties" in results.tied([5, 8, 9])
