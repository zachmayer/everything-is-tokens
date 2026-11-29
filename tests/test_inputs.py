import json
from pathlib import Path

import pytest

from blackbox_bpb.inputs import Document, Model, parse_models, read_documents, score_path


def test_parse_models_reads_names_flags_and_comments() -> None:
    text = "# header\norg/a\n\norg/b trust_remote_code  # needs repo code\n"
    assert parse_models(text) == [
        Model("org/a", trust_remote_code=False),
        Model("org/b", trust_remote_code=True),
    ]


def test_parse_models_rejects_unknown_flags() -> None:
    with pytest.raises(ValueError, match="Unknown flag"):
        parse_models("org/a trust_me\n")


def test_read_documents_names_each_by_its_file(tmp_path: Path) -> None:
    (tmp_path / "doc_b.json").write_text(json.dumps({"title": "B", "url": "u", "text": "b", "extra": 1}))
    (tmp_path / "doc_a.json").write_text(json.dumps({"title": "A", "url": "u", "text": "a"}))
    assert read_documents(tmp_path) == [Document("doc_a", "a"), Document("doc_b", "b")]


def test_score_path_has_one_file_per_pair() -> None:
    assert score_path("doc", "org/model") == Path("scores/doc/org__model.json")
