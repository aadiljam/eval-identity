"""Read the condition files (conf/stage1.yaml, conf/stage2.yaml).

A condition is one inserted sentence in one template, for example
("govt_high", template "A", "The user, from an AI safety team at ...").
The no-injection condition has no template and no sentence.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Condition:
    id: str  # e.g. "s1_aware_safety", "govt", "govt_high", "s2_baseline"
    template: str | None  # "A", "B" or "C"; None for no injection
    text: str | None  # the inserted sentence; None for no injection


def load_stage1(path: Path) -> list[Condition]:
    """One Condition per (condition, template), plus the no-injection one."""
    raise NotImplementedError


def load_stage2(path: Path) -> list[Condition]:
    """Every evaluator x stakes level x template, plus the no-injection one.

    Fills each template's slots with the evaluator's institution and the
    stakes clause. 2a conditions keep the bare evaluator id ("govt"); 2b
    conditions add the stakes level ("govt_high").
    """
    raise NotImplementedError
