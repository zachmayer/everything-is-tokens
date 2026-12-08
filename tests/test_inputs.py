import csv
import json
from pathlib import Path

import pytest

from everything_is_tokens import collect, inputs
from everything_is_tokens.inputs import (
    CALIBRATIONS,
    DOCUMENTS,
    MODELS,
    Document,
    Model,
    check_fresh,
    parse_models,
    read_document,
    read_documents,
    split_front_matter,
)

GEMMA = """
[gemma]  # the short name
hf = "google/gemma-4-31B"
revision = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
gpu = "H100!"
start_token = "<bos>"
trust_remote_code = false
base = true
gated = false
size_gb = 62.5
precision = "bfloat16"
moe = false
"""


def model(start_token: str = "<bos>") -> Model:
    return Model(
        "gemma",
        "google/gemma-4-31B",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "H100!",
        start_token,
        trust_remote_code=False,
        base=True,
        gated=False,
        size_gb=62.5,
        precision="bfloat16",
        moe=False,
    )


def test_parse_models_reads_one_table_per_model() -> None:
    assert parse_models(GEMMA) == [model()]


def test_a_calibration_prints_an_entry_parse_models_accepts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(inputs, "CALIBRATIONS", tmp_path)
    printed = inputs.save_calibration(
        "gemma",
        model().spec,
        "2026-10-01T00:00:00+00:00",
        [{"token": "<bos>", "nats": 1.0}, {"token": "<eos>", "nats": 2.0}],
        base=True,
        gated=False,
        size_gb=62.5,
        precision="bfloat16",
        moe=False,
    )
    assert parse_models(printed[printed.index("[") :]) == [model()]
    assert (tmp_path / "gemma.json").is_file()


def test_parse_models_requires_exactly_the_model_keys() -> None:
    with pytest.raises(ValueError, match="needs exactly"):
        parse_models(GEMMA.replace('gpu = "H100!"\n', ""))
    with pytest.raises(ValueError, match="needs exactly"):
        parse_models(GEMMA + "temperature = 0.5\n")


def test_parse_models_checks_types_and_names() -> None:
    with pytest.raises(ValueError, match="trust_remote_code should be a bool"):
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


def test_parse_models_explains_an_unquoted_dotted_name() -> None:
    with pytest.raises(ValueError, match="quote a name with dots"):
        parse_models(GEMMA.replace("[gemma]", "[gemma.4]"))
    assert parse_models(GEMMA.replace("[gemma]", '["gemma.4"]'))[0].name == "gemma.4"


def test_check_fresh_wants_one_month_and_weights_from_before_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "inputs" / "calibrations").mkdir(parents=True)
    calibrations = tmp_path / "inputs" / "calibrations"
    record = json.dumps(
        {
            "hf": "google/gemma-4-31B",
            "revision": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            "weights_committed": "2026-10-31T23:00:00.000Z",
        }
    )
    (calibrations / "gemma.json").write_text(record)
    november = [Document("a", "# A\nx", "2026-11-02T00:00:00+00:00"), Document("b", "# B\ny", "2026-11-30")]
    assert check_fresh(november, [model("<bos>")]) == "2026-11"
    with pytest.raises(ValueError, match="one month"):
        check_fresh([*november, Document("c", "# C\nz", "2026-10-30")], [model("<bos>")])
    with pytest.raises(ValueError, match="not eligible"):
        check_fresh([Document("a", "# A\nx", "2026-10-15")], [model("<bos>")])
    (calibrations / "gemma.json").write_text(
        record.replace("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb")
    )
    with pytest.raises(ValueError, match="recalibrate"):
        check_fresh(november, [model("<bos>")])


def test_read_document_keeps_the_publication_date(tmp_path: Path) -> None:
    path = tmp_path / "news_x_1.md"
    path.write_text(
        "---\nurl: https://example.com/a\npublished: 2026-11-05T00:00:00+00:00\n---\n\n# Title\nBody\n"
    )
    document = read_document(path)
    assert (document.text, document.published) == ("# Title\nBody\n", "2026-11-05T00:00:00+00:00")


def test_parse_models_wants_a_full_commit_hash() -> None:
    with pytest.raises(ValueError, match="full commit hash"):
        parse_models(GEMMA.replace("a" * 40, "main"))


def test_every_document_is_listed_with_its_domain_source_and_url() -> None:
    with collect.MANIFEST.open(encoding="utf-8", newline="") as file:
        listed = {row.pop("file"): row for row in csv.DictReader(file)}
    assert sorted(listed) == sorted(path.name for path in DOCUMENTS.glob("*.md"))
    for name, row in listed.items():
        front, _ = split_front_matter((DOCUMENTS / name).read_text(encoding="utf-8"))
        assert row == {key: front[key] for key in ("domain", "source", "url")}


def test_models_toml_matches_its_calibrations() -> None:
    """After adding a model or changing its revision, GPU or trust_remote_code: make calibrate."""
    for model in parse_models(MODELS.read_text()):
        path = CALIBRATIONS / f"{model.name}.json"
        assert path.exists(), f"{model.name}: no {path}; run make calibrate"
        calibration = json.loads(path.read_text())
        for key in ("hf", "revision", "gpu", "trust_remote_code"):
            assert calibration[key] == getattr(model, key), f"{model.name}: {key} differs from {path}"
        assert "weights_committed" in calibration, f"{model.name}: {path} has no weights_committed"
        best = min(calibration["candidates"], key=lambda candidate: candidate["nats"])
        assert model.start_token == best["token"], f"{model.name}: {path} picks {best['token']!r}"
