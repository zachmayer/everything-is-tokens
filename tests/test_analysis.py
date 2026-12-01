import math

from everything_is_tokens.analysis import (
    baseline_cross_entropy,
    cross_entropy,
    english_unigram,
)


def test_cross_entropy_divides_total_surprisal_by_utf8_bytes() -> None:
    assert math.isclose(cross_entropy("héllo", [-1.0, -2.0]), 3 / 6)


def test_the_baseline_charges_rare_and_unseen_tokens_more() -> None:
    encoding, surprisal = english_unigram()
    unseen = max(surprisal.values())
    assert surprisal[encoding.encode_ordinary(" the")[0]] < unseen
    assert baseline_cross_entropy("the the the the") < baseline_cross_entropy("zygomorphic quokka")
