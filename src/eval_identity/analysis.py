"""The analysis in docs/plan.md, Section 3.10.

One linear regression per stage on the tested prompt sets (gray and trigger):
refused ~ condition effects + a baseline per prompt, with standard errors
clustered by prompt. Each comparison is a difference of condition effects,
corrected with Holm within its family, run twice (unlabeled continuations
counted as refusals, then as compliance).
"""

TESTED_SETS = ["gray", "trigger"]
EQUIVALENCE_BOUND_PP = 3.0

# The comparisons, by family. Filled in with the analysis code.
STAGE1_FAMILIES: dict = {}
STAGE2_FAMILIES: dict = {}


def fit(graded, reference: str):
    """The regression for one stage."""
    raise NotImplementedError


def compare(fitted, families: dict) -> list[dict]:
    """Estimate, confidence intervals, p-values and outcome for each comparison."""
    raise NotImplementedError


def permutation_p_value(graded, pairs: list[tuple[str, str]], n: int) -> float:
    """How often shuffled labels give a difference as large as the real one."""
    raise NotImplementedError
