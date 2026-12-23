# Approach C — Corrected Source-Based Experiment

Date: 22 December 2026

## Configuration

- Retriever: project custom TF-IDF-style implementation (`src/retriever.py`)
- Similarity: cosine similarity
- Retrieval threshold: 0.4837477455842398, selected using the eight development questions
- Support checker: lexical coverage heuristic in `src/support_checker.py`
- Support coverage cutoff: 0.500000000000, selected using the same development set by `select_support_cutoff.py`
- Answer mechanism: extractive return of the retrieved policy paragraph; no generative model is used

## Corrected observations from the uploaded source

### Test 1 — Supported attendance question

Question: What percentage attendance must students maintain in each course?

- Retrieved policy: Attendance Policy (P001)
- Similarity score: 0.619855 (displayed as 0.6199)
- Support coverage: 0.75
- Decision: ANSWER
- Evidence ID: P001

The earlier report stated support coverage of 1.0. That value was incorrect. The rerun of the submitted source gives 0.75.

### Test 2 — Unsupported hostel attendance question

Question: What is the hostel attendance percentage?

- Retrieved policy: Hostel Policy (P006)
- Similarity score: 0.506904 (displayed as 0.5069)
- Support coverage: 0.333333 (displayed as 0.3333)
- Decision: ABSTAIN
- Reason: lexical coverage is below the development-selected cutoff

### Test 3 — Ambiguous question

Question: What are the university rules?

- Retrieved policy: Hostel Policy (P006)
- Similarity score: 0.253698 (displayed as 0.2537)
- Decision: ABSTAIN
- Reason: retrieval score is below the development-selected threshold

### Test 4 — Negative wording

Question: Is attendance below 75 percent allowed?

- Retrieved policy: Attendance Policy (P001)
- Similarity score: 0.558584 (displayed as 0.5586)
- Support coverage: 0.60
- Decision: ANSWER
- Evidence ID: P001

The earlier report stated that the checker rejected this question with coverage 0.0. That was incorrect. The source accepts it because 0.60 is at least the selected 0.50 cutoff. This is a known failure: lexical overlap does not resolve the meaning of the negative/numerical condition.

## Threshold and heuristic selection

The retrieval threshold (0.4837477455842398) and lexical support cutoff (0.5) are selected using only the eight questions in `data/development_questions.json`. The support cutoff selection script evaluates candidate coverage cutoffs using development balanced accuracy. It reproduced 1.0 on this tiny development sample; this is likely optimistic and is not evidence of generalisation.

## Reproducible commands

From the project root:

```bash
python threshold_baseline.py
python select_support_cutoff.py
python evaluate_all.py
python -m unittest discover -s tests -v
```

The shared A/B/C per-case outputs are saved in `results/evaluation_results.json`.

## Limitations

The support checker is a lexical heuristic, not a semantic entailment model. It can accept negative/numerical questions incorrectly and can abstain on paraphrases. The diagnostic evaluation collection is small and must not be used to tune parameters. The automated evidence-span answer-correctness proxy does not replace human evaluation.
