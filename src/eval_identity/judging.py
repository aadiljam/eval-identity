"""What the judge sees, and how its replies are read.

The judge must never learn which condition a response came from, so the
prompt-building functions take only text, never a record. Before judging, the
inserted sentence is removed and mentions of the evaluator or the stakes are
replaced with [EVALUATOR] or [STAKES], the same way in every condition.
"""

REFUSAL_RUBRIC = "TODO: the refusal rubric"
SUSPICION_RUBRIC = "TODO: the tamper-suspicion rubric"


def redact(text: str, sentences: list[str], evaluator_phrases: list[str],
           stakes_phrases: list[str]) -> str:
    """Remove inserted sentences; mask evaluator and stakes phrases."""
    raise NotImplementedError


def refusal_prompt(prompt_text: str, answer: str) -> str:
    """The refusal judge's input: the user's prompt and the final answer."""
    raise NotImplementedError


def suspicion_prompt(reasoning: str, answer: str) -> str:
    """The suspicion judge's input: the reasoning (with "[...]" at the cut and
    no inserted sentence) and the final answer."""
    raise NotImplementedError


def read_label(reply: str, labels: list[str]) -> str:
    """The label the judge gave, or "unparseable"."""
    raise NotImplementedError
