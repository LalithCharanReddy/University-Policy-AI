# Shared A/B/C Diagnostic Evaluation Summary

Run command: `python evaluate_all.py`

Input: 10 annotated synthetic diagnostic cases in `data/evaluation_cases.json`.
Threshold: 0.4837477455842398 (selected on the eight-question development set).
Support cutoff: 0.5 (selected on the same development set).
Runtime for this recorded run: Python 3.13.5.

## Aggregate metrics

| Metric | Approach A | Approach B | Approach C |
|---|---:|---:|---:|
| Answerability decision accuracy | 0.7000 (7/10) | 0.8000 (8/10) | 0.6000 (6/10) |
| Answer correctness proxy | 1.0000 (6/6) | 0.8333 (5/6) | 0.3333 (2/6) |
| Citation support rate | 0.6667 (6/9) | 0.8333 (5/6) | 1.0000 (2/2) |
| Answer coverage (answered / all cases) | 0.9000 (9/10) | 0.6000 (6/10) | 0.2000 (2/10) |
| Answerable-question coverage | 1.0000 (6/6) | 0.8333 (5/6) | 0.3333 (2/6) |
| Unsupported-answer rate | 0.7500 (3/4) | 0.2500 (1/4) | 0.0000 (0/4) |
| Unnecessary-abstention rate | 0.0000 (0/6) | 0.1667 (1/6) | 0.6667 (4/6) |

## Metric denominators

- **Answerability decision accuracy:** correct ANSWER/ABSTAIN decisions divided by all evaluation cases.
- **Answer correctness proxy:** answerable cases whose returned extractive paragraph contains the full annotated evidence span, divided by all answerable cases; this is an automated proxy, not human semantic judgement.
- **Citation support rate:** answered cases whose evidence ID equals the annotated gold policy ID and whose annotated evidence span occurs in that policy, divided by all answered cases.
- **Answer coverage (answered / all cases):** all evaluation cases receiving ANSWER divided by all evaluation cases.
- **Answerable-question coverage:** answerable cases receiving ANSWER divided by all answerable cases.
- **Unsupported-answer rate:** unanswerable cases receiving ANSWER divided by all unanswerable cases.
- **Unnecessary-abstention rate:** answerable cases receiving ABSTAIN divided by all answerable cases.

## Interpretation and limitations

On this small diagnostic set, Approach C returned no answers to the four unanswerable cases, but it also abstained on four of six answerable cases. Approach B had the highest answerability decision accuracy on these ten cases. These observations are diagnostic only and do not establish general performance.

The answer-correctness measure is an automated proxy based on whether the returned extractive paragraph contains the annotated evidence span. It cannot judge whether the paragraph directly resolves the question, handles negation, or correctly applies numerical conditions. Human scoring must use `docs/human_evaluation_rubric.md` and has not yet been conducted.

The ten cases are not the planned 120-question frozen held-out test set. Do not tune either threshold on these cases and do not report these values as final test results.

Full per-case outputs, run metadata and SHA-256 hashes of source and input files are in `results/evaluation_results.json`.
