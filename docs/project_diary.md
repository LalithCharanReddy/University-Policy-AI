# UNIVERSITY POLICY AI – PROJECT DIARY

**Student:** B. Lalith Charan Reddy  
**Register Number:** 24WU0102174  
**Project Code:** U02  
**Project Title:** University Policy Answers That Cite Evidence or Abstain  
**Date:** 20 December 2026

## ENTRY 1 – INITIAL IMPLEMENTATION

### Work Completed

I started by setting up the project directory and organising the required files. I then prepared a small synthetic dataset containing university policies and began implementing the main components of the system.

The following tasks were completed:

1. Created the project directory and organised the files into appropriate folders.
2. Prepared a synthetic university policy dataset in JSON format.
3. Implemented a TF-IDF-based retrieval system using cosine similarity.
4. Developed the always-answer baseline.
5. Implemented the threshold-only approach.
6. Selected a retrieval threshold using the development questions.
7. Developed a rule-based lexical support checker.
8. Combined the retrieval threshold and support checker to implement Approach C.
9. Recorded the initial experiment results.

### Development Configuration

- Programming Language: Python 3.14.2
- Retrieval Method: TF-IDF
- Similarity Measure: Cosine Similarity
- Selected Development Threshold: 0.4837
- Support Checker: Rule-based lexical coverage

### Initial Observations

During the initial testing, I noticed that the threshold-only approach could sometimes retrieve a policy with a sufficiently high similarity score even when it did not contain the required information.

For example, the question about hostel attendance percentage received a similarity score of 0.5069 and passed the selected threshold. However, the retrieved Hostel Policy did not contain the requested attendance information.

After implementing the additional support checker, the system detected insufficient matching evidence and abstained from answering.

### Issues Faced

During implementation, I faced some initial difficulties while creating files and saving them in the correct project folders. I also observed that some relevant questions received similarity scores below the selected threshold. The current support checker is based on word matching, so it requires further improvement to handle different question patterns.

### Progress Status

The three initial approaches have been implemented and tested using selected questions from the synthetic dataset. The README file, architecture documentation and initial experiment records have also been prepared.

## ENTRY 2 – FURTHER TESTING OF APPROACH C

### Work Completed

After completing the initial implementation, I focused on testing Approach C with different types of questions. I created a separate Python file to test the support checker and ran the main program with supported, unsupported and ambiguous questions.

The following tests were performed.

### Test 1 – Supported Attendance Question

**Question:** What percentage attendance must students maintain in each course?

**Retrieved Policy:** Attendance Policy (P001)  
**Similarity Score:** 0.6199  
**Support Coverage:** 1.0  
**Decision:** ANSWER

**Observation:**

The system successfully retrieved the Attendance Policy. The similarity score was above the selected threshold, and the support checker identified sufficient matching evidence. The system returned the answer along with the policy ID as evidence.

### Test 2 – Unsupported Hostel Attendance Question

**Question:** What is the hostel attendance percentage?

**Retrieved Policy:** Hostel Policy (P006)  
**Similarity Score:** 0.5069  
**Support Coverage:** 0.3333  
**Decision:** ABSTAIN

**Observation:**

Although the retrieval score was above the selected threshold, the retrieved policy did not contain sufficient information to answer the question. The support checker detected this and prevented the system from providing an unsupported answer.

### Test 3 – Ambiguous Question

**Question:** What are the university rules?

**Retrieved Policy:** Hostel Policy (P006)  
**Similarity Score:** 0.2537  
**Selected Threshold:** 0.4837  
**Decision:** ABSTAIN

**Observation:**

The question was too general to identify a specific policy. The similarity score was below the selected threshold, so the system abstained instead of providing an answer based on an uncertain retrieval result.

### Test 4 – Question with Negative Wording

**Question:** Is attendance below 75 percent allowed?

**Support Checker Result:** False  
**Coverage:** 0.0

**Observation:**

The support checker rejected this question because of its conservative negative-word rule. However, the Attendance Policy states that students must maintain at least 75 percent attendance. This showed that the current checker has difficulty handling negative wording and understanding the actual meaning of policy statements.

### Overall Observations

The testing helped me understand that a high retrieval score alone does not guarantee that the retrieved policy contains sufficient evidence to answer a question.

The additional support-checking stage provides another level of verification before an answer is returned. At the same time, the current implementation has limitations because it mainly depends on lexical matching rather than understanding the full meaning of the question and policy.

### Current Progress

Approach C has been tested with supported, unsupported and ambiguous questions. The outputs and observations have been recorded in the experiment documentation. Further improvements and more extensive testing are still required.

### Planned Next Steps

1. Review the existing synthetic dataset and question labels.
2. Expand the development and held-out test datasets.
3. Evaluate all three approaches using the same test questions.
4. Improve the evidence-support checking mechanism.
5. Define and calculate the required evaluation metrics.
6. Record the remaining limitations and prepare the final project submission.

**Note:** The observations and results recorded in this diary are based on preliminary experiments using a small synthetic dataset. Further evaluation will be carried out before drawing final conclusions.

