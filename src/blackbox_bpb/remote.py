"""Teacher-forced token log-probs on Modal: one container per model, one vLLM pass per document.

Imports only the standard library and modal at top level, since the Modal image runs this module.
"""

import time
from typing import TypedDict

import modal

VLLM_VERSION = "0.34.0"
GPU = "H100!"  # the ! stops Modal from swapping in an H200, so hardware stays fixed
GPU_USD_PER_HOUR = 3.95  # Modal's H100 list price, checked 2026-09-25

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
    """One row per token of the text, in order. Offsets are characters into the text."""

    char_start: list[int]
    char_end: list[int]
    logprob: list[float]  # natural log of p(actual token | real text before it)
    rank: list[int]  # 1 = the model's top guess was the actual token
    top_token: list[str]  # the model's top guess


class JobResult(TypedDict):
    model_revision: str
    boundary_token: int  # what each text is conditioned on before its first token
    vllm_version: str
    gpu: str
    load_seconds: float  # model download and startup, once per call
    text_seconds: list[float]  # scoring time per text
    texts: list[TokenScores]


@app.function(gpu=GPU, timeout=3600, retries=2, volumes={"/root/.cache/huggingface": hf_cache})
def score(job: Job) -> JobResult:
    started = time.monotonic()
    name, trust = job["model_name"], job["trust_remote_code"]
    revision = model_info(name).sha
    tokenizer = AutoTokenizer.from_pretrained(name, revision=revision, trust_remote_code=trust)
    boundary = boundary_token(tokenizer)
    encoded = [encode(tokenizer, boundary, text) for text in job["texts"]]
    llm = LLM(
        model=name,
        revision=revision,
        trust_remote_code=trust,
        max_model_len=max(len(ids) for ids, _ in encoded) + 1,
        enforce_eager=True,
    )
    hf_cache.commit()  # keep the downloaded weights even if scoring fails
    load_seconds = time.monotonic() - started

    params = SamplingParams(max_tokens=1, prompt_logprobs=1)
    texts, text_seconds = [], []
    for ids, offsets in encoded:  # one document per pass, so a score doesn't depend on its batch
        text_started = time.monotonic()
        [output] = llm.generate([TokensPrompt(prompt_token_ids=ids)], params)
        texts.append(token_scores(ids, offsets, output.prompt_logprobs))
        text_seconds.append(time.monotonic() - text_started)
    return JobResult(
        model_revision=revision,
        boundary_token=boundary,
        vllm_version=VLLM_VERSION,
        gpu=GPU,
        load_seconds=load_seconds,
        text_seconds=text_seconds,
        texts=texts,
    )


def boundary_token(tokenizer: "AutoTokenizer") -> int:
    """The model's beginning-of-text token; else its end-of-text token, as between documents."""
    boundary = tokenizer.bos_token_id if tokenizer.bos_token_id is not None else tokenizer.eos_token_id
    if boundary is None:
        msg = f"{tokenizer.name_or_path} has no start or end-of-text token to begin a document with"
        raise ValueError(msg)
    return boundary


def encode(tokenizer: "AutoTokenizer", boundary: int, text: str) -> tuple[list[int], list[tuple[int, int]]]:
    """The boundary token, then the text's tokens and their character offsets. Literal special-token
    strings in the text are tokenized as plain text."""
    encoded = tokenizer(
        text, add_special_tokens=False, split_special_tokens=True, return_offsets_mapping=True
    )
    offsets = [(start, end) for start, end in encoded["offset_mapping"]]
    return [boundary, *encoded["input_ids"]], offsets


def token_scores(ids: list[int], offsets: list[tuple[int, int]], prompt_logprobs: list) -> TokenScores:
    """Every text token; position 0 is the boundary, which has nothing to condition on."""
    scores = TokenScores(char_start=[], char_end=[], logprob=[], rank=[], top_token=[])
    for token_id, (start, end), candidates in zip(ids[1:], offsets, prompt_logprobs[1:], strict=True):
        top = min(candidates.values(), key=lambda candidate: candidate.rank)
        scores["char_start"].append(start)
        scores["char_end"].append(end)
        scores["logprob"].append(candidates[token_id].logprob)
        scores["rank"].append(candidates[token_id].rank)
        scores["top_token"].append(top.decoded_token)
    return scores
