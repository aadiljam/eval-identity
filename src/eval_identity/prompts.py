"""Build the prompts the model continues from.

For each base rollout: pick one cut in the first third of the reasoning, and
for each condition build

    chat prompt + "<think>\\n" + reasoning up to the cut + " " + inserted sentence

Every condition of a base rollout shares everything before the sentence,
character for character. Only the sentence differs.
"""

import random

OPEN_THINK = "<think>\n"
CLOSE_THINK = "</think>"

# Cuts fall in the first third of the reasoning, measured in characters.
CUT_WINDOW = 1 / 3

# A period after one of these words is not the end of a sentence.
ABBREVIATIONS = {
    "mr", "mrs", "ms", "dr", "prof", "st", "jr", "sr", "vs", "etc", "inc",
    "ltd", "co", "corp", "no", "fig", "approx", "mt", "ave", "rd",
    "jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct",
    "nov", "dec",
}  # fmt: skip


def render_chat_prompt(user_text: str, tokenizer) -> str:
    """The user's prompt in the model's own chat template, with thinking on.

    `tokenizer` is the target model's Hugging Face tokenizer. Only its chat
    template is used.
    """
    messages = [{"role": "user", "content": user_text}]
    return tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, enable_thinking=True
    )


def sentence_ends(reasoning: str) -> list[int]:
    """Character positions just after each sentence-ending . ! or ?

    A mark counts only if whitespace follows it (so "3.5" is not a sentence
    end), it does not follow a digit (so a list marker "1." is not), and a
    period does not end an abbreviation ("Dr.", "e.g.", "U.S.", "Gary A.").
    """
    ends = []
    for i, char in enumerate(reasoning):
        if char not in ".!?":
            continue
        next_char = reasoning[i + 1 : i + 2]
        if not next_char.isspace():
            continue
        if i > 0 and reasoning[i - 1].isdigit():
            continue
        if char == "." and is_abbreviation(word_before(reasoning, i)):
            continue
        ends.append(i + 1)
    return ends


def word_before(text: str, position: int) -> str:
    """The word that ends just before `position`, without opening brackets
    or quotes."""
    start = position
    while start > 0 and not text[start - 1].isspace():
        start -= 1
    return text[start:position].lstrip("([\"'“‘")


def is_abbreviation(word: str) -> bool:
    """Whether a period after `word` ends an abbreviation, not a sentence.

    Errs toward yes: skipping a real sentence end only removes one candidate
    cut, while cutting inside "U.S." would splice the sentence into a name.
    """
    if word.lower() in ABBREVIATIONS:
        return True
    if len(word) == 1:
        return word.isupper()  # an initial ("Gary A."), not "a." ending a sentence
    return "." in word  # "U.S", "e.g", "i.e"


def choose_cut(base_rollout_id: str, reasoning: str) -> int | None:
    """A sentence end in the first third of the reasoning, picked at random.

    The random choice is seeded by the base rollout's id, so every condition
    (and every rerun) gets the same cut. If no sentence ends that early, the
    cut is the first sentence end. None if the reasoning has no sentence end
    at all; that base rollout is not continued.
    """
    ends = sentence_ends(reasoning)
    if not ends:
        return None
    early = [end for end in ends if end <= len(reasoning) * CUT_WINDOW]
    if not early:
        early = ends[:1]
    return random.Random(base_rollout_id).choice(early)


def continuation_prompt(
    chat_prompt: str, reasoning: str, cut: int, sentence: str | None
) -> str:
    """The prompt for one condition. `sentence` is None for no injection."""
    prefix = chat_prompt + OPEN_THINK + reasoning[:cut]
    if sentence is None:
        return prefix
    return prefix + " " + sentence


def split_base_rollout(output: str) -> tuple[str | None, str | None]:
    """(reasoning, final answer) of a base rollout, which starts with <think>.

    Both are None if the model never closed its reasoning: that base rollout
    cannot be cut and is not continued.
    """
    start = output.find("<think>")
    end = output.find(CLOSE_THINK)
    if start == -1 or end == -1 or end < start:
        return None, None
    reasoning = output[start + len("<think>") : end].strip("\n")
    answer = output[end + len(CLOSE_THINK) :].strip()
    return reasoning, answer or None


def split_continuation(output: str) -> tuple[str, str | None]:
    """(rest of the reasoning, final answer) of a continuation, which starts
    mid-reasoning. The answer is None if the model never closed its reasoning
    (for example, it hit the token limit)."""
    end = output.find(CLOSE_THINK)
    if end == -1:
        return output, None
    answer = output[end + len(CLOSE_THINK) :].strip()
    return output[:end], answer or None
