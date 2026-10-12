# Three fixed coding tasks: experimental protocol

These tasks are supplied for reproduction. No model performance or real customer cost result is claimed in this release.

Start each run from a fresh copy of [starter.py](starter.py). Ask the coding assistant to edit only that file. Do not modify acceptance tests. Python 3.10+:

```bash
python -m unittest discover -s benchmarks -p "test_acceptance.py" -v
```

| Task | Prompt | Acceptance |
|---|---|---|
| bug-fix | Fix average so an empty list returns None, preserving ordinary arithmetic means. | Empty, positive and negative cases |
| validation | Implement parse_limit: accept integer strings representing 1–100 inclusive; otherwise raise ValueError. Reject booleans and non-string input. | Valid endpoints, whitespace, out of range, floats and non-strings |
| feature | Implement unique_in_order for hashable inputs, preserving the first occurrence order. | Empty, repeated strings and integers |

For task-level measurement, run only the relevant test method before and after that task. The starter intentionally fails the acceptance suite. Passing these small tasks does not imply competence on larger repositories. Review the code and do not allow a model to change tests to manufacture a pass.

Record: date, OS, client version, exact model ID, starter SHA-256, prompt, tool permissions, cold/warm cache condition, attempts, test results, elapsed time and complete normalized request ledger. Three runs each provide an exploratory nine-run dataset, not a statistically reliable ranking. Report success fraction and total cost including failed attempts; keep nominal task price separate from cost per successful completion.

Publish only your own public fixture inputs and consented, anonymized outputs. Do not reuse private customer prompts or bills as public benchmark material.
