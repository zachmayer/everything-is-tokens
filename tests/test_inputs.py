import json
from pathlib import Path

import pytest

from blackbox_bpb.inputs import Document, Model, is_scored, parse_models, read_documents, score_path
from blackbox_bpb.remote import SCORING

GEMMA = """
[gemma]  # the short name
hf = "google/gemma-4-31B"
revision = "abc123"
gpu = "H100!"
start_token = "<bos>"
trust_remote_code = false
"""


def model(start_token: str = "<bos>") -> Model:
    return Model("gemma", "google/gemma-4-31B", "abc123", "H100!", start_token, trust_remote_code=False)


def test_parse_models_reads_one_table_per_model() -> None:
    assert parse_models(GEMMA) == [model()]


def test_parse_models_requires_exactly_the_model_keys() -> None:
    with pytest.raises(ValueError, match="needs exactly"):
        parse_models(GEMMA.replace('gpu = "H100!"\n', ""))
    with pytest.raises(ValueError, match="needs exactly"):
        parse_models(GEMMA + "temperature = 0.5\n")


def test_parse_models_checks_types_and_names() -> None:
    with pytest.raises(TypeError, match="trust_remote_code should be a bool"):
        parse_models(GEMMA.replace("trust_remote_code = false", 'trust_remote_code = "no"'))
    with pytest.raises(ValueError, match="Model name"):
        parse_models(GEMMA.replace("[gemma]", '["gemma 4"]'))


def test_read_documents_requires_a_title_and_a_body(tmp_path: Path) -> None:
    (tmp_path / "doc.md").write_text("no title here\n")
    with pytest.raises(ValueError, match="Title"):
        read_documents(tmp_path)


def test_read_documents_names_each_by_its_file_and_skips_front_matter(tmp_path: Path) -> None:
    (tmp_path / "doc_b.md").write_text("---\nurl: u\n---\n\n# B\n\nbody b\n")
    (tmp_path / "doc_a.md").write_text("# A\n\nbody a\n")
    assert read_documents(tmp_path) == [
        Document("doc_a", "# A\n\nbody a\n"),
        Document("doc_b", "# B\n\nbody b\n"),
    ]


def test_a_score_counts_only_for_the_same_text_model_config_and_scoring_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = Document("doc", "# A\n\nbody")
    path = score_path(document.doc_id, "gemma")
    path.parent.mkdir(parents=True)
    record = {"text_sha256": document.sha256, "config_sha256": model().config_sha256, "scoring": SCORING}
    path.write_text(json.dumps(record))
    assert is_scored(document, model())
    assert not is_scored(Document("doc", "# A\n\nedited body"), model())
    assert not is_scored(document, model(start_token="<eos>"))
    path.write_text(json.dumps(record | {"scoring": "older scoring code"}))
    assert not is_scored(document, model())


def test_score_path_has_one_file_per_pair() -> None:
    assert score_path("doc", "gemma") == Path("scores/doc/gemma.json")


def test_parse_models_explains_an_unquoted_dotted_name() -> None:
    with pytest.raises(ValueError, match="quote a name with dots"):
        parse_models(GEMMA.replace("[gemma]", "[gemma.4]"))
    assert parse_models(GEMMA.replace("[gemma]", '["gemma.4"]'))[0].name == "gemma.4"
