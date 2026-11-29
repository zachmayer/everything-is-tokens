import math

import click
import pytest

from blackbox_bpb.cli import build_results, replace_table
from blackbox_bpb.inputs import Document, Model


def record(logprob_bits: float, usd: float) -> dict:
    return {
        "char_start": [0],
        "char_end": [4],
        "logprob": [-logprob_bits * math.log(2)],
        "rank": [1],
        "top_token": ["word"],
        "usd": usd,
    }


def test_build_results_averages_bits_per_byte_over_documents_and_sorts_best_first() -> None:
    documents = [Document("d1", "word"), Document("d2", "word")]
    models = [Model("weak", trust_remote_code=False), Model("strong", trust_remote_code=False)]
    records = {
        ("d1", "weak"): record(8, 0.1),
        ("d2", "weak"): record(4, 0.1),
        ("d1", "strong"): record(2, 0.2),
        ("d2", "strong"): record(2, 0.2),
    }
    pairs, model_rows, _ = build_results(documents, models, records)
    assert len(pairs) == len(documents) * len(models)
    assert [row["model"] for row in model_rows] == ["strong", "weak"]
    assert math.isclose(model_rows[1]["bits_per_byte"], (8 / 4 + 4 / 4) / 2)
    assert math.isclose(model_rows[0]["usd"], 0.4)


def test_replace_table_rewrites_only_between_markers() -> None:
    readme = "intro\n<!-- results:start -->\nold\n<!-- results:end -->\noutro\n"
    assert replace_table(readme, "new") == "intro\n<!-- results:start -->\nnew\n<!-- results:end -->\noutro\n"


def test_replace_table_needs_the_markers() -> None:
    with pytest.raises(click.ClickException):
        replace_table("no markers", "new")
