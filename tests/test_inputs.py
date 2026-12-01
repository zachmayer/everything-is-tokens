import hashlib
import json
from pathlib import Path

import pytest

from everything_is_tokens import collect
from everything_is_tokens.inputs import (
    DOCUMENTS,
    Document,
    Model,
    check_fresh,
    front_matter,
    parse_models,
    read_document,
    read_documents,
)
from everything_is_tokens.score import REQUIREMENTS, REQUIREMENTS_SHA256, TRANSFORMERS_VERSION, VLLM_VERSION

GEMMA = """
[gemma]  # the short name
hf = "google/gemma-4-31B"
revision = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
gpu = "H100!"
start_token = "<bos>"
trust_remote_code = false
base = true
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
    )


def test_parse_models_reads_one_table_per_model() -> None:
    assert parse_models(GEMMA) == [model()]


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


def test_the_modal_lock_pins_the_versions_in_the_cache_key() -> None:
    pins = set(REQUIREMENTS.read_text().splitlines())
    assert {
        f"vllm=={VLLM_VERSION}",
        f"transformers=={TRANSFORMERS_VERSION}",
    } <= pins


def test_parse_models_wants_a_full_commit_hash() -> None:
    with pytest.raises(ValueError, match="full commit hash"):
        parse_models(GEMMA.replace("a" * 40, "main"))


def test_the_gpu_packages_are_the_ones_the_scores_were_made_with() -> None:
    """A changed pin (a Dependabot bump of torch, say) can change every score without changing SCORING:
    bump SCORER_VERSION, which redoes every score, and update REQUIREMENTS_SHA256."""
    assert hashlib.sha256(REQUIREMENTS.read_bytes()).hexdigest() == REQUIREMENTS_SHA256


def test_every_document_is_listed_with_its_domain_source_and_url() -> None:
    listed = {listing.file: listing for listing in collect.read_manifest()}
    paths = sorted(DOCUMENTS.glob("*.md"))
    assert sorted(listed) == [path.name for path in paths]
    for path in paths:
        front = front_matter(path.read_text(encoding="utf-8"))
        row = listed[path.name]
        assert (front["domain"], front["source"], front["url"]) == (row.domain, row.source, row.url)
