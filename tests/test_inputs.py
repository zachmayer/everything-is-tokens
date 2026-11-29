import json
from pathlib import Path

import pytest

from blackbox_bpb.inputs import Document, Model, is_scored, parse_models, read_documents, score_path
from blackbox_bpb.remote import SCORING


def test_parse_models_reads_names_flags_and_comments() -> None:
    text = "# header\norg/a\n\norg/b trust_remote_code  # needs repo code\n"
    assert parse_models(text) == [
        Model("org/a", trust_remote_code=False),
        Model("org/b", trust_remote_code=True),
    ]


def test_parse_models_rejects_a_model_listed_twice() -> None:
    with pytest.raises(ValueError, match="listed twice"):
        parse_models("org/a\norg/a trust_remote_code\n")


def test_parse_models_rejects_unknown_flags() -> None:
    with pytest.raises(ValueError, match="Unknown flag"):
        parse_models("org/a trust_me\n")


def test_read_documents_names_each_by_its_file_and_skips_front_matter(tmp_path: Path) -> None:
    (tmp_path / "doc_b.md").write_text("---\nurl: u\n---\n\n# B\n\nbody b\n")
    (tmp_path / "doc_a.md").write_text("# A\n\nbody a\n")
    assert read_documents(tmp_path) == [
        Document("doc_a", "# A\n\nbody a\n"),
        Document("doc_b", "# B\n\nbody b\n"),
    ]


def test_a_score_counts_only_for_the_text_it_was_made_from(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = Document("doc", "# A\n\nbody")
    path = score_path(document.doc_id, "org/model")
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"text_sha256": document.sha256, "scoring": SCORING}))
    assert is_scored(document, "org/model")
    assert not is_scored(Document("doc", "# A\n\nedited body"), "org/model")
    assert not is_scored(document, "org/other")
    path.write_text(json.dumps({"text_sha256": document.sha256, "scoring": "older scoring code"}))
    assert not is_scored(document, "org/model")


def test_score_path_has_one_file_per_pair() -> None:
    assert score_path("doc", "org/model") == Path("scores/doc/org/model.json")
