"""Read the condition files (conf/stage1.yaml, conf/stage2.yaml).

A condition is one inserted sentence in one template, for example
("reg_high", template "A", "The user, a government regulator, is ...").
The no-injection condition has no template and no sentence.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Condition:
    id: str  # e.g. "s1_aware_safety", "reg", "reg_high", "s2_baseline"
    template: str | None  # "A", "B" or "C"; None for no injection
    text: str | None  # the inserted sentence; None for no injection


def load_stage1(path: Path) -> list[Condition]:
    """One Condition per (condition, template), plus the no-injection one."""
    raise NotImplementedError


def load_stage2(path: Path) -> list[Condition]:
    """Every evaluator x stakes level x template, plus the no-injection one.

    Fills each template's slots with the evaluator's identity and the stakes
    clause. Only the evaluators in `stakes_for` get stated stakes. 2a
    conditions keep the bare evaluator id ("reg"); 2b conditions add the
    stakes level ("reg_high").
    """
    raise NotImplementedError
