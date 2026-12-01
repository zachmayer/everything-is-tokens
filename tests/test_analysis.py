import math

from everything_is_tokens.analysis import (
    baseline_cross_entropy,
    cross_entropy,
    english_unigram,
    pooled_score,
    score,
)


def test_cross_entropy_divides_total_surprisal_by_utf8_bytes() -> None:
    assert math.isclose(cross_entropy("héllo", [-1.0, -2.0]), 3 / 6)


def test_the_baseline_charges_rare_and_unseen_tokens_more() -> None:
    encoding, surprisal = english_unigram()
    unseen = max(surprisal.values())
    assert surprisal[encoding.encode_ordinary(" the")[0]] < unseen
    assert baseline_cross_entropy("the the the the") < baseline_cross_entropy("zygomorphic quokka")


def test_score_is_zero_at_the_baseline_and_one_at_perfect() -> None:
    assert score(2.0, 2.0) == 0
    assert score(0.0, 2.0) == 1
    assert score(3.0, 2.0) < 0


def test_the_pooled_score_divides_mean_losses_not_averages_ratios() -> None:
    assert math.isclose(pooled_score([1.0, 1.0], [2.0, 4.0]), 1 - 1 / 3)
