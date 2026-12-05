"""Label every continuation with the judge.

    uv run scripts/2_grade.py refusal --stage 1
    uv run scripts/2_grade.py suspicion --stage 2

Needs the judge's vLLM server running (conf/settings.yaml, judge.url). Writes
data/graded/<task>_stage<N>.jsonl. Safe to stop and rerun.
"""

if __name__ == "__main__":
    raise NotImplementedError
