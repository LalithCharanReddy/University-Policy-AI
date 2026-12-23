# 23 December Mentor Review — Submission Status

Date prepared: 22 December 2026

## Included in this package

- Corrected source-based observations for the attendance coverage and negative-wording discrepancies.
- Ten annotated synthetic diagnostic cases with gold policy IDs, verbatim evidence spans, expected answer content, answerability labels and abstention/clarification reasons.
- One non-interactive evaluator that runs Approaches A, B and C on the same cases and records per-case outputs, metric numerators/denominators, runtime metadata and SHA-256 hashes.
- Separate operational-checker documentation and a human evaluation rubric.
- Tests for supported questions, unsupported lexical near-matches, ambiguity, paraphrases, negation, numerical/percentage conditions and zero-overlap retrieval.
- Zero-retrieval protection for the threshold-only baseline, including a zero threshold.
- Updated experiment summary, architecture documentation and cumulative diary entries. Earlier diary entries have been retained.

## Verification completed in the available audit environment

- `python -m unittest discover -s tests -v`: 11 tests passed.
- `python -m compileall -q .`: completed without compilation errors.
- `python evaluate_all.py`: completed and saved `results/evaluation_results.json`.
- `main.py`, `threshold_baseline.py`, `approach_c_baseline.py` and `check_development.py`: each launched and exited normally when supplied `exit` where interactive input was requested.
- Audit runtime: Python 3.13.5 on Linux. This does not substitute for a run on the student's Windows/Python 3.14.2 environment.

## Current diagnostic results (not final test results)

| Metric | A | B | C |
|---|---:|---:|---:|
| Answerability decision accuracy | 7/10 | 8/10 | 6/10 |
| Overall answer coverage | 9/10 | 6/10 | 2/10 |
| Answerable-question coverage | 6/6 | 5/6 | 2/6 |
| Unsupported-answer rate | 3/4 | 1/4 | 0/4 |

The ten-case collection is diagnostic only. It is not the planned 120-question frozen held-out test set. The answer-correctness value in the evaluator is a span-inclusion proxy, not a human semantic score. No human-evaluation results are claimed.

## Remaining work and target dates

1. Run tests and evaluation on Windows with Python 3.14.2 and append the exact outputs to the diary — target: 23 December 2026.
2. Review and confirm the ten annotations with the mentor; record any changes — target: 27 December 2026.
3. Prepare the planned separate 60-question development and 120-question held-out test collections, keep paraphrase families within one split, and freeze the test set before final evaluation — target: 15 January 2027 evidence freeze.
4. Conduct and document human scoring using `docs/human_evaluation_rubric.md` — target: 15 January 2027 evidence freeze.
5. Push the corrected files to GitHub and record the exact commit ID in the diary — target: 23 December 2026.

The current prototype still uses eight synthetic policy documents, a custom lexical TF-IDF-style retriever and extractive paragraph return. It has no generative LLM. The package does not claim production readiness or final research performance.
