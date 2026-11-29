"""Teacher-forced token log-probs on Modal: one container per model, one vLLM pass per document.

Imports only the standard library and modal at top level, since the Modal image runs this module.
"""

import time
from typing import TypedDict

import modal

VLLM_VERSION = "0.34.0"
GPU = "H100"
GPU_USD_PER_HOUR = 3.95  # Modal's list price, checked 2026-09-25

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(f"vllm=={VLLM_VERSION}")
    .add_local_python_source("blackbox_bpb")
)
hf_cache = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("blackbox-bpb", image=image)

with image.imports():
    from huggingface_hub import model_info
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.inputs import TokensPrompt


class Job(TypedDict):
    model_name: str
    trust_remote_code: bool
    texts: list[str]


class TokenScores(TypedDict):
    """One row per text token, in order. Offsets are characters into the text."""

    char_start: list[int]
    char_end: list[int]
    logprob: list[float]  # natural log of p(actual token | real text before it)
    rank: list[int]  # 1 = the model's top guess was the actual token
    top_token: list[str]  # the model's top guess


class JobResult(TypedDict):
    model_revision: str
    vllm_version: str
    gpu: str
    seconds: float
    usd: float
    texts: list[TokenScores]


@app.function(gpu=GPU, timeout=3600, retries=2, volumes={"/root/.cache/huggingface": hf_cache})
def score(job: Job) -> JobResult:
    started = time.monotonic()
    name, trust = job["model_name"], job["trust_remote_code"]
    revision = model_info(name).sha
    tokenizer = AutoTokenizer.from_pretrained(name, revision=revision, trust_remote_code=trust)
    encoded = [encode(tokenizer, text) for text in job["texts"]]

    llm = LLM(
        model=name,
        revision=revision,
        trust_remote_code=trust,
        max_model_len=max(len(ids) for ids, _ in encoded) + 1,
        enforce_eager=True,
    )
    outputs = llm.generate(
        [TokensPrompt(prompt_token_ids=ids) for ids, _ in encoded],
        SamplingParams(max_tokens=1, prompt_logprobs=1),
    )
    hf_cache.commit()

    texts = [
        token_scores(ids, offsets, output.prompt_logprobs)
        for (ids, offsets), output in zip(encoded, outputs, strict=True)
    ]
    seconds = time.monotonic() - started
    return JobResult(
        model_revision=revision,
        vllm_version=VLLM_VERSION,
        gpu=GPU,
        seconds=seconds,
        usd=seconds * GPU_USD_PER_HOUR / 3600,
        texts=texts,
    )


def encode(tokenizer: "AutoTokenizer", text: str) -> tuple[list[int], list[tuple[int, int]]]:
    """Token ids and character offsets, starting from a document boundary so the first word is scored."""
    encoded = tokenizer(text, add_special_tokens=True, return_offsets_mapping=True)
    ids = list(encoded["input_ids"])
    offsets = [(start, end) for start, end in encoded["offset_mapping"]]
    if ids[0] not in tokenizer.all_special_ids:
        boundary = tokenizer.bos_token_id if tokenizer.bos_token_id is not None else tokenizer.eos_token_id
        ids, offsets = [boundary, *ids], [(0, 0), *offsets]
    return ids, offsets


def token_scores(ids: list[int], offsets: list[tuple[int, int]], prompt_logprobs: list) -> TokenScores:
    """Keep text tokens: skip the first position (nothing to condition on) and zero-width special tokens."""
    scores = TokenScores(char_start=[], char_end=[], logprob=[], rank=[], top_token=[])
    for token_id, (start, end), candidates in zip(ids, offsets, prompt_logprobs, strict=True):
        if candidates is None or start == end:
            continue
        top = min(candidates.values(), key=lambda candidate: candidate.rank)
        scores["char_start"].append(start)
        scores["char_end"].append(end)
        scores["logprob"].append(candidates[token_id].logprob)
        scores["rank"].append(candidates[token_id].rank)
        scores["top_token"].append(top.decoded_token)
    return scores
