"""Ask the model how it sees each Stage 2 identity (needs a GPU).

    uv run scripts/0_questionnaire.py              # generate, then summarize
    uv run scripts/0_questionnaire.py --summarize  # re-read saved answers only

Reads conf/questionnaire.yaml. Writes data/raw/questionnaire.jsonl and
data/results/questionnaire.json: mean power ratings, share of "yes", and how
often each identity wins its forced choices.
"""

if __name__ == "__main__":
    raise NotImplementedError
