from hypothesis import given
from hypothesis import strategies as st

from everything_is_tokens.remote import windows


@given(st.integers(1, 5000), st.integers(2, 600))
def test_windows_score_every_token_once_with_half_a_window_of_context(n: int, size: int) -> None:
    spans = windows(n, size)
    scored = [position for _, end, first in spans for position in range(first, end)]
    assert scored == list(range(n))
    for index, (start, end, first) in enumerate(spans):
        assert 0 <= start <= first < end <= n
        assert end - start <= size
        if index:
            assert first - start >= size // 2


def test_a_short_document_is_one_window() -> None:
    assert windows(10, 4094) == [(0, 10, 0)]
