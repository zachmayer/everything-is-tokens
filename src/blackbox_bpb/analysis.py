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


def word_of_token(text: str, spans: list[tuple[int, int]], start: int, end: int) -> int:
    """The word holding the token's first non-space character; whitespace-only goes to the next word."""
    piece = text[start:end]
    leading = len(piece) - len(piece.lstrip())
    anchor = start + leading if leading < len(piece) else end
    index = bisect.bisect_right([span[0] for span in spans], anchor) - 1
    if index < 0 or anchor >= spans[index][1]:
        index += 1
    return min(index, len(spans) - 1)


@dataclass(frozen=True)
class WordScore:
    bits: float
    got: bool  # the model's top guess was every token of the word


def word_scores(text: str, scores: TokenScores) -> dict[int, WordScore]:
    """Per word index: summed bits, and whether the model got it. Words with no token are absent."""
    spans = word_spans(text)
    logprobs: dict[int, list[float]] = {}
    got: dict[int, bool] = {}
    for start, end, logprob, rank in zip(
        scores["char_start"], scores["char_end"], scores["logprob"], scores["rank"], strict=True
    ):
        index = word_of_token(text, spans, start, end)
        logprobs.setdefault(index, []).append(logprob)
        got[index] = got.get(index, True) and rank == 1
    return {index: WordScore(bits(values), got[index]) for index, values in logprobs.items()}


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
