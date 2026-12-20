APPROACH C – THRESHOLD AND SUPPORT CHECKER

Configuration

Retriever: TF-IDF  
Similarity Measure: Cosine Similarity  
Selected Threshold: 0.4837  
Support Checker: Rule-based lexical coverage

TEST 1 – UNSUPPORTED HOSTEL ATTENDANCE QUESTION

Question: What is the hostel attendance percentage?

Retrieved Policy: Hostel Policy (P006)  
Similarity Score: 0.5069  
Support Coverage: 0.3333  
Decision: ABSTAIN

Observation:

The retrieval score was above the selected threshold. However, the retrieved policy did not contain sufficient information to answer the question. The support checker detected insufficient matching evidence and rejected the answer.

Conclusion:

This test shows that a high retrieval score alone is not enough to confirm that a policy supports an answer.

TEST 2 – SUPPORTED ATTENDANCE QUESTION

Question: What percentage attendance must students maintain in each course?

Retrieved Policy: Attendance Policy (P001)  
Similarity Score: 0.6199  
Selected Threshold: 0.4837  
Support Coverage: 1.0  
Decision: ANSWER  
Evidence: P001

Observation:

The system retrieved the correct attendance policy. The retrieval score exceeded the threshold, and the support checker identified sufficient matching evidence.

Conclusion:

The system successfully answered the supported question and returned the relevant policy ID as evidence.

TEST 3 – AMBIGUOUS QUESTION

Question: What are the university rules?

Retrieved Policy: Hostel Policy (P006)  
Similarity Score: 0.2537  
Selected Threshold: 0.4837  
Decision: ABSTAIN

Observation:

The question was too general to identify a specific policy. The retrieval score was below the selected threshold, so the system abstained.

Conclusion:

The threshold helped prevent the system from answering when the retrieved policy was not sufficiently relevant.

TEST 4 – QUESTION WITH NEGATIVE WORDING

Question: Is attendance below 75 percent allowed?

Support Checker Result: False  
Coverage: 0.0

Observation:

The support checker rejected this question because of its conservative negative-word rule. However, the Attendance Policy states that students must maintain at least 75 percent attendance. This indicates that the current checker has limitations when handling negative wording and policy conditions.

OVERALL OBSERVATIONS

The experiments show that retrieval relevance and evidence support are two different checks. The threshold helps identify relevant policies, while the additional support checker checks whether the retrieved policy contains sufficient matching evidence.

The current support checker is based on lexical matching and does not fully understand the meaning of questions or policy statements. Further improvements and testing are required.

NOTE

These results are preliminary and are based on a small synthetic dataset. They should not be treated as final evaluation results.
