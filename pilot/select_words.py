"""Rank a scored document's words by four hardness criteria across models.

Usage: uv run --project pilot python pilot/select_words.py pilot/results/<doc_id>
Reads words.csv; writes selection.csv (one row per word, a column per model, in bits) and
prints the top words for each criterion with their context.
"""

import csv
import json
import statistics
import sys
from pathlib import Path

TOP_N = 5
CONTEXT_CHARS = 60
# The opening word has no context before it, so no model can know it.
FIRST_ELIGIBLE_WORD = 1

CRITERIA = {
    "spread": "highest spread (max - min across models)",
    "min": "max of the min (hard for every model)",
    "mean": "highest mean",
    "median": "highest median",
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

    table = []
    for word in sorted(by_word.values(), key=lambda item: item["word_index"]):
        bits = [word[model] for model in models if model in word]
        if len(bits) < len(models) or word["word_index"] < FIRST_ELIGIBLE_WORD:
            continue
        word.update(
            min=min(bits),
            max=max(bits),
            mean=statistics.fmean(bits),
            median=statistics.median(bits),
            spread=max(bits) - min(bits),
        )
        table.append(word)

    with (result_dir / "selection.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=["word_index", "word", "char_start", *models, *CRITERIA, "max"]
        )
        writer.writeheader()
        writer.writerows(table)

    for criterion, label in CRITERIA.items():
        print(f"\n{label}:")
        for word in sorted(table, key=lambda item: -item[criterion])[:TOP_N]:
            start = word["char_start"]
            before = text[max(0, start - CONTEXT_CHARS) : start].replace("\n", " ")
            print(f"  {word[criterion]:6.2f} bits  ...{before}[{word['word']}]")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
