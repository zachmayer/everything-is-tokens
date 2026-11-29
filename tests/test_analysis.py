import math

from hypothesis import given
from hypothesis import strategies as st

from blackbox_bpb.analysis import nats, nats_per_byte, targets, word_scores, word_spans
from blackbox_bpb.remote import TokenScores

WORD = st.text(alphabet=st.characters(categories=["L", "N", "P"]), min_size=1, max_size=8)
GAP = st.sampled_from([" ", "  ", "\n", " \n "])


@st.composite
def tokenized(draw: st.DrawFn) -> tuple[str, TokenScores, list[int | None]]:
    """A text, its tokens as a BPE-style tokenizer cuts them (a leading space joins the word, any other
    whitespace is its own token, words split at random points), and each token's word index (None for
    whitespace-only tokens)."""
    words = draw(st.lists(WORD, min_size=1, max_size=12))
    text, starts, ends = "", [], []
    owners: list[int | None] = []
    for index, word in enumerate(words):
        gap = draw(GAP) if index else ""
        if gap.endswith(" ") and gap != " ":
            starts.append(len(text))
            ends.append(len(text) + len(gap) - 1)
            owners.append(None)
            text += gap[:-1]
            gap = " "
        elif gap and gap != " ":
            starts.append(len(text))
            ends.append(len(text) + len(gap))
            owners.append(None)
            text += gap
            gap = ""
        cuts = sorted(draw(st.sets(st.integers(1, len(word) - 1), max_size=3))) if len(word) > 1 else []
        pieces = [word[a:b] for a, b in zip([0, *cuts], [*cuts, len(word)], strict=True)]
        pieces[0] = gap + pieces[0]
        for piece in pieces:
            starts.append(len(text))
            ends.append(len(text) + len(piece))
            owners.append(index)
            text += piece
    n = len(starts)
    logprobs = draw(st.lists(st.floats(-20, 0), min_size=n, max_size=n))
    ranks = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    tops = [" "] * n  # every top guess starts a new word, so getting a word depends on ranks alone
    scores = TokenScores(char_start=starts, char_end=ends, logprob=logprobs, rank=ranks, top_token=tops)
    return text, scores, owners


@given(tokenized())
def test_every_word_gets_its_own_tokens(case: tuple[str, TokenScores, list[int | None]]) -> None:
    text, scores, owners = case
    words = word_scores(text, scores)
    assert sorted(words) == list(range(len(word_spans(text))))
    for index, word in words.items():
        mine = [i for i, owner in enumerate(owners) if owner == index]
        assert math.isclose(word.nats, nats([scores["logprob"][i] for i in mine]), abs_tol=1e-9)
        assert word.got == all(scores["rank"][i] == 1 for i in mine)


@given(tokenized())
def test_word_nats_plus_whitespace_nats_add_up_to_the_document(
    case: tuple[str, TokenScores, list[int | None]],
) -> None:
    text, scores, owners = case
    words = sum(word.nats for word in word_scores(text, scores).values())
    layout = nats(
        [logprob for logprob, owner in zip(scores["logprob"], owners, strict=True) if owner is None]
    )
    assert math.isclose(words + layout, nats(scores["logprob"]), abs_tol=1e-6)


def test_getting_a_word_means_ending_it_too() -> None:
    text = "cyber crime"
    scores = one_token_per_word(text, [-1.0, -1.0], [1, 1])
    assert word_scores(text, scores)[0].got
    scores["top_token"] = [" cyber", "crime"]  # after "cyber" the model's top guess runs on: "cybercrime"
    assert not word_scores(text, scores)[0].got


def test_a_token_spanning_two_words_leaves_both_out() -> None:
    scores = TokenScores(
        char_start=[0, 5, 9],
        char_end=[5, 8, 13],
        logprob=[-1.0, -1.0, -1.0],
        rank=[1, 1, 1],
        top_token=[" "] * 3,
    )
    assert sorted(word_scores("New York City", scores)) == [2]


def one_token_per_word(text: str, logprobs: list[float], ranks: list[int]) -> TokenScores:
    spans = word_spans(text)
    return TokenScores(
        char_start=[start for start, _ in spans],
        char_end=[end for _, end in spans],
        logprob=logprobs,
        rank=ranks,
        top_token=[" "] * len(spans),
    )


def test_nats_per_byte_divides_by_utf8_bytes() -> None:
    scores = one_token_per_word("héllo", [-3.0], [1])
    assert math.isclose(nats_per_byte("héllo", scores), 3 / 6)


def test_targets_rank_by_median_among_words_some_model_got() -> None:
    text = "# T\nalpha beta gamma"
    title = [-1.0, -1.0]
    by_model = {
        "a": one_token_per_word(text, [*title, -1.0, -9.0, -20.0], [1, 1, 1, 1, 2]),
        "b": one_token_per_word(text, [*title, -1.0, -8.0, -20.0], [1, 1, 1, 2, 2]),
        "c": one_token_per_word(text, [*title, -1.0, -7.0, -20.0], [1, 1, 1, 2, 2]),
    }
    picked = targets(text, by_model, count=5)
    assert [target.word for target in picked] == ["beta", "alpha"]  # nobody got gamma
    assert picked[0].got_by == ["a"]
    assert math.isclose(picked[0].median_nats, 8)


def test_targets_skip_the_title_line() -> None:
    text = "# Title words\nbody words"
    got_everything = one_token_per_word(text, [-9.0, -9.0, -9.0, -1.0, -1.0], [1, 1, 1, 1, 1])
    picked = targets(text, {"a": got_everything}, count=5)
    assert [target.word for target in picked] == ["body", "words"]
