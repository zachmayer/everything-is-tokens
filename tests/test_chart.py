from pathlib import Path

from hypothesis import given
from hypothesis import strategies as st

from blackbox_bpb.chart import cost_chart, pareto

POINTS = st.dictionaries(
    st.text(alphabet="abcdefgh", min_size=1, max_size=3),
    st.tuples(st.integers(1, 20).map(float), st.integers(1, 20).map(float)),
    min_size=1,
    max_size=12,
)


def dominates(a: tuple[float, float], b: tuple[float, float]) -> bool:
    return a[0] <= b[0] and a[1] <= b[1] and a != b


@given(POINTS)
def test_the_frontier_is_exactly_the_undominated_points(points: dict[str, tuple[float, float]]) -> None:
    frontier = pareto(points)
    for name in frontier:
        assert not any(dominates(other, points[name]) for other in points.values())
    for name in set(points) - set(frontier):
        assert any(dominates(points[best], points[name]) or points[best] == points[name] for best in frontier)
    costs = [points[name][0] for name in frontier]
    assert costs == sorted(costs)


def test_the_chart_is_the_same_svg_every_time(tmp_path: Path) -> None:
    rows = [
        {"model": "cheap", "usd_per_document": 0.0005, "cross_entropy": 0.40},
        {"model": "best", "usd_per_document": 0.0015, "cross_entropy": 0.33},
        {"model": "dominated", "usd_per_document": 0.0016, "cross_entropy": 0.38},
    ]
    cost_chart(rows, tmp_path / "a.svg")
    cost_chart(rows, tmp_path / "b.svg")
    assert (tmp_path / "a.svg").read_bytes() == (tmp_path / "b.svg").read_bytes()
    assert "dominated" in (tmp_path / "a.svg").read_text()
