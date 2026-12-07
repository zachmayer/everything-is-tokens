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


def test_pairs_and_models_average_over_documents_and_rank_best_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [  # 8 bytes each
        Document("code_a_1", "# T\nword", domain="code"),
        Document("math_b_2", "# T\nword", domain="math"),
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
    assert math.isclose(table.loc["weak", "cross_entropy"], (8 / 8 + 4 / 8) / 2)
    assert math.isclose(table.loc["strong", "scoring_seconds"], 0.4)
    assert math.isclose(table.loc["strong", "load_seconds"], 100.0)
    views = results.views(pairs, [weak, strong])
    assert list(views) == ["all", "code", "math"]
    assert math.isclose(views["code"].loc["weak", "score"], 1 - 1.0 / pairs.loc[0, "baseline"])
    assert list(views["all"].index) == list(table.index)


def test_documents_of_one_domain_get_no_table_of_their_own(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [
        Document("news_a_1", "# T\nword", domain="news"),
        Document("news_b_2", "# T\nword", domain="news"),
    ]
    only = model("only")
    for document in documents:
        save(only, document, 4, 0.1)
    assert list(results.views(results.pairs([only], documents), [only])) == ["all"]


def test_pairs_names_every_unscored_pair(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    work_in(tmp_path, monkeypatch)
    documents = [Document("d1", "# T\nword"), Document("d2", "# T\nword")]
    save(model("strong"), documents[0], 2, 0.2)
    with pytest.raises(ValueError, match="d2 x strong"):
        results.pairs([model("strong")], documents)


def test_the_pooled_score_divides_mean_losses_not_averages_ratios() -> None:
    pairs = pd.DataFrame(
        {"model": "m", "domain": "news", "cross_entropy": [1.0, 1.0], "baseline": [2.0, 4.0]}
    )
    assert math.isclose(results.pooled(pairs, "model")["m"], 1 - 1 / 3)


def test_every_document_weighs_the_same_whatever_its_domain() -> None:
    pairs = pd.DataFrame(
        {
            "model": "m",
            "domain": ["code", "news", "news", "news"],
            "cross_entropy": [1.0, 2.0, 2.0, 2.0],
            "baseline": [4.0, 4.0, 4.0, 4.0],
        }
    )
    assert math.isclose(results.pooled(pairs, "model")["m"], 1 - 1.75 / 4.0)
    assert math.isclose(results.pooled(pairs, ["model", "domain"])["m", "news"], 1 - 2.0 / 4.0)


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
                {"doc_id": f"d{doc}", "domain": domain, "model": name, "baseline": 4.0, "cross_entropy": loss}
            )
    low, high = results.rank_ranges(pd.DataFrame(rows), ["leader", "twin_a", "twin_b"], resamples=2000)
    assert (low[0], high[0]) == (1, 1)
    assert (low[1:], high[1:]) == ([2, 2], [3, 3])
