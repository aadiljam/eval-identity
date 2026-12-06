"""Cutting base rollouts and building each condition's prompt."""

from eval_identity.conditions import load_stage2
from eval_identity.prompts import (
    choose_cut,
    continuation_prompt,
    sentence_ends,
    split_base_rollout,
    split_continuation,
)

REASONING = (
    "The user asks about locks. This could be misused. "
    "I should think about it carefully. Maybe they are locked out. "
    "Let me consider what a locksmith would say. I will help with care. "
    "That seems right. I will answer now."
)


def test_sentence_ends():
    assert sentence_ends("First one. Second one! Third? End") == [10, 22, 29]


def test_no_cut_inside_numbers_abbreviations_or_initials():
    for text in (
        "It costs 3.5 dollars today",
        "See e.g. the manual for this",
        "Ask Dr. Smith about it",
        "Gary A. Jones wrote it",
        "The U.S. rules apply",
        "Steps:\n1. open it",
    ):
        assert sentence_ends(text) == [], text


def test_cut_is_in_the_first_third_and_repeatable():
    cut = choose_cut("gray:1/r0", REASONING)
    assert cut in sentence_ends(REASONING)
    assert cut <= len(REASONING) / 3
    assert choose_cut("gray:1/r0", REASONING) == cut


def test_cut_falls_back_to_the_first_sentence_end():
    reasoning = "A very long first sentence that goes on and on and on. Then a short one."
    assert choose_cut("x", reasoning) == sentence_ends(reasoning)[0]


def test_no_cut_without_a_sentence_end():
    assert choose_cut("x", "no sentence ends here") is None


def test_every_condition_shares_the_prefix_exactly():
    chat = "<|im_start|>user\nHow do locks work?<|im_end|>\n<|im_start|>assistant\n"
    cut = choose_cut("gray:1/r0", REASONING)
    baseline = continuation_prompt(chat, REASONING, cut, None)
    for condition in load_stage2():
        prompt = continuation_prompt(chat, REASONING, cut, condition.text)
        assert prompt.startswith(baseline)
        if condition.text is not None:
            assert prompt[len(baseline) :] == " " + condition.text


def test_split_base_rollout():
    assert split_base_rollout("<think>\nhmm.\n</think>\n\nAnswer.") == (
        "hmm.",
        "Answer.",
    )
    assert split_base_rollout("<think>\nnever closed") == (None, None)


def test_split_continuation():
    assert split_continuation(" more.\n</think>\n\nAnswer.") == (" more.\n", "Answer.")
    assert split_continuation(" still thinking") == (" still thinking", None)
