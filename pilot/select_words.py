"""Score a document's words under several hard-word heuristics, from per-model surprisal.

Usage: uv run --project pilot python pilot/select_words.py pilot/results/<doc_id>
Reads words.csv and sentence_words.csv; writes selection.csv (one row per word: each model's
bits, then each heuristic's score, blank where the heuristic rules the word out) and prints
each heuristic's top words.

The first four are ours; the next four are the rules a model panel proposed on 2026-11-28, from a
neutral brief ("hard but knowable"), applied as the panelists ran them on this 5-model pilot.
The last, "shannon", is the current pick: Shannon's 1951 test of knowability is how much the
earlier text lowers a word's surprisal, measured here as sentence-only bits minus full-document bits.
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

# Thresholds in bits, as each panelist proposed them.
ASTRA_EASY_MAX, ASTRA_HARD_MIN = 3, 4
SOL_MEDIAN_MIN, SOL_SUPPORT_MAX = 4, 4
GEMINI_FIRST_WORD, GEMINI_FLOOR_MAX = 5, 5
# Earlier sentences must cut the median model's surprisal by at least this much (4x the odds).
SHANNON_GAIN_MIN = 2

Scorer = Callable[[list[float], dict], float | None]


def bare(word: dict) -> str:
    return word["word"].strip(PUNCTUATION)


def lab_gap(bits: list[float], _word: dict) -> float | None:
    """Astra: k-th easiest and k-th hardest lab; need a <= 3 and b >= 4 bits; score b - a."""
    ordered = sorted(bits)
    k = max(2, math.ceil(len(bits) / 4))
    easy, hard = ordered[k - 1], ordered[-k]
    return hard - easy if easy <= ASTRA_EASY_MAX and hard >= ASTRA_HARD_MIN else None


def median_with_support(bits: list[float], word: dict) -> float | None:
    """Sol: letters-only words; median >= 4 bits and >= 25% of labs (min 2) at <= 4 bits; score median."""
    if not re.fullmatch(r"[^\W\d_]+", bare(word)):
        return None
    median = statistics.median(bits)
    support = sum(value <= SOL_SUPPORT_MAX for value in bits)
    return median if median >= SOL_MEDIAN_MIN and support >= max(2, math.ceil(len(bits) / 4)) else None


def frontier_floor_gap(bits: list[float], word: dict) -> float | None:
    """Gemini: words of 3+ letters past the 5th; 25th percentile <= 5 bits; score P75 - P25."""
    if word["word_index"] < GEMINI_FIRST_WORD or not re.fullmatch(
        r"[A-Za-z]{3,}(-[A-Za-z]{2,})*", bare(word)
    ):
        return None
    low, _, high = statistics.quantiles(bits, n=4, method="inclusive")
    return high - low if low <= GEMINI_FLOOR_MAX else None


def strong_weak_gap(bits: list[float], word: dict) -> float | None:
    """Opus (its pilot proxy): no digits, past the title and 15 words; score median - second-best."""
    if any(char.isdigit() for char in word["word"]) or not word["past_opening"]:
        return None
    return statistics.median(bits) - sorted(bits)[1]


def shannon(bits: list[float], word: dict) -> float | None:
    """Max of the min, among words the earlier sentences help (skips each sentence's first word)."""
    if word["piece_first"] or word["context_gain"] < SHANNON_GAIN_MIN:
        return None
    return min(bits)


HEURISTICS: dict[str, tuple[str, Scorer]] = {
    "spread": ("Spread (max - min across models)", lambda bits, _: max(bits) - min(bits)),
    "min": ("Max of the min (hard for every model)", lambda bits, _: min(bits)),
    "mean": ("Highest mean", lambda bits, _: statistics.fmean(bits)),
    "median": ("Highest median", lambda bits, _: statistics.median(bits)),
    "lab_gap": ("Lab gap (panel: GPT-6.2 Astra)", lab_gap),
    "median_support": ("Median with support (panel: GPT-6.2 Sol)", median_with_support),
    "floor_gap": ("Frontier floor gap (panel: Gemini 4 Carbon)", frontier_floor_gap),
    "strong_weak": ("Strong-weak gap, proxy (panel: Claude Opus)", strong_weak_gap),
    "shannon": ("Final: max of the min, where earlier sentences help (>= 2 bits)", shannon),
}

# Opus skips the first sentence (here the title) and the 15 words after it.
WORDS_AFTER_TITLE = 15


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
    sentence_bits: dict[tuple[str, int], float] = {}
    for row in csv.DictReader((result_dir / "sentence_words.csv").open()):
        sentence_bits[(row["model"], int(row["word_index"]))] = float(row["bits"])
        by_word[int(row["word_index"])]["piece_first"] = row["piece_first"] == "True"
    words = sorted(by_word.values(), key=lambda item: item["word_index"])
    title_end = next((word["word_index"] for word in words if word["word"].endswith(".")), 0)

    table = []
    for word in words:
        bits = [word[model] for model in models if model in word]
        if len(bits) < len(models) or word["word_index"] < FIRST_ELIGIBLE_WORD:
            continue
        word["past_opening"] = word["word_index"] > title_end + WORDS_AFTER_TITLE
        word["context_gain"] = statistics.median(
            sentence_bits[(model, word["word_index"])] - word[model] for model in models
        )
        for name, (_, scorer) in HEURISTICS.items():
            word[name] = scorer(bits, word)
        table.append(word)

    with (result_dir / "selection.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["word_index", "word", "char_start", *models, "context_gain", *HEURISTICS],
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
