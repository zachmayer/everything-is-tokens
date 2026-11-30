import math

from blackbox_bpb.analysis import cross_entropy


def test_cross_entropy_divides_total_surprisal_by_utf8_bytes() -> None:
    assert math.isclose(cross_entropy("héllo", [-1.0, -2.0]), 3 / 6)
