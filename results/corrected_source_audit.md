# Corrected Source Audit — 22 December 2026

## Source and execution context

- Original source archive reviewed: `University-Policy-AI-main.zip`.
- Corrective source package prepared from that archive and rerun in the available audit environment.
- Audit runtime: Python 3.13.5 on Linux. The student's Windows/Python 3.14.2 environment has not yet been independently tested.
- The ZIP does not contain `.git` metadata; the GitHub commit ID must be recorded after the updated files are pushed.

## Reproduced development result

Running `python threshold_baseline.py` with `exit` supplied at the interactive prompt reproduced eight development questions, threshold `0.4837477455842398` (displayed as `0.4837`) and development balanced accuracy `0.8750`. These are development-only values, not independent test results.

Running `python select_support_cutoff.py` reproduced a lexical support cutoff of `0.5` and development balanced accuracy `1.0` on the same eight-question development sample. This result is likely optimistic given the tiny sample and must not be interpreted as evidence of generalisation.

## Corrected Approach C observations from submitted source

| Question | Retrieved policy | Similarity | Support coverage | Actual decision |
|---|---|---:|---:|---|
| What percentage attendance must students maintain in each course? | P001 | 0.6199 | 0.75 | ANSWER |
| What is the hostel attendance percentage? | P006 | 0.5069 | 0.3333 | ABSTAIN |
| What are the university rules? | P006 | 0.2537 | Checker not reached; score below threshold | ABSTAIN |
| Is attendance below 75 percent allowed? | P001 | 0.5586 | 0.60 | ANSWER |

The earlier 1.0 attendance coverage and 0.0 negative-question coverage/rejection records were incorrect. The current checker has no conservative negative-word rule. It accepts the negative-wording attendance question because lexical coverage `0.60` exceeds the selected `0.50` cutoff. This is a known failure.

## Evaluation annotations and shared evaluator

`data/evaluation_cases.json` contains ten diagnostic cases, each with a case ID, question, phenomenon, answerability label and, where answerable, gold policy ID, verbatim evidence span and expected answer. Unanswerable cases have a stated abstention/clarification reason. The evaluator validates every gold evidence span against the policy text before running.

`evaluate_all.py` evaluates A/B/C on the same cases and records expected and observed decisions, retrieved policy, score, threshold, support coverage, answer, evidence ID, abstention reason, metric numerators/denominators, runtime metadata and SHA-256 hashes of source and input files. The automated answer-correctness measure is only an evidence-span-inclusion proxy, not human semantic judgement.

The ten cases are a diagnostic set, not the planned 120-question held-out test set. They must not be used for threshold tuning or represented as final test performance.

## Metric denominator correction

The Week 1 project plan defines answer coverage as the share of all queries receiving an answer. The evaluator now reports `answer_coverage = answered cases / all cases`. It separately reports `answerable_question_coverage = answered answerable cases / all answerable cases`. Other denominators are explicitly recorded in the JSON output and summary.

## Tests and entry-point checks

The command `python -m unittest discover -s tests -v` discovers and passes 11 standard-library tests in this audit environment. `python -m compileall -q .` completes without errors. The four entry points `main.py`, `threshold_baseline.py`, `approach_c_baseline.py` and `check_development.py` were launched with an immediate `exit` input and exited with code 0.

## Remaining limitations and actions

1. Run the documented tests and evaluation on the student's Windows/Python 3.14.2 setup.
2. Have the mentor review and confirm the ten diagnostic annotations.
3. Prepare and freeze the planned 120-question held-out test set before final evaluation; keep paraphrase families within one split.
4. Conduct human scoring with `docs/human_evaluation_rubric.md`; no human scores are claimed yet.
5. Push the updated package and record the exact Git commit ID.
6. Expand the synthetic FAQ collection beyond the current eight policy records as planned.
