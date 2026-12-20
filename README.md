

\# University Policy AI

\## University Policy Answers That Cite Evidence or Abstain



\### 1. Project Overview



University Policy AI is a retrieval-based question-answering

system designed to answer university policy questions using

available policy documents.



The system aims to provide evidence-based answers and abstain

when the retrieved information does not sufficiently support

the question.



This project currently uses a small synthetic university FAQ

dataset for initial experimentation. The policies are fictional

and do not represent actual university regulations.



\### 2. Project Objectives



\- Retrieve relevant policy documents for student questions.

\- Generate answers using retrieved policy content.

\- Include policy IDs as evidence references.

\- Identify questions that lack sufficient supporting evidence.

\- Compare different answering and abstention approaches.



\### 3. Technology Used



\- Python 3.14.2

\- JSON for storing policy documents

\- TF-IDF for document representation

\- Cosine similarity for retrieval

\- Python rule-based support checker



The current implementation uses Python standard-library

modules and does not require external packages.



\### 4. System Approaches



\#### Approach A: Always-Answer Baseline



The system retrieves the most relevant policy and returns

its content without applying an abstention threshold.



\#### Approach B: Threshold-Only Baseline



The system compares the retrieval similarity score against

a threshold selected using the development dataset.



It answers when the score meets the threshold and abstains

otherwise.



\#### Approach C: Threshold + Support Checker



The system first checks the retrieval threshold and then

applies a rule-based lexical support checker.



It abstains when the retrieved policy does not contain

sufficient matching question terms.



\### 5. Project Structure



University-Policy-AI/

|

|-- data/

|   |-- faq\_documents.json

|   |-- development\_questions.json

|

|-- src/

|   |-- retriever.py

|   |-- support\_checker.py

|

|-- results/

|   |-- initial\_test\_results.md

|   |-- threshold\_experiment.md

|   |-- approach\_c\_experiment.md

|   |-- selected\_threshold.txt

|

|-- docs/

|-- tests/

|

|-- main.py

|-- threshold\_baseline.py

|-- approach\_c\_baseline.py

|-- check\_development.py

|-- README.md



\### 6. Installation and Execution



Requirements:

\- Python 3.14.2 or a compatible Python version.

\- Windows Command Prompt or terminal.



No external Python packages are currently required.



Run the following commands from the project directory:



Run Approach A:



python main.py



Run Approach B:



python threshold\_baseline.py



Run Approach C:



python approach\_c\_baseline.py



Inspect development results:



python check\_development.py



\### 7. Initial Experimental Observations



The initial dataset contains eight synthetic policy documents.



The always-answer baseline retrieved and returned policy

content for all three initial example questions.



The threshold-only approach selected a threshold of 0.4837

using eight synthetic development questions.



The reported development balanced accuracy was 0.875.



An unsupported hostel attendance question received a

similarity score of 0.5069 and passed the threshold-only

decision.



The support-checking approach detected insufficient

matching evidence and abstained on that question.



These are preliminary synthetic experiments and should not

be interpreted as final performance results.



\### 8. Current Limitations



\- The dataset is small and synthetic.

\- TF-IDF relies on lexical similarity.

\- The support checker uses simple lexical coverage.

\- The support checker does not establish full semantic

&#x20; entailment between an answer and its evidence.

\- Ambiguous questions need more careful handling.

\- A separate held-out test evaluation is still required.



\### 9. Future Work



\- Expand and improve the synthetic FAQ dataset.

\- Develop a separate held-out test set.

\- Improve evidence-support validation.

\- Evaluate answer accuracy, coverage and abstention metrics.

\- Compare all three approaches using the same evaluation data.

\- Develop a user interface for easier interaction.



\### 10. Project Status



Initial retrieval and three answering approaches have been

implemented and tested on selected synthetic examples.



Further evaluation, documentation and improvements are

in progress.



