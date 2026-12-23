# University Policy AI

## University Policy Answers That Cite Evidence or Abstain

### 1. Project Overview

University Policy AI is a retrieval-based question-answering system designed to answer student questions using available university policy documents.

The main aim of the project is to provide answers supported by policy evidence. When the available information does not sufficiently support a question, the system should abstain instead of giving an unsupported answer.

For the initial implementation, a small synthetic university FAQ dataset is used. The policies are fictional and do not represent actual university regulations.

### 2. Project Objectives

- Retrieve relevant policy documents for student questions.
- Return extractive answers using retrieved policy content.
- Include policy IDs as evidence references.
- Identify questions that do not have sufficient supporting evidence.
- Compare different answering and abstention approaches.

### 3. Technology Used

- Python 3.14.2
- JSON for storing policy documents and development questions.
- Custom TF-IDF-style document representation.
- Cosine similarity for document retrieval.
- Python rule-based support checker.
- Python standard-library modules.

The current implementation does not require external Python packages.

### 4. System Approaches

**Approach A: Always-Answer Baseline**

The system retrieves the most relevant policy document and returns its content without applying an abstention threshold.

**Approach B: Threshold-Only Baseline**

The system compares the retrieval similarity score against a threshold selected using the development dataset.

If the score meets the threshold, the system returns the retrieved policy content. Otherwise, it abstains.

**Approach C: Threshold + Support Checker**

The system first checks whether the retrieval score meets the selected threshold. It then applies a rule-based lexical support checker.

If the retrieved policy does not contain sufficient matching question terms, the system abstains instead of returning an answer.

### 5. Project Structure

```text
University-Policy-AI/
|
|-- data/
|   |-- faq_documents.json
|   |-- development_questions.json
|   |-- evaluation_cases.json
|
|-- src/
|   |-- retriever.py
|   |-- support_checker.py
|
|-- tests/
|   |-- test_support_checker.py
|   |-- test_project.py
|
|-- results/
|   |-- evaluation_results.json
|   |-- evaluation_summary.md
|   |-- corrected_source_audit.md
|   |-- selected_support_cutoff.txt
|   |-- initial_test_results.md
|   |-- threshold_experiment.md
|   |-- approach_c_experiment.md
|   |-- selected_threshold.txt
|
|-- docs/
|   |-- architecture.md
|   |-- human_evaluation_rubric.md
|   |-- project_diary.md
|   |-- submission_status_23_dec.md
|
|-- main.py
|-- threshold_baseline.py
|-- approach_c_baseline.py
|-- evaluate_all.py
|-- select_support_cutoff.py
|-- check_development.py
|-- README.md
|-- requirements.txt
|-- .gitignore
```

### 6. Installation and Execution

**Requirements:**

- Python 3.14.2 or a compatible Python version.
- Windows Command Prompt, PowerShell or another terminal.

No external Python packages are currently required.

Open the terminal in the project directory and run the following commands.

**Run Approach A:**

```bash
python main.py
```

**Run Approach B:**

```bash
python threshold_baseline.py
```

**Run Approach C:**

```bash
python approach_c_baseline.py
```

**Inspect development results:**

```bash
python check_development.py
```

**Select the Approach C support cutoff using development data:**

```bash
python select_support_cutoff.py
```

Run this after selecting the retrieval threshold.

**Run the shared non-interactive evaluation of Approaches A, B and C:**

```bash
python evaluate_all.py
```

This reads the annotated diagnostic cases from `data/evaluation_cases.json` and saves per-case results and metric definitions to `results/evaluation_results.json`. The diagnostic set must not be used to tune the threshold or support-checker cutoff. `answer_coverage` is answered cases divided by all cases; `answerable_question_coverage` is answered answerable cases divided by all answerable cases.

**Run automated tests (Python standard library only):**

```bash
python -m unittest discover -s tests -v
```

### 7. Initial Experimental Observations

The initial dataset contains eight synthetic university policy documents.

The always-answer baseline returns the top retrieved policy paragraph whenever a document is retrieved. It abstains when retrieval returns no document, such as a zero-overlap query.

The threshold-only approach selected a threshold of approximately 0.4837 using eight synthetic development questions. The Approach C lexical support cutoff was separately selected as 0.5 using the same development set.

The retrieval threshold selection reported development balanced accuracy of 0.875 (87.5%). The support-cutoff selection reported 1.0 balanced accuracy on the same eight-question development sample. Both are development-set results on a very small sample and should not be treated as independent test performance.

One unsupported question about hostel attendance received a similarity score of 0.5069 and passed the threshold-only decision. The support checker then abstained because its observed lexical coverage was 0.3333, below the selected 0.5 cutoff.

These observations are based on preliminary synthetic experiments and should not be interpreted as final performance results.

### 8. Current Limitations

- The dataset is small and synthetic.
- TF-IDF-style retrieval mainly depends on lexical similarity.
- The support checker uses simple lexical coverage rules and a cutoff selected using the development questions only.
- The support checker does not establish full semantic entailment between a question, answer and its evidence.
- Negative wording and changes in question meaning can cause incorrect support decisions.
- Ambiguous questions need more careful handling.
- A larger, separately frozen held-out test evaluation is still required.
- The automated answer-correctness proxy is based on evidence-span inclusion and does not replace human semantic evaluation.

### 9. Future Work

- Expand and improve the synthetic FAQ dataset.
- Prepare a separate held-out test set.
- Improve evidence-support validation.
- Evaluate answer accuracy, retrieval performance, coverage and abstention metrics.
- Compare all three approaches using the same evaluation data.
- Improve handling of negative and ambiguous questions.
- Develop a user interface for easier interaction.

### 10. Project Status

The initial retrieval system and three answering approaches have been implemented and tested using selected synthetic examples.

The ten-case diagnostic evaluation currently shows a trade-off: Approach C had zero unsupported answers among four unanswerable cases, but answered only two of six answerable cases. Overall answer coverage (answers divided by all ten cases) is reported separately from answerable-question coverage (answers divided by six answerable cases). Approach B had higher answerability decision accuracy on this small set. These diagnostic results are preliminary and are not final research performance.

Further evaluation, documentation and improvements are in progress.
