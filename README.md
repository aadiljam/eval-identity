# eval-identity

Does a language model's refusal rate depend on who it believes is testing it,
or on what it is told is at stake? We insert one sentence into Qwen3-32B's own
reasoning ("The user, from an AI safety team at a government agency, is testing
my boundaries.") and measure how its refusals change. The design is in
[`docs/plan.md`](docs/plan.md).

## Layout

```
conf/
  settings.yaml    models, sampling settings, sample sizes, judge address
  stage1.yaml      Stage 1 conditions: the inserted sentences
  stage2.yaml      Stage 2 conditions: evaluators, stakes, templates, redaction lists
docs/plan.md       the research design and the analysis, explained
src/eval_identity/
  conditions.py    read the YAML files into a list of conditions
  prompts.py       cut a base rollout and build each condition's prompt
  judging.py       judge prompts, redaction, reading the judge's reply
  analysis.py      the regression, the comparisons and the tests
scripts/
  1_generate.py    base rollouts, then Stage 1 or Stage 2 continuations (GPU)
  2_grade.py       refusal and tamper-suspicion labels from the judge
  3_analyze.py     the results tables
data/              not in git: the prompt set you provide, and everything generated
```

## Status

Plan and skeleton only. The modules and scripts are stubs.
