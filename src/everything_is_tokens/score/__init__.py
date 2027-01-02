"""Scoring: engine.py runs a model over each document on one GPU, and cache.py keeps the results in
outputs/scores/. This module holds what decides a score besides the text and the model, and the shapes
passed between the two. It imports only the standard library, so every machine can import it: the engine
needs vLLM, which only the gpu extra installs."""

from typing import TypedDict

VLLM_VERSION = "0.36.0"
TRANSFORMERS_VERSION = "5.27.1"
SCORER_VERSION = 6  # bump when a change alters scores, so every cached score is redone
# Every package the scores ran with: vllm, transformers and their dependencies on Linux, as uv.lock's gpu
# extra pins them, hashed. A change to any of them can change scores, so the hash is part of SCORING, and a
# new one redoes every score; tests/test_score.py holds it to uv.lock.
GPU_PACKAGES_SHA256 = "6c3eb369952d85daa25ef7c1563ceae808b758b4acacc04739707cb8f487e56c"
MAX_MODEL_LEN = 4096  # fixed for every model and document; every model here supports at least this
# Text tokens per prompt: the start token comes first, and vLLM needs room for the one generated token.
WINDOW = MAX_MODEL_LEN - 2
# Tokens per prefill step. It bounds the prompt log-prob tensors (tokens x vocabulary, float32), which
# vLLM's memory profiling doesn't count: 2,048 x 262,144 (Gemma's vocabulary) x 4 bytes is 2 GB.
BATCHED_TOKENS = 2048
# Everything that decides a score besides the text and the model's entry: part of every cache key.
SCORING = (
    f"vllm {VLLM_VERSION}, transformers {TRANSFORMERS_VERSION}, scorer {SCORER_VERSION}, "
    f"packages {GPU_PACKAGES_SHA256[:12]}, bfloat16, {WINDOW}-token windows"
)
GPU_USD_PER_HOUR = {"L4": 0.80, "H100": 3.95, "H200": 4.54}  # Modal list prices, checked 2026-12-01
# Copies of the weights vLLM doesn't load: the original checkpoint (gpt-oss) and Apple Metal weights.
DUPLICATE_WEIGHTS = ["original/*", "metal/*"]
# Repos vLLM loads only in Mistral's own format (params.json, consolidated*.safetensors), as their Hugging
# Face config names no text model vLLM knows. Every other repo loads in Hugging Face format, and its
# Mistral-format copy, if any, isn't downloaded. Delete an entry once vLLM reads its Hugging Face config.
MISTRAL_FORMAT = {"mistralai/Mistral-Small-4-119B-2603"}


class ModelSpec(TypedDict):
    hf: str
    revision: str
    gpu: str  # one Modal GPU: "L4", "H100!" (no substitution) or "H200"
    start_token: str | None  # None only when calibrating, which tries the candidates
    trust_remote_code: bool


class TextResult(TypedDict):
    call_id: str  # one per model load: its load time is shared by its texts
    load_seconds: float  # tokenizer, model startup and one full-window warm-up pass
    seconds: float  # scoring time for this text
    logprobs: list[float]  # each of the text's tokens: ln p(actual token | the real text before it)


class Candidate(TypedDict):
    token: str
    nats: float  # the calibration text's cross-entropy (natural log) from this token, over every start tried


def gpu_usd_per_hour(gpu: str) -> float:
    return GPU_USD_PER_HOUR[gpu.rstrip("!")]


def skipped_files(hf: str) -> list[str]:
    """The repo's files a run doesn't download, as glob patterns: the duplicate copies of its weights, and
    whichever of a Mistral repo's two formats isn't loaded."""
    return [*DUPLICATE_WEIGHTS, "model-*" if hf in MISTRAL_FORMAT else "consolidated*"]


def windows(n: int, size: int = WINDOW) -> list[tuple[int, int, int]]:
    """(start, end, first_scored) for each prompt over n tokens: windows of at most size tokens, each
    starting half a window after the one before, scoring the tokens the one before didn't reach. Every
    token is scored once; after the first window, each has at least size // 2 tokens before it."""
    spans, start, scored_to = [], 0, 0
    while True:
        end = min(start + size, n)
        spans.append((start, end, scored_to))
        if end == n:
            return spans
        scored_to = end
        start += size // 2


def places(n: int, size: int = WINDOW) -> list[tuple[int, int]]:
    """(window, place) for each of n tokens: the window that scores it, and its place in that window's
    prompt, whose place 0 is the start token."""
    return [
        (window, position - start + 1)
        for window, (start, end, first_scored) in enumerate(windows(n, size))
        for position in range(first_scored, end)
    ]
