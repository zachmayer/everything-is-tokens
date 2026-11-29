"""Teacher-forced token log-probs on Modal: one container per model, one vLLM pass per document.

Imports only the standard library and modal at top level, since the Modal image runs this module.
"""

import os
import time
import uuid
from typing import TypedDict

import modal

VLLM_VERSION = "0.34.0"
TRANSFORMERS_VERSION = "5.22.2"
TENACITY_VERSION = "9.2.1"
SCORER_VERSION = 5  # bump when a change here alters scores, so every cached score is redone
SCORING = f"vllm {VLLM_VERSION}, transformers {TRANSFORMERS_VERSION}, scorer {SCORER_VERSION}"
GPU_USD_PER_HOUR = {"H100": 3.95, "H200": 4.54, "B200": 6.25}  # Modal list prices, checked 2026-09-25
MAX_MODEL_LEN = 4096  # fixed for every model and document; every model here supports at least this

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(
        f"vllm=={VLLM_VERSION}", f"transformers=={TRANSFORMERS_VERSION}", f"tenacity=={TENACITY_VERSION}"
    )
    .add_local_python_source("blackbox_bpb")
)
hf_cache = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("blackbox-bpb", image=image)

with image.imports():
    from huggingface_hub import snapshot_download
    from huggingface_hub.errors import LocalEntryNotFoundError
    from tenacity import retry, stop_after_attempt, wait_exponential
    from transformers import AutoConfig, AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.inputs import TokensPrompt


class ModelSpec(TypedDict):
    hf: str
    revision: str
    gpu: str  # a Modal GPU string, such as "H100!" or "H200:2"; more than one GPU splits the model
    start_token: str | None  # None only when calibrating, which tries the candidates
    trust_remote_code: bool


class TokenScores(TypedDict):
    """One row per token of the text, in order. Offsets are characters into the text."""

    char_start: list[int]
    char_end: list[int]
    logprob: list[float]  # natural log of p(actual token | real text before it)
    rank: list[int]  # 1 = the model's top guess was the actual token
    top_token: list[str]  # the model's top guess


class JobResult(TypedDict):
    call_id: str
    download_seconds: float  # zero once the weights are in the volume
    load_seconds: float  # tokenizer, model startup and one warm-up pass
    text_seconds: list[float]  # scoring time per text
    texts: list[TokenScores]


class Candidate(TypedDict):
    token: str
    nats: float  # the calibration text's total log loss, starting from this token


def gpu_count(gpu: str) -> int:
    return int(gpu.split(":")[1]) if ":" in gpu else 1


def gpu_usd_per_hour(gpu: str) -> float:
    return GPU_USD_PER_HOUR[gpu.split(":", maxsplit=1)[0].rstrip("!")] * gpu_count(gpu)


@app.function(timeout=3600, volumes={"/root/.cache/huggingface": hf_cache})
def score(spec: ModelSpec, texts: list[str]) -> JobResult:
    started = time.monotonic()
    download(spec)
    download_seconds = time.monotonic() - started

    started = time.monotonic()
    tokenizer, llm = load(spec)
    if spec["start_token"] is None:
        msg = f"{spec['hf']} has no start_token; run bpb calibrate"
        raise ValueError(msg)
    start = token_id(tokenizer, spec["start_token"])
    encoded = [encode(tokenizer, start, text) for text in texts]
    params = SamplingParams(max_tokens=1, prompt_logprobs=1)
    llm.generate([TokensPrompt(prompt_token_ids=[start, start])], params)  # warm up kernels
    load_seconds = time.monotonic() - started

    scores, text_seconds = [], []
    for ids, offsets in encoded:  # one document per pass, so a score doesn't depend on its batch
        text_started = time.monotonic()
        [output] = llm.generate([TokensPrompt(prompt_token_ids=ids)], params)
        scores.append(token_scores(ids, offsets, output.prompt_logprobs))
        text_seconds.append(time.monotonic() - text_started)
    return JobResult(
        call_id=uuid.uuid4().hex,
        download_seconds=download_seconds,
        load_seconds=load_seconds,
        text_seconds=text_seconds,
        texts=scores,
    )


@app.function(timeout=3600, volumes={"/root/.cache/huggingface": hf_cache})
def calibrate(spec: ModelSpec, text: str) -> list[Candidate]:
    """The calibration text's log loss from each plausible start token, best first."""
    download(spec)
    tokenizer, llm = load(spec)
    params = SamplingParams(max_tokens=1, prompt_logprobs=1)
    candidates = []
    for start in start_candidates(tokenizer, spec):
        ids, offsets = encode(tokenizer, start, text)
        [output] = llm.generate([TokensPrompt(prompt_token_ids=ids)], params)
        nats = -sum(token_scores(ids, offsets, output.prompt_logprobs)["logprob"])
        candidates.append(Candidate(token=tokenizer.convert_ids_to_tokens(start), nats=nats))
    return sorted(candidates, key=lambda candidate: candidate["nats"])


