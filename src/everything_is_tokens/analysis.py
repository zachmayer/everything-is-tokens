"""From token log-probs to a document's cross-entropy, and to a 0-1 score against a naive baseline."""

import json
import math
import statistics
from collections.abc import Iterable
from functools import cache
from pathlib import Path

import tiktoken

ENGLISH = Path("inputs/baseline/cl100k_wikitext103.json")  # cl100k_base token counts over WikiText-103


def cross_entropy(text: str, logprobs: list[float]) -> float:
    """The document's average cross-entropy per UTF-8 byte (natural log): surprisal summed over the
    model's tokens, which is -ln p(document) as the model's own tokenizer splits it, divided by the
    document's bytes, which every model shares."""
    return -sum(logprobs) / len(text.encode("utf-8"))


@cache
def english_unigram() -> tuple[tiktoken.Encoding, dict[int, float]]:
    """cl100k_base, and each token's surprisal under English unigram frequencies with add-one
    smoothing: a token WikiText-103 never uses costs a little more than its rarest one."""
    table = json.loads(ENGLISH.read_text())
    encoding = tiktoken.get_encoding("cl100k_base")
    total = table["tokens"] + encoding.n_vocab
    counts = {int(token): count for token, count in table["counts"].items()}
    return encoding, {
        token: math.log(total / (counts.get(token, 0) + 1)) for token in range(encoding.n_vocab)
    }


def baseline_cross_entropy(text: str) -> float:
    """The document's cross-entropy per byte for the naive model that picks every token by its English
    frequency, ignoring context: an old-school Markov chain of order zero."""
    encoding, surprisal = english_unigram()
    return sum(surprisal[token] for token in encoding.encode_ordinary(text)) / len(text.encode("utf-8"))


def score(model_cross_entropy: float, baseline: float) -> float:
    """1 - model / baseline: 0 is no better than English token frequencies, 1 is perfect prediction.
    Negative if the model does worse than the baseline."""
    return 1 - model_cross_entropy / baseline


def pooled_score(model_cross_entropies: Iterable[float], baselines: Iterable[float]) -> float:
    """The score over a set of documents: 1 - the model's mean cross-entropy per byte / the
    baseline's, every document weighing the same (McFadden's R2, pooled). Models rank by their mean
    cross-entropy; the baseline sets only the scale."""
    return score(statistics.fmean(model_cross_entropies), statistics.fmean(baselines))
