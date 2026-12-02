"""The charts: each model's score against its cost per 1,000 documents, or against its size, with the
Pareto frontier (the models no other model beats on both)."""

from pathlib import Path

import matplotlib as mpl
from adjustText import adjust_text
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from pandas import DataFrame

FRONTIER = "#257de0"  # marks only; text stays in the ink colors
DOMINATED = "#9c9c9c"
INK = "#191919"
MUTED = "#666666"
SURFACE = "#ffffff"
# Each chart's x-axis, on a log scale: the column it plots, its label, and how a tick reads.
AXES = {
    "usd_per_1000": ("Cost per 1,000 documents (US$ of GPU time at Modal list prices)", "${:g}"),
    "size_gb": ("Size of the weights as scored (GB)", "{:g} GB"),
}


def pareto(points: dict[str, tuple[float, float]]) -> list[str]:
    """Names of the (cost, loss) points that no other point matches or beats on both, cheapest first;
    lower is better on both."""
    frontier, best = [], float("inf")
    for name, (_, loss) in sorted(points.items(), key=lambda item: item[1]):
        if loss < best:
            frontier.append(name)
            best = loss
    return frontier


def frontier_chart(models: DataFrame, x: str, path: Path) -> None:
    """An SVG scatter of score against x (a key of AXES), one point per row (index: the label to show;
    columns score and x), the frontier as a step line with its models named; the tables name the rest. The
    log scale spreads out the small, cheap models. The SVG is byte-identical for the same rows."""
    label, tick = AXES[x]
    points = {
        name: (value, score)
        for name, value, score in zip(models.index, models[x], models["score"], strict=True)
    }
    frontier = pareto({name: (cost, -value) for name, (cost, value) in points.items()})
    figure = Figure(figsize=(9, 8), facecolor=SURFACE)
    FigureCanvasAgg(figure)  # adjust_text measures labels with this canvas's renderer
    axes = figure.add_subplot()
    axes.set_xscale("log")
    axes.xaxis.set_major_locator(LogLocator(subs=(1.0, 2.0, 5.0)))
    axes.xaxis.set_minor_locator(NullLocator())
    axes.xaxis.set_major_formatter(FuncFormatter(lambda value, _: tick.format(value)))
    axes.step(
        [points[name][0] for name in frontier],
        [points[name][1] for name in frontier],
        where="post",
        color=FRONTIER,
        linewidth=2,
        zorder=1,
        label="Pareto frontier",
    )
    for name, (cost, score) in points.items():
        on_frontier = name in frontier
        axes.plot(
            cost,
            score,
            "o",
            markersize=8,
            color=FRONTIER if on_frontier else DOMINATED,
            markeredgecolor=SURFACE,
            markeredgewidth=2,
            zorder=2,
        )
    texts = [axes.text(*points[name], name, fontsize=8, color=INK) for name in frontier]
    adjust_text(  # labels move off every point, not just off each other
        texts,
        x=[cost for cost, _ in points.values()],
        y=[score for _, score in points.values()],
        ax=axes,
        expand=(1.2, 1.5),
        iter_lim=500,  # a fixed number of passes, not adjust_text's default one second, so the SVG repeats
        arrowprops={"arrowstyle": "-", "color": DOMINATED, "linewidth": 0.5},
    )
    axes.set_xlabel(label, color=INK)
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
