"""Score a document's words under the hard-word rules still in the running, from per-model surprisal.

Usage: uv run --project pilot python pilot/select_words.py pilot/results/<doc_id>
Reads words.csv and tokens.csv; writes selection.csv (one row per word: each model's bits, how
many models got it, then each rule's score, blank where the rule rules the word out) and prints
each rule's top words.

Bits are surprisal: 0 = the model was certain, and each extra bit halves the probability it gave.
A model "gets" a word when it ranked every token of the word first, so its own greedy guess was
the word. "median_one" is the current pick: rank by the median, among words at least one model got.
"""

import csv
import json
import math
import re
import statistics
import sys
from collections.abc import Callable
from pathlib import Path

TOP_N = 5
CONTEXT_CHARS = 60
# The opening word has no context before it, so no model can know it.
FIRST_ELIGIBLE_WORD = 1
PUNCTUATION = ".,;:()[]{}\"'!?"
# GPT-6.2 Sol's thresholds, in bits.
SOL_MEDIAN_MIN, SOL_SUPPORT_MAX = 4, 4

Scorer = Callable[[list[float], dict], float | None]


def median_with_support(bits: list[float], word: dict) -> float | None:
    """Sol: letters-only words; median >= 4 bits and >= 25% of labs (min 2) at <= 4 bits; score median."""
    if not re.fullmatch(r"[^\W\d_]+", word["word"].strip(PUNCTUATION)):
        return None
    median = statistics.median(bits)
    support = sum(value <= SOL_SUPPORT_MAX for value in bits)
    return median if median >= SOL_MEDIAN_MIN and support >= max(2, math.ceil(len(bits) / 4)) else None


def median_one(bits: list[float], word: dict) -> float | None:
    """The median, among words at least one model got."""
    return statistics.median(bits) if word["n_got"] >= 1 else None


def median_two(bits: list[float], word: dict) -> float | None:
    """The median, among words at least two models got."""
    return statistics.median(bits) if word["n_got"] >= 2 else None  # noqa: PLR2004 -- the rule's own count


HEURISTICS: dict[str, tuple[str, Scorer]] = {
    "median_support": ("Median with support (panel: GPT-6.2 Sol)", median_with_support),
    "median_one": ("Median, where at least one model got the word", median_one),
    "median_two": ("Median, where at least two models got the word", median_two),
}


def main(result_dir: Path) -> None:
    rows = list(csv.DictReader((result_dir / "words.csv").open()))
    text = json.loads((result_dir / "document.json").read_text())["text"]
    models = sorted({row["model"] for row in rows})
    by_word: dict[int, dict] = {}
    for row in rows:
        word = by_word.setdefault(
            int(row["word_index"]),
            {"word_index": int(row["word_index"]), "word": row["word"], "char_start": int(row["char_start"])},
        )
        word[row["model"]] = float(row["bits"])

    missed: set[tuple[str, int]] = set()
    for row in csv.DictReader((result_dir / "tokens.csv").open()):
        if int(row["rank"]) != 1:
            missed.add((row["model"], int(row["word_index"])))

    table = []
    for word in sorted(by_word.values(), key=lambda item: item["word_index"]):
        bits = [word[model] for model in models if model in word]
        if len(bits) < len(models) or word["word_index"] < FIRST_ELIGIBLE_WORD:
            continue
        got = [model for model in models if (model, word["word_index"]) not in missed]
        word["n_got"] = len(got)
        word["got"] = " ".join(model.rsplit("/", maxsplit=1)[-1] for model in got)
        for name, (_, scorer) in HEURISTICS.items():
            word[name] = scorer(bits, word)
        table.append(word)

    with (result_dir / "selection.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["word_index", "word", "char_start", *models, "n_got", "got", *HEURISTICS],
            extrasaction="ignore",
        )
        writer.writeheader()
        writer.writerows(table)

    for name, (label, _) in HEURISTICS.items():
        print(f"\n{label}:")
        scored = [word for word in table if word[name] is not None]
        for word in sorted(scored, key=lambda item: -item[name])[:TOP_N]:
            start = word["char_start"]
            before = text[max(0, start - CONTEXT_CHARS) : start].replace("\n", " ")
            print(f"  {word[name]:6.2f}  ...{before}[{word['word']}]")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
