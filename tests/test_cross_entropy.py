import math

from everything_is_tokens.cross_entropy import baseline_per_byte, english_unigram, per_byte


def test_cross_entropy_divides_total_surprisal_by_utf8_bytes() -> None:
    assert math.isclose(per_byte("héllo", [-1.0, -2.0]), 3 / 6)


def test_the_baseline_charges_rare_and_unseen_tokens_more() -> None:
    encoding, surprisal = english_unigram()
    unseen = max(surprisal.values())
    assert surprisal[encoding.encode_ordinary(" the")[0]] < unseen
    assert baseline_per_byte("the the the the") < baseline_per_byte("zygomorphic quokka")
