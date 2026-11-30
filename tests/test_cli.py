import math

import click
import pytest

from blackbox_bpb.cli import build_results, replace_table
from blackbox_bpb.inputs import Document, Model


def model(name: str) -> Model:
    return Model(name, f"org/{name}", "rev", "H100!", "<s>", trust_remote_code=False, base=True)


def record(nats: float, seconds: float) -> dict:
    return {
        "call_id": "c",
        "char_start": [0],
        "char_end": [4],
        "logprob": [-nats],
        "rank": [1],
        "top_token": ["word"],
        "seconds": seconds,
        "call_load_seconds": 100.0,
    }


def test_build_results_averages_nats_per_byte_over_documents_and_sorts_best_first() -> None:
    documents = [Document("d1", "# T\nword"), Document("d2", "# T\nword")]
    models = [model("weak"), model("strong")]
    records = {
        ("d1", "weak"): record(8, 0.1),
        ("d2", "weak"): record(4, 0.1),
        ("d1", "strong"): record(2, 0.2),
        ("d2", "strong"): record(2, 0.2),
    }
    pairs, model_rows, _ = build_results(
        documents, models, lambda doc, model: records[(doc.doc_id, model.name)]
    )
    assert len(pairs) == len(documents) * len(models)
    assert [row["model"] for row in model_rows] == ["strong", "weak"]
    assert math.isclose(model_rows[1]["nats_per_byte"], (8 / 8 + 4 / 8) / 2)
    assert math.isclose(model_rows[0]["scoring_seconds"], 0.4)
    assert math.isclose(model_rows[0]["load_seconds"], 100.0)


def test_replace_table_rewrites_only_between_markers() -> None:
    readme = "intro\n<!-- results:start -->\nold\n<!-- results:end -->\noutro\n"
    assert replace_table(readme, "new") == "intro\n<!-- results:start -->\nnew\n<!-- results:end -->\noutro\n"


def test_replace_table_needs_the_markers() -> None:
    with pytest.raises(click.ClickException):
        replace_table("no markers", "new")


def test_build_results_names_every_unscored_pair() -> None:
    documents = [Document("d1", "# T\nword"), Document("d2", "# T\nword")]
    with pytest.raises(click.ClickException, match="d2 x strong"):
        build_results(
            documents, [model("strong")], lambda doc, _: record(2, 0.2) if doc.doc_id == "d1" else None
        )