def download(spec: ModelSpec) -> None:
    """Make sure the pinned weights are in the volume, which keeps them between runs. Only a model's
    first run downloads, retrying Hugging Face's transient failures. After this nothing touches the
    network."""
    if not is_cached(spec):
        retry(stop=stop_after_attempt(5), wait=wait_exponential(min=2, max=60), reraise=True)(
            snapshot_download
        )(spec["hf"], revision=spec["revision"])
        hf_cache.commit()
    os.environ["HF_HUB_OFFLINE"] = "1"


def is_cached(spec: ModelSpec) -> bool:
    try:
        snapshot_download(spec["hf"], revision=spec["revision"], local_files_only=True)
    except LocalEntryNotFoundError:
        return False
    return True


def load(spec: ModelSpec) -> tuple["AutoTokenizer", "LLM"]:
    tokenizer = AutoTokenizer.from_pretrained(
        spec["hf"], revision=spec["revision"], trust_remote_code=spec["trust_remote_code"]
    )
    llm = LLM(
        model=spec["hf"],
        revision=spec["revision"],
        trust_remote_code=spec["trust_remote_code"],
        tensor_parallel_size=gpu_count(spec["gpu"]),
        dtype="bfloat16",
        max_model_len=MAX_MODEL_LEN,
        enable_prefix_caching=False,  # no document's score may reuse another's computation
        enforce_eager=True,
    )
    return tokenizer, llm


def token_id(tokenizer: "AutoTokenizer", token: str) -> int:
    ids = tokenizer.convert_tokens_to_ids([token])
    # Round-trip rather than compare with the unknown token: GPT-style tokenizers make <|endoftext|>
    # their unknown token too.
    if ids[0] is None or tokenizer.convert_ids_to_tokens(ids[0]) != token:
        msg = f"{token!r} isn't a token of {tokenizer.name_or_path}"
        raise ValueError(msg)
    return ids[0]


def start_candidates(tokenizer: "AutoTokenizer", spec: ModelSpec) -> list[int]:
    """Every token the tokenizer or the model config names as a start or end of text."""
    config = AutoConfig.from_pretrained(
        spec["hf"], revision=spec["revision"], trust_remote_code=spec["trust_remote_code"]
    ).get_text_config()
    added = tokenizer("a", add_special_tokens=True)["input_ids"]
    named = [
        added[0] if added != tokenizer("a", add_special_tokens=False)["input_ids"] else None,
        tokenizer.bos_token_id,
        tokenizer.eos_token_id,
        config.bos_token_id,
        *(config.eos_token_id if isinstance(config.eos_token_id, list) else [config.eos_token_id]),
    ]
    return list(dict.fromkeys(token for token in named if token is not None))


def encode(tokenizer: "AutoTokenizer", start: int, text: str) -> tuple[list[int], list[tuple[int, int]]]:
    """The start token, then the text's tokens and their character offsets. Literal special-token
    strings in the text are plain text. The tokens must decode back to the exact text: otherwise the
    model would be scored on a normalized text but credited for every original byte."""
    encoded = tokenizer(
        text, add_special_tokens=False, split_special_tokens=True, return_offsets_mapping=True
    )
    ids = list(encoded["input_ids"])
    if tokenizer.decode(ids, clean_up_tokenization_spaces=False) != text:
        msg = f"{tokenizer.name_or_path} can't reproduce the text from its tokens: {text[:60]!r}"
        raise ValueError(msg)
    offsets = [(start_char, end_char) for start_char, end_char in encoded["offset_mapping"]]
    return [start, *ids], offsets


def token_scores(ids: list[int], offsets: list[tuple[int, int]], prompt_logprobs: list) -> TokenScores:
    """Every text token; position 0 is the start token, which has nothing to condition on."""
    scores = TokenScores(char_start=[], char_end=[], logprob=[], rank=[], top_token=[])
    for token, (start, end), candidates in zip(ids[1:], offsets, prompt_logprobs[1:], strict=True):
        top = min(candidates.values(), key=lambda candidate: candidate.rank)
        scores["char_start"].append(start)
        scores["char_end"].append(end)
        scores["logprob"].append(candidates[token].logprob)
        scores["rank"].append(candidates[token].rank)
        scores["top_token"].append(top.decoded_token)
    return scores
