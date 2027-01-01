import hashlib
import tomllib
from collections import defaultdict
from pathlib import Path

from hypothesis import given
from hypothesis import strategies as st
from packaging.markers import Marker

from everything_is_tokens.score import (
    GPU_PACKAGES_SHA256,
    TRANSFORMERS_VERSION,
    VLLM_VERSION,
    places,
    windows,
)


@given(st.integers(1, 5000), st.integers(2, 600))
def test_windows_score_every_token_once_with_half_a_window_of_context(n: int, size: int) -> None:
    spans = windows(n, size)
    scored = [position for _, end, first in spans for position in range(first, end)]
    assert scored == list(range(n))
    for index, (start, end, first) in enumerate(spans):
        assert 0 <= start <= first < end <= n
        assert end - start <= size
        if index:
            assert first - start >= size // 2


@given(st.integers(1, 5000), st.integers(2, 600))
def test_each_token_is_read_at_its_own_place_in_a_prompt(n: int, size: int) -> None:
    tokens = list(range(1, n + 1))  # all different, so any other place would read another token
    prompts = [[0, *tokens[start:end]] for start, end, _ in windows(n, size)]
    assert [prompts[window][place] for window, place in places(n, size)] == tokens


def test_a_short_document_is_one_window() -> None:
    assert windows(10, 4094) == [(0, 10, 0)]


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


def test_the_gpu_packages_are_the_ones_the_scores_were_made_with() -> None:
    """A changed version in uv.lock (a Dependabot bump of torch, say) can change every score without
    changing SCORING's other parts: set GPU_PACKAGES_SHA256 to the new hash, which redoes every score."""
    locked = "\n".join(gpu_packages_on_linux()).encode("utf-8")
    assert hashlib.sha256(locked).hexdigest() == GPU_PACKAGES_SHA256, hashlib.sha256(locked).hexdigest()
