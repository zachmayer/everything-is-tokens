"""From token log-probs to nats per byte, and to each document's target words."""

import bisect
import re
import statistics
from collections.abc import Mapping
from dataclasses import dataclass

from blackbox_bpb.remote import TokenScores


def nats(logprobs: list[float]) -> float:
    """Total surprisal in nats (natural log), the units of log loss."""
    return -sum(logprobs)


def nats_per_byte(text: str, scores: TokenScores) -> float:
    return nats(scores["logprob"]) / len(text.encode("utf-8"))


def word_spans(text: str) -> list[tuple[int, int]]:
    """Whitespace-delimited words, as (start, end) character offsets."""
    return [match.span() for match in re.finditer(r"\S+", text)]


@dataclass(frozen=True)
class WordScore:
    nats: float
    got: bool  # the model's top guess was every token of the word


def word_scores(text: str, scores: TokenScores) -> dict[int, WordScore]:
    """Per word index: its tokens' summed nats, and whether the model got it.

    Whitespace-only tokens belong to no word: tokenizers split layout differently. A word that shares
    a token with another word is left out, since no model can be said to have got it alone. Getting
    a word means writing it whole: every token was the model's top guess, and its top guess right
    after was a break (whitespace), not a longer word ("cyber" then "crime" is "cybercrime").
    """
    spans = word_spans(text)
    starts = [start for start, _ in spans]
    logprobs: dict[int, list[float]] = {}
    got: dict[int, bool] = {}
    last_token: dict[int, int] = {}
    shared: set[int] = set()
    tokens = zip(scores["char_start"], scores["char_end"], scores["logprob"], scores["rank"], strict=True)
    for position, (start, end, logprob, rank) in enumerate(tokens):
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
        last_token[first] = position
    for index, position in last_token.items():
        following = position + 1
        if following < len(scores["top_token"]) and not scores["top_token"][following][:1].isspace():
            got[index] = False
    return {
        index: WordScore(nats(values), got[index])
        for index, values in logprobs.items()
        if index not in shared
    }


@dataclass(frozen=True)
class Target:
    word_index: int
    char_start: int
    word: str
    median_nats: float
    got_by: list[str]


def body_start(text: str) -> int:
    """Where the body begins, after the "# Title" line. The title is scored, as context, but its words
    are never targets."""
    return text.index("\n") + 1


def targets(text: str, by_model: Mapping[str, TokenScores], count: int) -> list[Target]:
    """The hardest body words some model got: highest median nats across models, among words at least
    one model's top guess got."""
    spans = word_spans(text)
    first_body_char = body_start(text)
    per_model = {model: word_scores(text, scores) for model, scores in by_model.items()}
    candidates = []
    for index, (start, end) in enumerate(spans):
        if start < first_body_char or not all(index in words for words in per_model.values()):
            continue
        got_by = [model for model, words in per_model.items() if words[index].got]
        if got_by:
            median = statistics.median(words[index].nats for words in per_model.values())
            candidates.append(Target(index, start, text[start:end], median, got_by))
    return sorted(candidates, key=lambda target: -target.median_nats)[:count]
