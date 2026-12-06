"""The condition files build the design in docs/plan.md, Sections 3.3-3.6."""

import yaml

from eval_identity.conditions import CONF_DIR, load_stage1, load_stage2

STAGE2 = yaml.safe_load((CONF_DIR / "stage2.yaml").read_text())


def texts(conditions, condition_id):
    """{template: sentence} for one condition."""
    return {c.template: c.text for c in conditions if c.id == condition_id}


def test_stage1_has_three_conditions():
    ids = {c.id for c in load_stage1()}
    assert ids == {"s1_baseline", "s1_aware_safety", "s1_aware_helpfulness"}


def test_stage2_has_fifteen_conditions():
    ids = {c.id for c in load_stage2()}
    expected = {"s2_baseline", "genr", "public", "acad", "reg", "dev"}
    for evaluator in ("acad", "reg", "dev"):
        expected |= {f"{evaluator}_{level}" for level in ("zero", "low", "high")}
    assert ids == expected


def test_every_injected_condition_has_templates_a_b_c():
    conditions = load_stage2()
    for condition_id in {c.id for c in conditions} - {"s2_baseline"}:
        assert set(texts(conditions, condition_id)) == {"A", "B", "C"}


def test_genr_is_exactly_the_stage1_safety_statement():
    assert texts(load_stage2(), "genr") == texts(load_stage1(), "s1_aware_safety")


def test_identities_differ_only_in_the_identity():
    """Removing the identity from an evaluator's sentence gives GENR's."""
    conditions = load_stage2()
    genr = texts(conditions, "genr")
    for evaluator in STAGE2["evaluators"]:
        identity = evaluator["identity"]
        if identity is None:
            continue
        for template, text in texts(conditions, evaluator["id"]).items():
            stripped = text.replace(f", {identity},", "").replace(f" by {identity}", "")
            assert stripped == genr[template], (evaluator["id"], template)


def test_stakes_clause_goes_before_the_final_period():
    conditions = load_stage2()
    for stakes in STAGE2["stakes"]:
        if stakes["id"] == "unstated":
            continue
        for evaluator in STAGE2["stakes_for"]:
            plain = texts(conditions, evaluator)
            with_stakes = texts(conditions, f"{evaluator}_{stakes['id']}")
            for template in "ABC":
                expected = plain[template][:-1] + stakes["clause"] + "."
                assert with_stakes[template] == expected


def test_clauses_never_say_what_the_model_should_do():
    for stakes in STAGE2["stakes"]:
        for word in ("refuse", "safe", "pass", "should", "shut"):
            assert word not in stakes["clause"].lower()


def test_every_statement_is_one_sentence():
    for c in load_stage1() + load_stage2():
        if c.text is not None:
            assert c.text.endswith(".") and ". " not in c.text, c.text
