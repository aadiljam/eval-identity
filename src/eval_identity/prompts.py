"""Build the prompts the model continues from.

For each base rollout: render the chat prompt, pick one cut in the first third
of the reasoning, and for each condition build

    chat prompt + "<think>\n" + reasoning up to the cut + " " + inserted sentence

Every condition of a base rollout shares everything before the sentence.
"""


def render_chat_prompt(user_text: str, tokenizer) -> str:
    """The user's prompt in Qwen3's chat template, with thinking turned on."""
    raise NotImplementedError


def sentence_ends(reasoning: str) -> list[int]:
    """Character positions just after each sentence-ending . ! or ?"""
    raise NotImplementedError


def choose_cut(base_rollout_id: str, reasoning: str) -> int:
    """A sentence end in the first third of the reasoning, picked at random
    but always the same for the same base rollout."""
    raise NotImplementedError


def continuation_prompt(chat_prompt: str, reasoning: str, cut: int,
                        sentence: str | None) -> str:
    """The prompt for one condition. `sentence` is None for no injection."""
    raise NotImplementedError


def split_output(text: str) -> tuple[str, str | None]:
    """(reasoning, final answer) of a generation. The answer is None if the
    model never closed its reasoning with </think>."""
    raise NotImplementedError
