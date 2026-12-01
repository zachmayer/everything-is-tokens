"""Scoring: engine.py runs a model over each document on one GPU, and cache.py keeps the results in
outputs/scores/. This module holds what decides a score besides the text and the model, and the shapes
passed between the two. It imports only the standard library, so every machine can import it: the engine
needs vLLM, which only the pinned GPU packages bring."""

from pathlib import Path
from typing import TypedDict

VLLM_VERSION = "0.34.0"
TRANSFORMERS_VERSION = "5.22.2"
SCORER_VERSION = 6  # bump when a change alters scores, so every cached score is redone
# Every package the engine runs with, pinned, so a rebuilt environment scores the same way.
REQUIREMENTS = Path(__file__).with_name("requirements.txt")
# Its hash when the scores were made. A change to any pin can change scores, so it needs SCORER_VERSION
# bumped (every score redone) and this updated; tests/test_inputs.py holds the two together.
REQUIREMENTS_SHA256 = "29075367201361c133c7e7c66d50843c16c7ca8340acbf55fd4dac761ecd301a"
MAX_MODEL_LEN = 4096  # fixed for every model and document; every model here supports at least this
# Text tokens per prompt: the start token comes first, and vLLM needs room for the one generated token.
WINDOW = MAX_MODEL_LEN - 2
# Tokens per prefill step. It bounds the prompt log-prob tensors (tokens x vocabulary, float32), which
# vLLM's memory profiling doesn't count: 2,048 x 262,144 (Gemma's vocabulary) x 4 bytes is 2 GB.
BATCHED_TOKENS = 2048
# Everything that decides a score besides the text and the model's entry: part of every cache key.
SCORING = (
    f"vllm {VLLM_VERSION}, transformers {TRANSFORMERS_VERSION}, scorer {SCORER_VERSION}, "
    f"bfloat16, {WINDOW}-token windows"
)
GPU_USD_PER_HOUR = {"H100": 3.95, "H200": 4.54}  # Modal list prices, checked 2026-11-30


class ModelSpec(TypedDict):
    hf: str
    revision: str
    gpu: str  # one Modal GPU: "H100!" (no substitution) or "H200"
    start_token: str | None  # None only when calibrating, which tries the candidates
    trust_remote_code: bool


class TextResult(TypedDict):
    call_id: str  # one per model load: its load time is shared by its texts
    load_seconds: float  # tokenizer, model startup and one full-window warm-up pass
    index: int  # which of the call's texts
    seconds: float  # scoring time for this text
    logprobs: list[float]  # each of the text's tokens: ln p(actual token | the real text before it)


class Candidate(TypedDict):
    token: str
    nats: float  # the calibration text's total cross-entropy (natural log), starting from this token


def gpu_usd_per_hour(gpu: str) -> float:
    return GPU_USD_PER_HOUR[gpu.rstrip("!")]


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
