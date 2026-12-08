import re
from pathlib import Path

from hypothesis import given
from hypothesis import strategies as st
from matplotlib.transforms import Bbox

from everything_is_tokens.chart import Point, fitting, frontier_chart, pareto

SIZES_AND_LOSSES = st.dictionaries(
    st.text(alphabet="abcdefgh", min_size=1, max_size=3),
    st.tuples(st.integers(1, 20).map(float), st.integers(1, 20).map(float)),
    min_size=1,
    max_size=12,
)


def dominates(a: tuple[float, float], b: tuple[float, float]) -> bool:
    return a[0] <= b[0] and a[1] <= b[1] and a != b


@given(SIZES_AND_LOSSES)
def test_the_frontier_is_exactly_the_undominated_points(points: dict[str, tuple[float, float]]) -> None:
    frontier = pareto(points)
    for name in frontier:
        assert not any(dominates(other, points[name]) for other in points.values())
    for name in set(points) - set(frontier):
        assert any(dominates(points[best], points[name]) or points[best] == points[name] for best in frontier)
    costs = [points[name][0] for name in frontier]
    assert costs == sorted(costs)


POINTS = [
    Point("small-base", size_gb=2.0, score=0.80, precision="bfloat16", moe=False),
    Point("best (chat)", size_gb=60.0, score=0.85, precision="FP8", moe=False),
    Point("dominated & co", size_gb=70.0, score=0.82, precision="bfloat16", moe=True),  # SVG escapes the &
]


def test_the_chart_is_the_same_svg_every_time(tmp_path: Path) -> None:
    frontier_chart(POINTS, tmp_path / "a.svg")
    frontier_chart(POINTS, tmp_path / "b.svg")
    assert (tmp_path / "a.svg").read_bytes() == (tmp_path / "b.svg").read_bytes()
    svg = (tmp_path / "a.svg").read_text()
    assert ">small</text>" in svg  # without its -base
    assert ">best (chat)</text>" in svg
    assert not re.search(r">dominated[^<]*</text>", svg)  # only the frontier is named
    assert "Size of the weights" in svg
    assert "Dense" in svg  # the legend names both kinds of model
    assert "Mixture of experts" in svg
    assert "#257de0" in svg  # and each kind has its own color
    assert "#f47230" in svg


def test_every_point_has_one_title_saying_which_model_it_is(tmp_path: Path) -> None:
    frontier_chart(POINTS, tmp_path / "chart.svg")
    svg = (tmp_path / "chart.svg").read_text()
    assert sorted(re.findall(r"<title>([^<]*)</title>", svg)) == [
        "best (chat): score 0.850, 60.0 GB, FP8, dense",
        "dominated &amp; co: score 0.820, 70.0 GB, bfloat16, mixture of experts",
        "small-base: score 0.800, 2.0 GB, bfloat16, dense",
    ]
    # a title is in the group that draws its own point: left to right, the points are in order of size
    marked = re.findall(r'<title>(\w+)[^<]*</title>.*?<use [^>]* x="([\d.]+)"', svg, flags=re.DOTALL)
    left_to_right = [name for name, _ in sorted(marked, key=lambda point: float(point[1]))]
    assert left_to_right == ["small", "best", "dominated"]


def test_a_label_left_on_a_marker_or_on_a_kept_label_does_not_fit() -> None:
    marker = Bbox([[0, 0], [8, 8]])
    on_marker = Bbox([[6, 6], [40, 16]])
    clear = Bbox([[10, 20], [50, 30]])
    on_clear = Bbox([[45, 25], [90, 35]])
    on_the_dropped_one_only = Bbox([[20, 9], [60, 18]])
    labels = [on_marker, clear, on_clear, on_the_dropped_one_only]
    assert fitting(labels, [marker]) == [False, True, False, True]
