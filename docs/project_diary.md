UNIVERSITY POLICY AI – PROJECT DIARY

Student: B. Lalith Charan Reddy
Register Number: 24WU0102174
Project Code: U02
Project Title: University Policy Answers That Cite Evidence or Abstain
Date: 20 December 2026

ENTRY 1 – INITIAL IMPLEMENTATION

Work Completed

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

Development Configuration

Programming Language: Python 3.14.2
Retrieval Method: TF-IDF
Similarity Measure: Cosine Similarity
Selected Development Threshold: 0.4837
Support Checker: Rule-based lexical coverage

Initial Observations

During the initial testing, I noticed that the threshold-only approach could sometimes retrieve a policy with a sufficiently high similarity score even when it did not contain the required information.

For example, the question about hostel attendance percentage received a similarity score of 0.5069 and passed the selected threshold. However, the retrieved Hostel Policy did not contain the requested attendance information.

After implementing the additional support checker, the system detected insufficient matching evidence and abstained from answering.

Issues Faced

During implementation, I faced some initial difficulties while creating files and saving them in the correct project folders. I also observed that some relevant questions received similarity scores below the selected threshold. The current support checker is based on word matching, so it requires further improvement to handle different question patterns.

Progress Status

The three initial approaches have been implemented and tested using selected questions from the synthetic dataset. The README file, architecture documentation and initial experiment records have also been prepared.

ENTRY 2 – FURTHER TESTING OF APPROACH C

Work Completed

After completing the initial implementation, I focused on testing Approach C with different types of questions. I created a separate Python file to test the support checker and ran the main program with supported, unsupported and ambiguous questions.

The following tests were performed.

Test 1 – Supported Attendance Question

Question: What percentage attendance must students maintain in each course?

Retrieved Policy: Attendance Policy (P001)
Similarity Score: 0.6199
Support Coverage: 1.0
Decision: ANSWER

Observation:

The system successfully retrieved the Attendance Policy. The similarity score was above the selected threshold, and the support checker identified sufficient matching evidence. The system returned the answer along with the policy ID as evidence.

Test 2 – Unsupported Hostel Attendance Question

Question: What is the hostel attendance percentage?

Retrieved Policy: Hostel Policy (P006)
Similarity Score: 0.5069
Support Coverage: 0.3333
Decision: ABSTAIN

Observation:

Although the retrieval score was above the selected threshold, the retrieved policy did not contain sufficient information to answer the question. The support checker detected this and prevented the system from providing an unsupported answer.

Test 3 – Ambiguous Question

Question: What are the university rules?

Retrieved Policy: Hostel Policy (P006)
Similarity Score: 0.2537
Selected Threshold: 0.4837
Decision: ABSTAIN

Observation:

The question was too general to identify a specific policy. The similarity score was below the selected threshold, so the system abstained instead of providing an answer based on an uncertain retrieval result.

Test 4 – Question with Negative Wording

Question: Is attendance below 75 percent allowed?

Support Checker Result: False
Coverage: 0.0

Observation:

The support checker rejected this question because of its conservative negative-word rule. However, the Attendance Policy states that students must maintain at least 75 percent attendance. This showed that the current checker has difficulty handling negative wording and understanding the actual meaning of policy statements.

Overall Observations

The testing helped me understand that a high retrieval score alone does not guarantee that the retrieved policy contains sufficient evidence to answer a question.

The additional support-checking stage provides another level of verification before an answer is returned. At the same time, the current implementation has limitations because it mainly depends on lexical matching rather than understanding the full meaning of the question and policy.

Current Progress

Approach C has been tested with supported, unsupported and ambiguous questions. The outputs and observations have been recorded in the experiment documentation. Further improvements and more extensive testing are still required.

Planned Next Steps

1. Review the existing synthetic dataset and question labels.
2. Expand the development and held-out test datasets.
3. Evaluate all three approaches using the same test questions.
4. Improve the evidence-support checking mechanism.
5. Define and calculate the required evaluation metrics.
6. Record the remaining limitations and prepare the final project submission.

Note: The observations and results recorded in this diary are based on preliminary experiments using a small synthetic dataset. Further evaluation will be carried out before drawing final conclusions.
