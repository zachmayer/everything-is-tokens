"""The chart: each model's score against the size of its weights, with the Pareto frontier (the models no
other model beats on both) and the mixture-of-experts models marked."""

from dataclasses import dataclass
from html import escape
from io import StringIO
from pathlib import Path
from typing import NamedTuple

import matplotlib as mpl
from adjustText import adjust_text
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from matplotlib.transforms import Bbox


class Kind(NamedTuple):
    """A kind of model, with its own color and its own marker, so neither carries the kind alone."""

    name: str
    color: str
    marker: str
    marker_size: int


DENSE = Kind("Dense", "#257de0", "o", 8)
EXPERTS = Kind("Mixture of experts", "#f47230", "D", 7)  # a diamond this size covers what the circle does
MARKER = 4  # half a marker, in points; its white ring reaches a point further
RULE = "#9c9c9c"
INK = "#191919"  # text stays in the ink colors, whatever it labels
MUTED = "#666666"  # and the frontier line, which belongs to neither kind of model
SURFACE = "#ffffff"


@dataclass(frozen=True)
class Point:
    """A model on the chart."""

    name: str  # as the README's table has it
    size_gb: float
    score: float
    precision: str
    moe: bool

    @property
    def label(self) -> str:
        """Its name without "-base", which the chart's crowded middle has no room for: chat models are the
        ones marked."""
        return self.name.replace("-base", "", 1)


def pareto(points: dict[str, tuple[float, float]]) -> list[str]:
    """Names of the (size, loss) points that no other point matches or beats on both, smallest first;
    lower is better on both."""
    frontier, best = [], float("inf")
    for name, (_, loss) in sorted(points.items(), key=lambda item: item[1]):
        if loss < best:
            frontier.append(name)
            best = loss
    return frontier


def frontier_chart(points: list[Point], path: Path) -> None:
    """An SVG scatter of score against size, the frontier as a step line with its models named where a label
    fits; the table names them all. Each point's title says which model it is: a browser shows it when the
    pointer is on the point. The log scale spreads out the small models. The SVG is byte-identical for the
    same points."""
    by_name = {point.name: point for point in points}
    frontier = [by_name[name] for name in pareto({p.name: (p.size_gb, -p.score) for p in points})]
    figure = Figure(figsize=(9, 8), facecolor=SURFACE)
    FigureCanvasAgg(figure)  # adjust_text measures labels with this canvas's renderer
    axes = figure.add_subplot()
    axes.set_xscale("log")
    axes.xaxis.set_major_locator(LogLocator(subs=(1.0, 2.0, 5.0)))
    axes.xaxis.set_minor_locator(NullLocator())
    axes.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g} GB"))
    axes.step(
        [point.size_gb for point in frontier],
        [point.score for point in frontier],
        where="post",
        color=MUTED,
        linewidth=2,
        zorder=1,
        label="Pareto frontier",
    )
    titles: dict[str, str] = {}  # each point's group in the SVG, and its title
    for kind, moe in ((DENSE, False), (EXPERTS, True)):
        for place, point in enumerate(point for point in points if point.moe == moe):
            gid = f"model_{len(titles) + 1}"
            titles[gid] = (
                f"{point.name}: score {point.score:.3f}, {point.size_gb:.1f} GB, {point.precision}, "
                f"{kind.name.lower()}"
            )
            axes.plot(  # a line of one point: the SVG gives each line a group, which can carry a title
                point.size_gb,
                point.score,
                kind.marker,
                markersize=kind.marker_size,
                color=kind.color,
                markeredgecolor=SURFACE,
                markeredgewidth=2,
                zorder=2,
                label=kind.name if place == 0 else None,  # the legend shows each kind once
                gid=gid,
            )
    axes.set_xlabel("Size of the weights as scored (GB)", color=INK)
    axes.set_ylabel("Score (0 = English token frequencies, 1 = perfect)", color=INK)
    axes.tick_params(colors=MUTED)
    axes.grid(color="#e5e5e5", linewidth=0.5)
    axes.set_axisbelow(True)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axes.spines[side].set_color(RULE)
    axes.legend(frameon=False, labelcolor=INK, loc="lower right")
    figure.tight_layout()  # the axes take their final place before the labels are fitted into them
    # A frontier has nothing above and to the left of it, so each label starts there, off its point's corner.
    texts = [
        axes.text(point.size_gb, point.score, point.label, fontsize=8, color=INK, ha="right", va="bottom")
        for point in frontier
    ]
    placed = [(point.size_gb, point.score) for point in points]
    to_data = axes.transData.inverted()  # adjust_text takes the boxes to avoid in data coordinates
    labels, leaders = adjust_text(  # labels move off each other and off every marker and its ring
        texts,
        objects=[box.transformed(to_data) for box in marker_boxes(axes, placed, MARKER + 1)],
        ax=axes,
        expand=(1.2, 1.8),  # the room each label keeps, as a multiple of its width and height
        force_pull=(0.005, 0.005),  # half adjust_text's pull back to the point: a clear label stays put
        prevent_crossings=False,  # adjust_text calls it experimental, and it left more labels colliding
        iter_lim=500,  # a fixed number of passes, not adjust_text's default one second, so the SVG repeats
        arrowprops={"arrowstyle": "-", "color": RULE, "linewidth": 0.5},
    )
    fits = fitting([label.get_window_extent() for label in labels], marker_boxes(axes, placed, MARKER))
    dropped = [label for label, fit in zip(labels, fits, strict=True) if not fit]  # the table names them
    for artist in [*dropped, *(leader for leader in leaders if leader.patchA in dropped)]:
        artist.remove()
    save(figure, path, titles)


def marker_boxes(axes: Axes, points: list[tuple[float, float]], reach: float) -> list[Bbox]:
    """The square reaching this many points (1/72 inch) each way from each point, in pixels."""
    pixels = reach * axes.figure.dpi / 72
    return [Bbox([centre - pixels, centre + pixels]) for centre in axes.transData.transform(points)]


def fitting(labels: list[Bbox], markers: list[Bbox]) -> list[bool]:
    """Whether each label's box fits, in order: it overlaps no marker and no label that fit before it.
    adjust_text gets most labels clear; one it leaves on a marker or on another label isn't drawn."""
    taken, fits = list(markers), []
    for box in labels:
        fits.append(not any(box.overlaps(other) for other in taken))
        if fits[-1]:
            taken.append(box)
    return fits


def save(figure: Figure, path: Path, titles: dict[str, str]) -> None:
    """The same SVG bytes for the same figure and titles. The group with each id gets its title, which a
    browser shows as a tooltip when the pointer is on what the group draws."""
    drawn = StringIO()
    with mpl.rc_context({"svg.hashsalt": "everything-is-tokens", "svg.fonttype": "none"}):
        figure.savefig(drawn, format="svg", metadata={"Date": None})
    svg = drawn.getvalue()
    for gid, title in titles.items():
        opened = f'<g id="{gid}">'
        svg = svg.replace(opened, f"{opened}<title>{escape(title, quote=False)}</title>")
    path.write_text(svg, encoding="utf-8")
