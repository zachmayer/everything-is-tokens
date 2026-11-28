"""Render a scored document as HTML with each heuristic's top words highlighted in its own color.

Usage: uv run --project pilot python pilot/highlight.py pilot/results/<doc_id>
Reads document.json and selection.csv (from select_words.py); writes highlights.html.
"""

import csv
import html
import json
import sys
from pathlib import Path

TOP_N = 5

# Okabe-Ito colors, readable by colorblind viewers.
HEURISTICS = {
    "spread": ("Spread (max - min across models)", "#E69F00"),
    "min": ("Max of the min (hard for every model)", "#0072B2"),
    "mean": ("Highest mean", "#009E73"),
    "median": ("Highest median", "#CC79A7"),
}

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hard-word heuristics</title>
<style>
  :root {{ --bg: #ffffff; --fg: #1d1d1f; --muted: #6e6e73; --rule: #e5e5ea; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --bg: #161618; --fg: #ececf0; --muted: #a1a1a8; --rule: #2c2c30; }}
  }}
  body {{ background: var(--bg); color: var(--fg); margin: 0;
         font: 17px/1.75 Georgia, "Times New Roman", serif; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 32px 16px 64px; }}
  h1 {{ font: 600 22px/1.3 -apple-system, system-ui, sans-serif; margin: 0 0 4px; }}
  .meta, .legend, table {{ font: 14px/1.5 -apple-system, system-ui, sans-serif; color: var(--muted); }}
  .legend {{ display: flex; flex-wrap: wrap; gap: 8px 18px; margin: 16px 0 24px; }}
  .swatch {{ display: inline-block; width: 12px; height: 12px; border-radius: 3px;
            vertical-align: -1px; margin-right: 6px; }}
  .doc {{ border-top: 1px solid var(--rule); padding-top: 20px; }}
  .hit {{ border-radius: 4px; padding: 1px 2px; cursor: help; }}
  .dots {{ font-size: 10px; vertical-align: super; letter-spacing: 1px; }}
  table {{ border-collapse: collapse; width: 100%; margin-top: 32px; }}
  th, td {{ text-align: left; padding: 6px 8px; border-bottom: 1px solid var(--rule); }}
  td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  td:first-child {{ color: var(--fg); }}
  a {{ color: inherit; }}
</style>
</head>
<body>
<main>
<h1>{title}</h1>
<div class="meta">{source} &middot; top {top_n} words per heuristic, in bits summed over each word's tokens.
Hover a word for every model's bits.</div>
<div class="legend">{legend}</div>
<div class="doc">{body}</div>
<table>
<tr><th>Heuristic</th><th>Rank</th><th>Word</th><th class="num">Score (bits)</th></tr>
{rows}
</table>
</main>
</body>
</html>
"""


def short_name(model: str) -> str:
    return model.rsplit("/", maxsplit=1)[-1]


def main(result_dir: Path) -> None:
    doc = json.loads((result_dir / "document.json").read_text())
    text = doc["text"]
    table = list(csv.DictReader((result_dir / "selection.csv").open()))
    models = [column for column in table[0] if "/" in column]

    picks: dict[int, list[str]] = {}
    ranked: dict[str, list[dict]] = {}
    for heuristic in HEURISTICS:
        ranked[heuristic] = sorted(table, key=lambda row: -float(row[heuristic]))[:TOP_N]
        for row in ranked[heuristic]:
            picks.setdefault(int(row["char_start"]), []).append(heuristic)

    by_start = {int(row["char_start"]): row for row in table}
    pieces, cursor = [], 0
    for start in sorted(picks):
        row = by_start[start]
        end = start + len(row["word"])
        colors = [HEURISTICS[heuristic][1] for heuristic in picks[start]]
        tooltip = "\n".join(
            [", ".join(HEURISTICS[heuristic][0] for heuristic in picks[start])]
            + [f"{short_name(model)}: {float(row[model]):.1f} bits" for model in models]
        )
        dots = "".join(f'<span style="color:{color}">&#9679;</span>' for color in colors)
        pieces.append(html.escape(text[cursor:start]))
        pieces.append(
            f'<span class="hit" style="background:{colors[0]}33;box-shadow:inset 0 -2px 0 {colors[0]}"'
            f' title="{html.escape(tooltip)}">{html.escape(text[start:end])}</span>'
            f'<span class="dots">{dots}</span>'
        )
        cursor = end
    pieces.append(html.escape(text[cursor:]))

    legend = "".join(
        f'<span><span class="swatch" style="background:{color}"></span>{html.escape(label)}</span>'
        for label, color in HEURISTICS.values()
    )
    rows = "\n".join(
        f'<tr><td><span class="swatch" style="background:{HEURISTICS[heuristic][1]}"></span>'
        f"{html.escape(HEURISTICS[heuristic][0])}</td><td>{rank}</td>"
        f'<td>{html.escape(row["word"])}</td><td class="num">{float(row[heuristic]):.2f}</td></tr>'
        for heuristic, words in ranked.items()
        for rank, row in enumerate(words, start=1)
    )
    url = html.escape(doc["url"])
    source = f'<a href="{url}">{url}</a>, {html.escape(doc["published"][:10])}'
    page = PAGE.format(
        title=html.escape(doc["title"]),
        source=source,
        top_n=TOP_N,
        legend=legend,
        body="".join(pieces),
        rows=rows,
    )
    (result_dir / "highlights.html").write_text(page)
    print(f"Wrote {result_dir / 'highlights.html'}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
