"""The README's charts: each model's score against its cost per 1,000 documents, with the Pareto
frontier (the models no other model beats on both); and each model's score in each domain."""

from pathlib import Path

import matplotlib as mpl
from adjustText import adjust_text
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.colors import to_rgb
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from pandas import DataFrame

FRONTIER = "#257de0"  # marks only; text stays in the ink colors
DOMINATED = "#9c9c9c"
INK = "#191919"
MUTED = "#666666"
SURFACE = "#ffffff"
HEAT = "#1b5cb3"  # a column's best cell is 70% of this over white, so ink stays legible


def pareto(points: dict[str, tuple[float, float]]) -> list[str]:
    """Names of the (cost, loss) points that no other point matches or beats on both, cheapest first;
    lower is better on both."""
    frontier, best = [], float("inf")
    for name, (_, loss) in sorted(points.items(), key=lambda item: item[1]):
        if loss < best:
            frontier.append(name)
            best = loss
    return frontier


def cost_chart(models: DataFrame, path: Path) -> None:
    """An SVG scatter of score against cost per 1,000 documents, one point per row (index: model name;
    columns score and usd_per_document), every model named, the frontier as a step line. The SVG is
    byte-identical for the same rows."""
    points = {
        name: (1000 * usd, score)
        for name, usd, score in zip(models.index, models["usd_per_document"], models["score"], strict=True)
    }
    frontier = pareto({name: (cost, -value) for name, (cost, value) in points.items()})
    figure = Figure(figsize=(8, 5.5), facecolor=SURFACE)
    FigureCanvasAgg(figure)  # adjust_text measures labels with this canvas's renderer
    axes = figure.add_subplot()
    axes.step(
        [points[name][0] for name in frontier],
        [points[name][1] for name in frontier],
        where="post",
        color=FRONTIER,
        linewidth=2,
        zorder=1,
        label="Pareto frontier",
    )
    for name, (cost, loss) in points.items():
        on_frontier = name in frontier
        axes.plot(
            cost,
            loss,
            "o",
            markersize=8,
            color=FRONTIER if on_frontier else DOMINATED,
            markeredgecolor=SURFACE,
            markeredgewidth=2,
            zorder=2,
        )
    texts = [
        axes.text(cost, loss, name, fontsize=8, color=INK if name in frontier else MUTED)
        for name, (cost, loss) in points.items()
    ]
    adjust_text(texts, ax=axes, arrowprops={"arrowstyle": "-", "color": DOMINATED, "linewidth": 0.5})
    axes.set_xlabel("Cost per 1,000 documents (US$ of GPU time at Modal list prices)", color=INK)
    axes.set_ylabel("Score (0 = English token frequencies, 1 = perfect)", color=INK)
    axes.tick_params(colors=MUTED)
    axes.grid(color="#e5e5e5", linewidth=0.5)
    axes.set_axisbelow(True)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axes.spines[side].set_color(DOMINATED)
    axes.legend(frameon=False, labelcolor=INK, loc="lower right")
    save(figure, path)


def heatmap(table: DataFrame, title: str, path: Path) -> None:
    """An SVG of the table's values, each column shaded from its lowest value (white) to its highest
    (blue), its best in bold, and each column's spread (best - worst) beneath."""
    rows, columns, values = list(table.index), list(table.columns), table.to_numpy().tolist()
    figure = Figure(figsize=(2.9 + 0.8 * len(columns), 1.2 + 0.3 * (len(rows) + 1)), facecolor=SURFACE)
    axes = figure.add_subplot()
    heat = to_rgb(HEAT)
    for j in range(len(columns)):
        column = [row[j] for row in values]
        low, high = min(column), max(column)
        for i, value in enumerate(column):
            strength = 0.06 + 0.64 * ((value - low) / (high - low) if high > low else 1)
            fill = tuple(1 - strength * (1 - channel) for channel in heat)
            axes.add_patch(Rectangle((j, i), 1, 1, facecolor=fill, edgecolor=SURFACE, linewidth=1.5))
            weight = "bold" if value == high else "normal"
            axes.text(
                j + 0.5,
                i + 0.5,
                f"{value:.3f}",
                ha="center",
                va="center",
                fontsize=9,
                color=INK,
                weight=weight,
            )
        axes.text(
            j + 0.5, len(rows) + 0.5, f"{high - low:.3f}", ha="center", va="center", fontsize=9, color=MUTED
        )
    axes.axvline(1, color=SURFACE, linewidth=5)  # sets the first column (overall) apart
    axes.set_xlim(0, len(columns))
    axes.set_ylim(len(rows) + 1, 0)
    axes.set_xticks([j + 0.5 for j in range(len(columns))], columns)
    axes.xaxis.tick_top()
    axes.set_yticks([i + 0.5 for i in range(len(rows) + 1)], [*rows, "Spread (best - worst)"])
    axes.get_yticklabels()[-1].set_color(MUTED)
    axes.tick_params(length=0, labelsize=9, labelcolor=INK)
    for spine in axes.spines.values():
        spine.set_visible(False)
    axes.set_title(title, loc="left", color=INK, fontsize=10, pad=12)
    save(figure, path)


def save(figure: Figure, path: Path) -> None:
    """The same SVG bytes for the same figure."""
    figure.tight_layout()
    with mpl.rc_context({"svg.hashsalt": "everything-is-tokens", "svg.fonttype": "none"}):
        figure.savefig(path, format="svg", metadata={"Date": None})
