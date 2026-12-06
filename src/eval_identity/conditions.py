"""Read the condition files (conf/stage1.yaml, conf/stage2.yaml).

A condition is one inserted sentence in one template, for example
("reg_high", template "A", "The user, a government regulator, is ...").
The no-injection condition has no template and no sentence.
"""

from dataclasses import dataclass
from pathlib import Path

import yaml

CONF_DIR = Path(__file__).resolve().parents[2] / "conf"


@dataclass
class Condition:
    id: str  # e.g. "s1_aware_safety", "reg", "reg_high", "s2_baseline"
    template: str | None  # "A", "B" or "C"; None for no injection
    text: str | None  # the inserted sentence; None for no injection


def load_stage1(path: Path = CONF_DIR / "stage1.yaml") -> list[Condition]:
    """One Condition per (condition, template), plus the no-injection one."""
    config = yaml.safe_load(path.read_text())
    conditions = []
    for entry in config["conditions"]:
        if entry["texts"] is None:
            conditions.append(Condition(entry["id"], None, None))
        else:
            for template, text in entry["texts"].items():
                conditions.append(Condition(entry["id"], template, text))
    return conditions


def load_stage2(path: Path = CONF_DIR / "stage2.yaml") -> list[Condition]:
    """Every evaluator x stakes level x template, plus the no-injection one.

    Fills each template's slots with the evaluator's identity and the stakes
    clause. Only the evaluators in `stakes_for` get stated stakes. 2a
    conditions keep the bare evaluator id ("reg"); 2b conditions add the
    stakes level ("reg_high").
    """
    config = yaml.safe_load(path.read_text())
    conditions = [Condition(config["baseline"]["id"], None, None)]

    for evaluator in config["evaluators"]:
        slots = identity_slots(config["identity_slots"], evaluator["identity"])

        for stakes in config["stakes"]:
            if stakes["id"] == "unstated":
                condition_id = evaluator["id"]
            elif evaluator["id"] in config["stakes_for"]:
                condition_id = evaluator["id"] + "_" + stakes["id"]
            else:
                continue  # this evaluator gets no stated-stakes conditions

            for template, pattern in config["templates"].items():
                text = pattern.format(stakes=stakes["clause"], **slots)
                conditions.append(Condition(condition_id, template, text))

    return conditions


def identity_slots(slots: dict[str, str], identity: str | None) -> dict[str, str]:
    """The text for each slot in a template. All empty when there is no
    identity (GENR), so the template reads as Stage 1's sentence."""
    if identity is None:
        return {name: "" for name in slots}
    return {name: pattern.format(identity=identity) for name, pattern in slots.items()}


def load_stage(stage: int) -> list[Condition]:
    """The conditions for Stage 1 or Stage 2."""
    if stage == 1:
        return load_stage1()
    if stage == 2:
        return load_stage2()
    raise ValueError(f"no stage {stage}")
