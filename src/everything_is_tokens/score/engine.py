"""Teacher-forced token log-probs with vLLM on one GPU: each model loaded once, each document's scores
returned as it finishes, a document longer than one window scored in overlapping windows. The same code
runs on Modal (modal/app.py) and on your machine (et score), with the packages uv.lock pins for the gpu
extra; on a Mac, that extra installs vLLM's Metal build, for et reproduce only."""

import gc
import re
import time
import uuid
from collections.abc import Iterator

from huggingface_hub import snapshot_download
from tenacity import retry, stop_after_attempt, wait_exponential
from transformers import AutoConfig, AutoTokenizer, PreTrainedTokenizerBase
from vllm import LLM, SamplingParams
from vllm.inputs import TokensPrompt

from everything_is_tokens.score import (
    BATCHED_TOKENS,
    MAX_MODEL_LEN,
    MISTRAL_FORMAT,
    WINDOW,
    Candidate,
    ModelSpec,
    TextResult,
    places,
    skipped_files,
    windows,
)

# A special token named as the beginning of a text, which calibration tries as a start token.
BEGINS = re.compile(r"begin.?of.?text|start.?of.?text", re.IGNORECASE)


def download(spec: ModelSpec) -> None:
    """Put a model's weights in the Hugging Face cache. Every file is checked against the pinned revision,
    so an interrupted download is finished rather than mistaken for a complete one."""
    retry(stop=stop_after_attempt(5), wait=wait_exponential(min=2, max=60), reraise=True)(snapshot_download)(
        spec["hf"], revision=spec["revision"], ignore_patterns=skipped_files(spec["hf"])
    )


def score(spec: ModelSpec, texts: list[str]) -> Iterator[TextResult]:
    """Each text's scores, in the texts' order. The weights must already be downloaded."""
    if spec["start_token"] is None:
        msg = f"{spec['hf']} has no start_token; calibrate it first"
        raise ValueError(msg)
    started = time.monotonic()
    tokenizer, llm = load(spec)
    start = token_id(tokenizer, spec["start_token"])
    document_scores(llm, start, [start] * WINDOW)  # compile kernels for full windows
    load_seconds = time.monotonic() - started

    call_id = uuid.uuid4().hex
    try:
        # one document per generate call: its score can't depend on others
        for text in texts:
            text_started = time.monotonic()
            logprobs = document_scores(llm, start, encode(tokenizer, text))
            yield TextResult(
                call_id=call_id,
                load_seconds=load_seconds,
                seconds=time.monotonic() - text_started,
                logprobs=logprobs,
            )
    finally:  # let the next model on this GPU have its memory
        del llm
        gc.collect()


def calibrate(spec: ModelSpec, text: str) -> list[Candidate]:
    """The calibration text's cross-entropy from each plausible start token, best first: a whole post, scored
    as the documents are, since a token that suits the start of a text can wreck a later window, or the end
    of the first one. The weights must already be downloaded."""
    tokenizer, llm = load(spec)
    ids = encode(tokenizer, text)
    candidates = []
    for start in start_candidates(tokenizer, spec):
        nats = -sum(document_scores(llm, start, ids))
        candidates.append(Candidate(token=tokenizer.convert_ids_to_tokens(start), nats=nats))
    return sorted(candidates, key=lambda candidate: candidate["nats"])


def load(spec: ModelSpec, *, prefix_caching: bool = False) -> tuple[PreTrainedTokenizerBase, LLM]:
    """The model's tokenizer and the model on this GPU. Scoring leaves prefix_caching off: no document's
    score may reuse another's computation. A caller that continues one prompt several times turns it on,
    so the prompt is read once."""
    tokenizer = AutoTokenizer.from_pretrained(
        spec["hf"],
        revision=spec["revision"],
        trust_remote_code=spec["trust_remote_code"],
        # Mistral repos default to mistral-common's tokenizer, which can't read special-token strings as
        # plain text; their tokenizer.json has the same vocabulary. A no-op for every other repo.
        mistral_format=False,
    )
    mistral = spec["hf"] in MISTRAL_FORMAT
    llm = LLM(
        model=spec["hf"],
        revision=spec["revision"],
        trust_remote_code=spec["trust_remote_code"],
        # "hf", not "auto": online, vLLM would load a Mistral repo in Mistral's format whenever the Hub lists
        # its consolidated files, while Modal's GPUs, offline with only the Hugging Face files, never do.
        config_format="mistral" if mistral else "hf",
        load_format="mistral" if mistral else "auto",
        tokenizer_mode="mistral" if mistral else "auto",
        dtype="bfloat16",
        max_model_len=MAX_MODEL_LEN,
        max_num_batched_tokens=BATCHED_TOKENS,
        language_model_only=True,  # text only: no vision or audio encoder, which would need bigger batches
        enable_prefix_caching=prefix_caching,
        enforce_eager=True,
    )
    return tokenizer, llm


