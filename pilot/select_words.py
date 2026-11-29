"""Pick a document's hard-but-knowable words from per-model surprisal.

Usage: uv run --project pilot python pilot/select_words.py pilot/results/<doc_id>
Reads words.csv and tokens.csv; writes selection.csv (one row per word: each model's bits, how
many models got it, then the rule's score, blank where no model got the word) and prints the
top words.

Bits are surprisal: 0 = the model was certain, and each extra bit halves the probability it gave.
A model "gets" a word when it ranked every token of the word first, so its own greedy guess was
the word. The rule: rank by the median, among words at least one model got. Rejected rules (max of
the min, median, spread, the model panel's rules, a context-gain rule) are in git history.
"""

import csv
import json
import statistics
import sys
from collections.abc import Callable
from pathlib import Path

TOP_N = 5
CONTEXT_CHARS = 60
# The opening word has no context before it, so no model can know it.
FIRST_ELIGIBLE_WORD = 1

Scorer = Callable[[list[float], dict], float | None]


def median_one(bits: list[float], word: dict) -> float | None:
    """The median, among words at least one model got."""
    return statistics.median(bits) if word["n_got"] >= 1 else None


HEURISTICS: dict[str, tuple[str, Scorer]] = {
    "median_one": ("Median, where at least one model got the word", median_one),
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
