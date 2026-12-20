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
|
|-- src/
|   |-- retriever.py
|   |-- support_checker.py
|
|-- tests/
|   |-- test_support_checker.py
|
|-- results/
|   |-- initial_test_results.md
|   |-- threshold_experiment.md
|   |-- approach_c_experiment.md
|   |-- selected_threshold.txt
|
|-- docs/
|   |-- architecture.md
|   |-- project_diary.md
|
|-- main.py
|-- threshold_baseline.py
|-- approach_c_baseline.py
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

### 7. Initial Experimental Observations

The initial dataset contains eight synthetic university policy documents.

The always-answer baseline retrieved and returned policy content for the example questions without applying an abstention decision.

The threshold-only approach selected a threshold of 0.4837 using eight synthetic development questions.

The reported development balanced accuracy was 0.875 (87.5%). This is a development-set result because the same dataset was used for threshold selection. It should not be treated as independent test performance.

One unsupported question about hostel attendance received a similarity score of 0.5069 and passed the threshold-only decision.

However, the support-checking approach identified insufficient matching evidence and abstained on that question.

These observations are based on preliminary synthetic experiments and should not be interpreted as final performance results.

### 8. Current Limitations

- The dataset is small and synthetic.
- TF-IDF-style retrieval mainly depends on lexical similarity.
- The support checker uses simple lexical coverage rules.
- The support checker does not establish full semantic entailment between a question, answer and its evidence.
- Negative wording and changes in question meaning can cause incorrect support decisions.
- Ambiguous questions need more careful handling.
- A separate held-out test evaluation is still required.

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

Initial experiments show that adding a support checker can help identify some unsupported questions that pass the retrieval threshold.

Further evaluation, documentation and improvements are in progress.
