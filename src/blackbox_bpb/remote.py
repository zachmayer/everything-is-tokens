"""Teacher-forced token log-probs on Modal: one container per model, one vLLM pass per document.

Imports only the standard library and modal at top level, since the Modal image runs this module.
"""

import time
import uuid
from typing import TypedDict

import modal

VLLM_VERSION = "0.34.0"
SCORER_VERSION = 4  # bump when a change here alters scores, so every cached score is redone
SCORING = f"vllm {VLLM_VERSION}, scorer {SCORER_VERSION}"
GPU = "H100!"  # the ! stops Modal from swapping in an H200, so hardware stays fixed
GPU_USD_PER_HOUR = 3.95  # Modal's H100 list price, checked 2026-09-25
MAX_MODEL_LEN = 4096  # fixed for every model and document; every model here supports at least this

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(f"vllm=={VLLM_VERSION}")
    .add_local_python_source("blackbox_bpb")
)
hf_cache = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("blackbox-bpb", image=image)

with image.imports():
    import transformers
    from huggingface_hub import model_info, snapshot_download
    from transformers import AutoConfig, AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.inputs import TokensPrompt


class Job(TypedDict):
    model_name: str
    revision: str | None  # None: the model's latest revision on Hugging Face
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
    call_id: str
    model_revision: str
    boundary_token: int  # what each text is conditioned on before its first token
    transformers_version: str
    download_seconds: float  # zero once the weights are in the volume
    load_seconds: float  # tokenizer, model startup and one warm-up pass
    text_seconds: list[float]  # scoring time per text
    texts: list[TokenScores]


@app.function(gpu=GPU, timeout=3600, retries=2, volumes={"/root/.cache/huggingface": hf_cache})
def score(job: Job) -> JobResult:
    name, trust = job["model_name"], job["trust_remote_code"]
    started = time.monotonic()
    revision = job["revision"] or model_info(name).sha
    snapshot_download(name, revision=revision)
    hf_cache.commit()
    download_seconds = time.monotonic() - started

    started = time.monotonic()
    tokenizer = AutoTokenizer.from_pretrained(name, revision=revision, trust_remote_code=trust)
    config = AutoConfig.from_pretrained(name, revision=revision, trust_remote_code=trust)
    boundary = boundary_token(tokenizer, config)
    encoded = [encode(tokenizer, boundary, text) for text in job["texts"]]
    llm = LLM(
        model=name,
        revision=revision,
        trust_remote_code=trust,
        max_model_len=MAX_MODEL_LEN,
        enable_prefix_caching=False,  # no document's score may reuse another's computation
        enforce_eager=True,
    )
    params = SamplingParams(max_tokens=1, prompt_logprobs=1)
    llm.generate([TokensPrompt(prompt_token_ids=[boundary, boundary])], params)  # warm up kernels
    load_seconds = time.monotonic() - started

    texts, text_seconds = [], []
    for ids, offsets in encoded:  # one document per pass, so a score doesn't depend on its batch
        text_started = time.monotonic()
        [output] = llm.generate([TokensPrompt(prompt_token_ids=ids)], params)
        texts.append(token_scores(ids, offsets, output.prompt_logprobs))
        text_seconds.append(time.monotonic() - text_started)
    return JobResult(
        call_id=uuid.uuid4().hex,
        model_revision=revision,
        boundary_token=boundary,
        transformers_version=transformers.__version__,
        download_seconds=download_seconds,
        load_seconds=load_seconds,
        text_seconds=text_seconds,
        texts=texts,
    )


def boundary_token(tokenizer: "AutoTokenizer", config: "AutoConfig") -> int:
    """The token the tokenizer starts a text with, if it adds one; else the end-of-text token from the
    model's own config, which separates documents in pretraining. (A chat tokenizer's EOS can be an
    end-of-turn token the base model never saw between documents.)"""
    with_specials = tokenizer("a", add_special_tokens=True)["input_ids"]
    without = tokenizer("a", add_special_tokens=False)["input_ids"]
    if len(with_specials) > len(without) and with_specials[0] != without[0]:
        return with_specials[0]
    eos = config.get_text_config().eos_token_id
    eos = eos[0] if isinstance(eos, list) else eos
    if eos is None:
        msg = f"{config.name_or_path} adds no start token and its config names no end-of-text token"
        raise ValueError(msg)
    return eos


def encode(tokenizer: "AutoTokenizer", boundary: int, text: str) -> tuple[list[int], list[tuple[int, int]]]:
    """The boundary token, then the text's tokens and their character offsets. Literal special-token
    strings in the text are plain text. The tokens must decode back to the exact text: otherwise the
    model would be scored on a normalized text but credited for every original byte."""
    encoded = tokenizer(
        text, add_special_tokens=False, split_special_tokens=True, return_offsets_mapping=True
    )
    ids = list(encoded["input_ids"])
    if tokenizer.decode(ids, clean_up_tokenization_spaces=False) != text:
        msg = f"{tokenizer.name_or_path} can't reproduce the text from its tokens: {text[:60]!r}"
        raise ValueError(msg)
    offsets = [(start, end) for start, end in encoded["offset_mapping"]]
    return [boundary, *ids], offsets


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
