"""A document's cross-entropy per byte, for a model (from its token log-probs) and for a naive baseline."""

import json
import math
from functools import cache
from pathlib import Path

import tiktoken

BASELINE_COUNTS = Path("inputs/baseline/cl100k_wikitext103.json")  # cl100k_base tokens in WikiText-103


def per_byte(text: str, logprobs: list[float]) -> float:
    """The document's average cross-entropy per UTF-8 byte (natural log): surprisal summed over the
    model's tokens, which is -ln p(document) as the model's own tokenizer splits it, divided by the
    document's bytes, which every model shares."""
    return -sum(logprobs) / len(text.encode("utf-8"))


@cache
def english_unigram() -> tuple[tiktoken.Encoding, dict[int, float]]:
    """cl100k_base, and each token's surprisal under English unigram frequencies with add-one
    smoothing: a token WikiText-103 never uses costs a little more than its rarest one."""
    table = json.loads(BASELINE_COUNTS.read_text())
    encoding = tiktoken.get_encoding("cl100k_base")
    total = table["tokens"] + encoding.n_vocab
    counts = {int(token): count for token, count in table["counts"].items()}
    return encoding, {
        token: math.log(total / (counts.get(token, 0) + 1)) for token in range(encoding.n_vocab)
    }


def baseline_per_byte(text: str) -> float:
    """The document's cross-entropy per byte for the naive model that picks every token by its English
    frequency, ignoring context: an old-school Markov chain of order zero."""
    encoding, surprisal = english_unigram()
    return sum(surprisal[token] for token in encoding.encode_ordinary(text)) / len(text.encode("utf-8"))
