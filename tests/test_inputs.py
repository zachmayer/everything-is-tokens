import hashlib
import json
import tomllib
from collections import defaultdict
from pathlib import Path

import pytest
from packaging.markers import Marker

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
from everything_is_tokens.score import GPU_PACKAGES_SHA256, TRANSFORMERS_VERSION, VLLM_VERSION

GEMMA = """
[gemma]  # the short name
hf = "google/gemma-4-31B"
revision = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
gpu = "H100!"
start_token = "<bos>"
trust_remote_code = false
base = true
gated = false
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


LINUX = {  # where scores are made: Modal, or your own NVIDIA GPU
    "sys_platform": "linux",
    "platform_machine": "x86_64",
    "platform_system": "Linux",
    "os_name": "posix",
    "python_version": "3.12",
    "python_full_version": "3.12.12",
    "implementation_name": "cpython",
    "platform_python_implementation": "CPython",
    "extra": "",
}


def gpu_packages_on_linux() -> list[str]:
    """name==version of every package uv.lock's gpu extra installs on Linux: vllm, transformers and
    everything they depend on, following each dependency that applies there."""
    packages = defaultdict(list)
    for package in tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))["package"]:
        packages[package["name"]].append(package)

    def applies(dependency: dict) -> bool:
        return "marker" not in dependency or Marker(dependency["marker"]).evaluate(LINUX)

    def named(dependency: dict) -> dict:  # a name locked at two versions comes with the version it means
        (package,) = [
            p for p in packages[dependency["name"]] if dependency.get("version", p["version"]) == p["version"]
        ]
        return package

    (project,) = packages["everything-is-tokens"]
    todo = [dependency for dependency in project["optional-dependencies"]["gpu"] if applies(dependency)]
    seen: dict[tuple[str, str], set[str]] = {}
    while todo:
        dependency = todo.pop()
        package = named(dependency)
        key, extras = (package["name"], package["version"]), set(dependency.get("extra", []))
        if key in seen and extras <= seen[key]:
            continue
        seen[key] = seen.get(key, set()) | extras
        todo += [d for d in package.get("dependencies", []) if applies(d)]
        todo += [d for e in extras for d in package.get("optional-dependencies", {}).get(e, []) if applies(d)]
    return sorted(f"{name}=={version}" for name, version in seen)


def test_the_gpu_extra_pins_the_versions_in_the_cache_key() -> None:
    assert {f"vllm=={VLLM_VERSION}", f"transformers=={TRANSFORMERS_VERSION}"} <= set(gpu_packages_on_linux())


def test_parse_models_wants_a_full_commit_hash() -> None:
    with pytest.raises(ValueError, match="full commit hash"):
        parse_models(GEMMA.replace("a" * 40, "main"))


def test_the_gpu_packages_are_the_ones_the_scores_were_made_with() -> None:
    """A changed version in uv.lock (a Dependabot bump of torch, say) can change every score without
    changing SCORING: bump SCORER_VERSION, which redoes every score, and update GPU_PACKAGES_SHA256."""
    locked = "\n".join(gpu_packages_on_linux()).encode("utf-8")
    assert hashlib.sha256(locked).hexdigest() == GPU_PACKAGES_SHA256, hashlib.sha256(locked).hexdigest()


def test_every_document_is_listed_with_its_domain_source_and_url() -> None:
    listed = {listing.file: listing for listing in collect.read_manifest()}
    paths = sorted(DOCUMENTS.glob("*.md"))
    assert sorted(listed) == [path.name for path in paths]
    for path in paths:
        front = front_matter(path.read_text(encoding="utf-8"))
        row = listed[path.name]
        assert (front["domain"], front["source"], front["url"]) == (row.domain, row.source, row.url)