## ENTRY 3 – SOURCE AUDIT AND CORRECTION (22 DECEMBER 2026)

### Work Completed

I reviewed the submitted source archive against the mentor's execution feedback. I reran the threshold-selection program and confirmed that the eight-question development set reproduces a threshold of approximately 0.4837 and a development balanced accuracy of 0.875. These values are development results only and are not final test performance.

The source audit confirmed that the support checker does not contain a negative-word rejection rule. The actual attendance question, "Is attendance below 75 percent allowed?", is accepted by the current checker with lexical coverage 0.60. The supported attendance question has coverage 0.75, not 1.0. The earlier diary and report entries that state otherwise are retained as historical records and are corrected by this entry.

I added a separate annotated diagnostic case file with case IDs, answerability labels, gold policy IDs, verbatim evidence spans for answerable cases, expected answer content, and specific abstention reasons for unanswerable cases. The evaluator validates that every answerable evidence span occurs in its gold policy text.

I added a non-interactive evaluator that runs Approaches A, B and C on the same diagnostic cases and saves per-case decisions, retrieved policy IDs, similarity scores, threshold, support coverage, returned answers, evidence IDs and metric calculations. The output also records the Python version and SHA-256 hashes of core source files.

I added standard-library automated tests and verified that the command `python -m unittest discover -s tests -v` discovers and passes seven tests in the current audit environment (Python 3.13.5). The student's Python 3.14.2 Windows environment still needs a separate rerun. This corrects the earlier test-discovery gap; the older pytest-style test file is retained.

### Actual Source Behaviour and Corrections

The current support checker is a lexical heuristic. It removes a fixed stopword list, performs simple plural-ending removal and accepts coverage at or above a cutoff selected from development data, with an additional percentage-presence check. The new selection script selected 0.5 and obtained 1.0 balanced accuracy on the eight-question development sample; this small-sample result is likely optimistic and is not evidence of generalisation. The checker does not understand negation or semantic entailment. The architecture documentation now describes this implementation accurately and distinguishes the operational checker from human evaluation.

The threshold-only interactive program was also made safe when retrieval returns no document, including when a threshold of zero is used.

### Evaluation Status

The new ten-case evaluation set is a small diagnostic set, not a final held-out benchmark and not a basis for tuning. The reported automated answer-correctness measure is explicitly labelled a proxy based on annotated evidence-span inclusion; it is not a substitute for human semantic scoring. The evaluation outputs are stored in `results/evaluation_results.json`, with a metric summary in `results/evaluation_summary.md`. On this ten-case diagnostic set, A/B/C answerability decision accuracy was 0.70/0.80/0.60; Approach C had 0 unsupported answers among four unanswerable cases but abstained on four of six answerable cases. These values are diagnostic only and are not final research results.

### Next Tasks

1. Review every annotation with the mentor's intended policy interpretation.
2. Select and document the lexical support cutoff using development data only; do not tune on the diagnostic/final test set.
3. Expand and freeze a separate held-out test set before final evaluation.
4. Add a written human evaluation rubric and conduct human scoring separately from the operational checker.
5. Re-run all tests on the student's Python 3.14.2 Windows environment and record the exact Git commit ID.
6. Continue correcting reports and preparing reproducible evaluation evidence.

All results in this entry are preliminary synthetic experiments. No claim of semantic entailment or final research performance is made.

## ENTRY 4 – METRIC DENOMINATOR AND HUMAN RUBRIC CLARIFICATION (22 DECEMBER 2026)

The shared evaluator was reviewed against the Week 1 project plan. The plan defines answer coverage as the share of all queries for which the system provides an answer. The evaluator previously used answerable cases as the denominator for this metric. This was corrected: `answer_coverage` is now answered cases divided by all evaluation cases. A separate `answerable_question_coverage` metric is retained to show the proportion of answerable cases answered. A unit test now checks these denominators.

A separate human evaluation rubric was added at `docs/human_evaluation_rubric.md`. It scores answer correctness, evidence relevance, evidence support and abstention appropriateness independently of the operational lexical checker. Human scores have not yet been collected; no human-evaluation results are claimed.

The evaluator metadata now hashes the core source files, dataset files and selected threshold/cutoff files. The current ten-case set remains diagnostic only. The final 120-question held-out test set in the Week 1 plan has not yet been prepared or frozen, and no final test performance is claimed.

## ENTRY 5 – REGENERATED EVALUATION AFTER DENOMINATOR FIX (22 DECEMBER 2026)

After correcting the answer-coverage denominator, I reran the ten-case diagnostic evaluation and regenerated `results/evaluation_results.json` and `results/evaluation_summary.md`. Overall answer coverage (answered cases / all 10 cases) is A: 9/10 (0.90), B: 6/10 (0.60), and C: 2/10 (0.20). Answerable-question coverage (answered answerable cases / six answerable cases) is A: 6/6 (1.00), B: 5/6 (0.8333), and C: 2/6 (0.3333). Answerability decision accuracy remains A: 7/10 (0.70), B: 8/10 (0.80), and C: 6/10 (0.60). Unsupported-answer rates remain A: 3/4 (0.75), B: 1/4 (0.25), and C: 0/4 (0.00).

