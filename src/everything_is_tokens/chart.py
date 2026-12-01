"""The README's chart: each model's score against its cost per 1,000 documents, with the Pareto
frontier (the models no other model beats on both)."""

from pathlib import Path

import matplotlib as mpl
from adjustText import adjust_text
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from pandas import DataFrame

FRONTIER = "#257de0"  # marks only; text stays in the ink colors
DOMINATED = "#9c9c9c"
INK = "#191919"
MUTED = "#666666"
SURFACE = "#ffffff"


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
    columns score and usd_per_1000), every model named, the frontier as a step line. The SVG is
    byte-identical for the same rows."""
    points = {
        name: (usd, score)
        for name, usd, score in zip(models.index, models["usd_per_1000"], models["score"], strict=True)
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


def save(figure: Figure, path: Path) -> None:
    """The same SVG bytes for the same figure."""
    figure.tight_layout()
    with mpl.rc_context({"svg.hashsalt": "everything-is-tokens", "svg.fonttype": "none"}):
        figure.savefig(path, format="svg", metadata={"Date": None})
