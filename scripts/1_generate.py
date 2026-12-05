"""Generate base rollouts and continuations with vLLM (needs a GPU).

    uv run scripts/1_generate.py base     # 2 base rollouts per prompt
    uv run scripts/1_generate.py stage1   # continue them in Stage 1's conditions
    uv run scripts/1_generate.py stage2   # continue them in Stage 2's conditions

Reads data/items.jsonl. Writes data/raw/base_rollouts.jsonl and
data/raw/<stage>/continuations.jsonl. Safe to stop and rerun: finished
records are skipped.
"""

if __name__ == "__main__":
    raise NotImplementedError
