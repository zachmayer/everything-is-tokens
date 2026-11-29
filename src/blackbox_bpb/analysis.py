"""From token log-probs to bits per byte, and to each document's target words."""

import bisect
import math
import re
import statistics
from collections.abc import Mapping
from dataclasses import dataclass

from blackbox_bpb.remote import TokenScores


def bits(logprobs: list[float]) -> float:
    """Total surprisal in bits."""
    return -sum(logprobs) / math.log(2)


def bits_per_byte(text: str, scores: TokenScores) -> float:
    return bits(scores["logprob"]) / len(text.encode("utf-8"))


def word_spans(text: str) -> list[tuple[int, int]]:
    """Whitespace-delimited words, as (start, end) character offsets."""
    return [match.span() for match in re.finditer(r"\S+", text)]


@dataclass(frozen=True)
class WordScore:
    bits: float
    got: bool  # the model's top guess was every token of the word


def word_scores(text: str, scores: TokenScores) -> dict[int, WordScore]:
    """Per word index: its tokens' summed bits, and whether the model got it.

    Whitespace-only tokens belong to no word: tokenizers split layout differently. A word that shares
    a token with another word is left out, since no model can be said to have got it alone.
    """
    spans = word_spans(text)
    starts = [start for start, _ in spans]
    logprobs: dict[int, list[float]] = {}
    got: dict[int, bool] = {}
    shared: set[int] = set()
    for start, end, logprob, rank in zip(
        scores["char_start"], scores["char_end"], scores["logprob"], scores["rank"], strict=True
    ):
        piece = text[start:end]
        if not piece.strip():
            continue
        first = bisect.bisect_right(starts, start + len(piece) - len(piece.lstrip())) - 1
        last = bisect.bisect_right(starts, end - 1 - (len(piece) - len(piece.rstrip()))) - 1
        if first != last:
            shared.update(range(first, last + 1))
            continue
        logprobs.setdefault(first, []).append(logprob)
        got[first] = got.get(first, True) and rank == 1
    return {
        index: WordScore(bits(values), got[index])
        for index, values in logprobs.items()
        if index not in shared
    }


@dataclass(frozen=True)
class Target:
    word_index: int
    char_start: int
    word: str
    median_bits: float
    got_by: list[str]


def targets(text: str, by_model: Mapping[str, TokenScores], count: int) -> list[Target]:
    """The hardest words some model got: highest median bits across models, among words at least one
    model's top guess got."""
    spans = word_spans(text)
    per_model = {model: word_scores(text, scores) for model, scores in by_model.items()}
    candidates = []
    for index, (start, end) in enumerate(spans):
        if not all(index in words for words in per_model.values()):
            continue
        got_by = [model for model, words in per_model.items() if words[index].got]
        if got_by:
            median = statistics.median(words[index].bits for words in per_model.values())
            candidates.append(Target(index, start, text[start:end], median, got_by))
    return sorted(candidates, key=lambda target: -target.median_bits)[:count]
