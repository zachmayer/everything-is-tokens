"""Teacher-forced log-probs for one document under several open models (vLLM on Modal).

One forward pass per model gives log p(actual token | real text before it) at every position.
Tokens are mapped to whitespace-delimited words, so words are comparable across tokenizers.

Usage: modal run pilot/score_doc.py --doc-id papers_arxiv_ab7a186f705f
Writes pilot/results/<doc_id>/: tokens.csv, words.csv (one row per model x word),
models.csv (per-model totals), and failures.csv if a model fails.
"""

import bisect
import csv
import json
import math
import re
import statistics
from pathlib import Path

import modal

VLLM_VERSION = "0.34.0"

# Open models that fit one H100 in bf16, one per lab. Extra kwargs go to vllm.LLM.
MODELS: dict[str, dict] = {
    "allenai/Olmo-3-1125-32B": {},
    "marin-community/marin-32b-base": {},
    "nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16": {"trust_remote_code": True},
    "google/gemma-4-31B": {},
    "Qwen/Qwen3.8-27B": {},
}

REPO = Path(__file__).resolve().parents[1]
CORPUS = REPO / "data" / "pretraining-index" / "data" / "anpaure_v1_corpus_1000.jsonl"
RESULTS = REPO / "pilot" / "results"

image = modal.Image.debian_slim(python_version="3.12").uv_pip_install(f"vllm=={VLLM_VERSION}")
hf_cache = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("blackbox-bpb-pilot", image=image)

with image.imports():
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.inputs import TokensPrompt


@app.function(gpu="H100", timeout=3600, volumes={"/root/.cache/huggingface": hf_cache})
def score(model_id: str, text: str, llm_kwargs: dict) -> list[dict]:
    """Per text token: its log-prob (nats), its rank, and the model's top-1 prediction there."""
    trust = bool(llm_kwargs.get("trust_remote_code", False))
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=trust)
    encoded = tokenizer(text, add_special_tokens=True, return_offsets_mapping=True)
    ids = list(encoded["input_ids"])
    offsets = [tuple(span) for span in encoded["offset_mapping"]]
    # Score the first word too: start from a document boundary when the tokenizer adds none.
    if ids[0] not in tokenizer.all_special_ids:
        start = tokenizer.bos_token_id if tokenizer.bos_token_id is not None else tokenizer.eos_token_id
        ids, offsets = [start, *ids], [(0, 0), *offsets]

    llm = LLM(model=model_id, max_model_len=len(ids) + 16, enforce_eager=True, **llm_kwargs)
    output = llm.generate(TokensPrompt(prompt_token_ids=ids), SamplingParams(max_tokens=1, prompt_logprobs=1))
    hf_cache.commit()

    rows = []
    for position, (token_id, (start_char, end_char)) in enumerate(zip(ids, offsets, strict=True)):
        candidates = output[0].prompt_logprobs[position]
        if candidates is None or start_char == end_char:  # first position, or a special token
            continue
        top_id, top = min(candidates.items(), key=lambda item: item[1].rank)
        rows.append(
            {
                "model": model_id,
                "position": position,
                "token_id": token_id,
                "char_start": start_char,
                "char_end": end_char,
                "logprob": candidates[token_id].logprob,
                "rank": candidates[token_id].rank,
                "top_token_id": top_id,
                "top_token": top.decoded_token,
                "top_logprob": top.logprob,
            }
        )
    return rows


def word_spans(text: str) -> list[tuple[int, int]]:
    return [match.span() for match in re.finditer(r"\S+", text)]


def word_of_token(text: str, spans: list[tuple[int, int]], start_char: int, end_char: int) -> int:
    """The word holding the token's first non-space character; whitespace-only goes to the next word."""
    piece = text[start_char:end_char]
    stripped = len(piece) - len(piece.lstrip())
    anchor = start_char + stripped if stripped < len(piece) else end_char
    index = bisect.bisect_right([span[0] for span in spans], anchor) - 1
    if index < 0 or anchor >= spans[index][1]:
        index += 1
    return min(index, len(spans) - 1)


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


@app.local_entrypoint()
def main(doc_id: str) -> None:
    doc = next(row for line in CORPUS.open() if (row := json.loads(line))["doc_id"] == doc_id)
    text = doc["text"]
    out_dir = RESULTS / doc_id
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "document.json").write_text(json.dumps(doc, indent=2) + "\n")

    calls = [(model_id, text, kwargs) for model_id, kwargs in MODELS.items()]
    results = score.starmap(calls, return_exceptions=True, wrap_returned_exceptions=False)
    tokens, failures = [], []
    for (model_id, _, _), result in zip(calls, results, strict=True):
        if isinstance(result, BaseException):
            failures.append({"model": model_id, "error": repr(result)[:500]})
        else:
            tokens.extend(result)
    if failures:
        write_csv(out_dir / "failures.csv", failures)

    spans = word_spans(text)
    for row in tokens:
        row["token_text"] = text[row["char_start"] : row["char_end"]]
        row["word_index"] = word_of_token(text, spans, row["char_start"], row["char_end"])
    write_csv(out_dir / "tokens.csv", tokens)

    word_bits: dict[tuple[str, int], float] = {}
    word_tokens: dict[tuple[str, int], int] = {}
    for row in tokens:
        key = (row["model"], row["word_index"])
        word_bits[key] = word_bits.get(key, 0.0) - row["logprob"] / math.log(2)
        word_tokens[key] = word_tokens.get(key, 0) + 1
    words = [
        {
            "model": model_id,
            "word_index": index,
            "word": text[spans[index][0] : spans[index][1]],
            "char_start": spans[index][0],
            "bits": bits,
            "n_tokens": word_tokens[(model_id, index)],
        }
        for (model_id, index), bits in sorted(word_bits.items())
    ]
    write_csv(out_dir / "words.csv", words)

    n_bytes = len(text.encode("utf-8"))
    models = []
    for model_id in sorted({row["model"] for row in tokens}):
        model_tokens = [row for row in tokens if row["model"] == model_id]
        model_words = [bits for (model, _), bits in word_bits.items() if model == model_id]
        total_bits = -sum(row["logprob"] for row in model_tokens) / math.log(2)
        models.append(
            {
                "model": model_id,
                "n_tokens": len(model_tokens),
                "n_words": len(model_words),
                "total_bits": total_bits,
                "bits_per_byte": total_bits / n_bytes,
                "mean_word_bits": statistics.fmean(model_words),
                "median_word_bits": statistics.median(model_words),
            }
        )
    write_csv(out_dir / "models.csv", sorted(models, key=lambda row: row["bits_per_byte"]))
    print(f"Wrote {out_dir}: {len(models)} models scored, {len(failures)} failed.")
