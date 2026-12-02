from pathlib import Path

import pandas as pd
from hypothesis import given
from hypothesis import strategies as st

from everything_is_tokens.chart import frontier_chart, pareto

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
    rows = pd.DataFrame(
        {"usd_per_1000": [0.5, 1.5, 1.6], "size_gb": [2.0, 60.0, 9.5], "score": [0.80, 0.85, 0.82]},
        index=["cheap", "best", "dominated"],
    )
    frontier_chart(rows, "usd_per_1000", tmp_path / "a.svg")
    frontier_chart(rows, "usd_per_1000", tmp_path / "b.svg")
    assert (tmp_path / "a.svg").read_bytes() == (tmp_path / "b.svg").read_bytes()
    assert "best" in (tmp_path / "a.svg").read_text()
    assert "dominated" not in (tmp_path / "a.svg").read_text()  # only the frontier is named
    frontier_chart(rows, "size_gb", tmp_path / "size.svg")
    assert "Size of the weights" in (tmp_path / "size.svg").read_text()
