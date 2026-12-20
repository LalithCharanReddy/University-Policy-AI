

\# Initial Experiment Results



\## Project

University Policy Answers That Cite Evidence or Abstain



\## Experiment

Always-Answer Baseline



\## Dataset

8 synthetic university policy documents.



\## Test Observations



\### Test 1: Supported Question

Question: What is the minimum attendance required?



Retrieved Policy: Attendance Policy (P001)

Similarity Score: 0.4327



Observation:

The system retrieved the relevant attendance policy and

returned the 75 percent attendance requirement.



\### Test 2: Unsupported Lexical Near-Match

Question: What is the minimum attendance required for hostel residents?



Retrieved Policy: Hostel Policy (P006)

Similarity Score: 0.4669



Observation:

The retrieved policy does not provide an attendance

requirement for hostel residents. However, the baseline

still returned the hostel policy content.



\### Test 3: Ambiguous Question

Question: What are the university rules?



Retrieved Policy: Hostel Policy (P006)

Similarity Score: 0.2537



Observation:

The question is broad and ambiguous. The baseline still

returned a policy without confirming that it was relevant.



\## Initial Conclusion



The always-answer baseline successfully retrieves a

document and returns its content. However, it can return

irrelevant or insufficiently supported answers.



The next implementation stage will introduce a retrieval

threshold and an answer-support checking mechanism to

improve reliability and enable abstention.