def token_id(tokenizer: PreTrainedTokenizerBase, token: str) -> int:
    ids = tokenizer.convert_tokens_to_ids([token])
    # Round-trip rather than compare with the unknown token: GPT-style tokenizers make <|endoftext|>
    # their unknown token too.
    if ids[0] is None or tokenizer.convert_ids_to_tokens(ids[0]) != token:
        msg = f"{token!r} isn't a token of {tokenizer.name_or_path}"
        raise ValueError(msg)
    return ids[0]


def start_candidates(tokenizer: PreTrainedTokenizerBase, spec: ModelSpec) -> list[int]:
    """Every token the tokenizer or the model config names as a start or end of text, any special token whose
    own name says it begins a text (SmolLM3's and Falcon-H1's <|begin_of_text|> is named by neither), and a
    newline, the best of them for about half the models."""
    config = AutoConfig.from_pretrained(
        spec["hf"], revision=spec["revision"], trust_remote_code=spec["trust_remote_code"]
    ).get_text_config()
    plain = tokenizer("a", add_special_tokens=False)["input_ids"]
    added = tokenizer("a", add_special_tokens=True)["input_ids"]
    prepended = added[: len(added) - len(plain)] if added[len(added) - len(plain) :] == plain else []
    named = [
        *prepended,  # whatever the tokenizer puts before text, one token or more
        tokenizer.bos_token_id,
        tokenizer.eos_token_id,
        getattr(config, "bos_token_id", None),  # some configs (BailingMoeV3) don't define one
        *(eos if isinstance(eos := getattr(config, "eos_token_id", None), list) else [eos]),
        *tokenizer.convert_tokens_to_ids(
            [
                t.content
                for t in tokenizer.added_tokens_decoder.values()
                if t.special and BEGINS.search(t.content)
            ]
        ),
        tokenizer.encode("\n", add_special_tokens=False)[-1],  # some tokenizers put a space token first
    ]
    return list(dict.fromkeys(token for token in named if token is not None))


def encode(tokenizer: PreTrainedTokenizerBase, text: str) -> list[int]:
    """The text's tokens. Literal special-token strings in the text are plain text. The tokens must
    decode back to the exact text: otherwise the model would be scored on a normalized text but
    credited for every original byte."""
    ids = list(tokenizer(text, add_special_tokens=False, split_special_tokens=True)["input_ids"])
    if special := set(ids) & set(tokenizer.all_special_ids):
        msg = f"{tokenizer.name_or_path} encoded text as control tokens {sorted(special)}: {text[:60]!r}"
        raise ValueError(msg)
    if tokenizer.decode(ids, clean_up_tokenization_spaces=False) != text:
        msg = f"{tokenizer.name_or_path} can't reproduce the text from its tokens: {text[:60]!r}"
        raise ValueError(msg)
    return ids


def document_scores(llm: LLM, start: int, ids: list[int]) -> list[float]:
    """Each token's log-probability, each window's prompt being the start token and then the window's
    tokens."""
    prompts = [TokensPrompt(prompt_token_ids=[start, *ids[a:b]]) for a, b, _ in windows(len(ids))]
    outputs = llm.generate(prompts, SamplingParams(max_tokens=1, prompt_logprobs=1), use_tqdm=False)
    return [
        outputs[window].prompt_logprobs[place][token].logprob
        for token, (window, place) in zip(ids, places(len(ids)), strict=True)
    ]