The complete automated test command `python -m unittest discover -s tests -v` now discovers and passes 10 tests in the available audit environment (Python 3.13.5). Compilation with `python -m compileall -q .` also completed without errors. This is not yet a verification on the student's Windows/Python 3.14.2 machine.

## ENTRY 6 – 23 DECEMBER REVIEW PACKAGE STATUS (22 DECEMBER 2026)

Prepared a review package containing the corrected source audit, ten diagnostic annotations, shared A/B/C evaluator, separate human evaluation rubric, expanded automated tests, corrected metric denominators, regenerated diagnostic outputs, updated architecture documentation and this cumulative diary. Earlier diary entries have not been removed.

The available audit environment reports 11 passing standard-library tests and successful compilation. All four entry-point programs were launched and exited normally using an immediate exit input where interactive. The evaluation output was regenerated after the answer-coverage denominator correction. The exact environment was Python 3.13.5 on Linux, not the student's Windows/Python 3.14.2 environment; the latter remains a required verification step.

The package deliberately identifies incomplete work: mentor confirmation of annotations, Windows/Python 3.14.2 verification, preparation and freezing of the planned 120-question held-out test set, human scoring, and recording the GitHub commit ID. These are not represented as completed.

## ENTRY 7 – INDEPENDENT PACKAGE RECHECK (22 DECEMBER 2026)

I reopened the prepared submission archive, extracted it into a clean directory and repeated the checks from the extracted copy. The archive passed `unzip -t` with no errors. The selected retrieval threshold remained 0.4837477455842398 and the support-checker cutoff remained 0.5 when the development-only selection scripts were run.

The complete command `python -m unittest discover -s tests -v` discovered and passed 11 tests. The earlier Entry 5 note saying 10 tests reflects the test count at that earlier point; the current package contains 11 discoverable tests. `python -m compileall -q .` completed successfully. The three interactive approach programs were each started with `exit` supplied as input and exited normally; `check_development.py`, `select_support_cutoff.py` and `evaluate_all.py` also completed successfully.

The evaluator was regenerated from the extracted package. It processed all ten diagnostic cases for A, B and C. The verified metrics were decision accuracy A 7/10, B 8/10, C 6/10; overall answer coverage A 9/10, B 6/10, C 2/10; and unsupported-answer rate A 3/4, B 1/4, C 0/4. These remain diagnostic values, not held-out test results. The runtime was Python 3.13.5 on Linux; Windows with Python 3.14.2 remains to be checked by the student.

This recheck verifies the archive structure, standard-library tests, compilation and documented script execution in the available environment. It does not verify the student's local Windows environment, the live GitHub repository state, mentor acceptance of annotations, or the planned 120-question held-out evaluation.

## ENTRY 8 – WINDOWS VERIFICATION (23 DECEMBER 2026)

I verified the updated project on my Windows laptop using Python 3.14.2. The verification was performed from the extracted submission package on 23 December 2026.

The following commands were run:

1. `python --version` – confirmed Python 3.14.2.
2. `python -m unittest discover -s tests -v` – all 11 automated tests passed.
3. `python -m compileall -q .` – completed without syntax errors.
4. `python evaluate_all.py` – evaluated all ten diagnostic cases using Approaches A, B and C and regenerated `results/evaluation_results.json`.
5. `python select_support_cutoff.py` – selected the support coverage cutoff of 0.5000 using the development questions; the reported development balanced accuracy was 1.0000.
6. `python check_development.py` – completed and displayed the development diagnostics.
7. `python main.py` – Approach A launched and returned the Attendance Policy (P001) for the supported attendance question.
8. `python threshold_baseline.py` – Approach B launched and returned the Attendance Policy (P001) for the supported attendance question.
9. `python approach_c_baseline.py` – Approach C launched and returned the Attendance Policy (P001) for the supported attendance question.

The selected retrieval threshold displayed by the evaluation was approximately 0.483748. The interactive supported attendance example retrieved P001 and returned the policy statement that students must maintain at least 75 percent attendance in each course. The support checker reported coverage 0.5 for this interactive example and returned ANSWER.

The evaluator processed ten diagnostic cases. The recorded diagnostic decision accuracy was A: 0.70, B: 0.80 and C: 0.60. Overall answer coverage was A: 0.90, B: 0.60 and C: 0.20. Unsupported-answer rates were A: 0.75, B: 0.25 and C: 0.00. These are diagnostic results from the current ten-case set, not final held-out test performance. The development balanced accuracy and selected cutoffs are also development-only results.

Screenshots of the Windows verification outputs were saved separately in the `U02_Windows_Verification_23Dec2026` evidence folder. The checks above confirm local execution on Windows/Python 3.14.2; they do not establish that the updated package has been pushed to GitHub or that the mentor has accepted the annotations. The planned held-out evaluation and human scoring remain outstanding.
