

\# Approach C - Threshold and Support Checker



\## Configuration

Retriever: TF-IDF

Similarity: Cosine similarity

Threshold: 0.4837

Support checker: Rule-based lexical coverage



\## Test Case



Question:

What is the hostel attendance percentage?



Retrieved policy:

Hostel Policy (P006)



Similarity score:

0.5069



Support coverage:

0.3333



Decision:

ABSTAIN



Reason:

The retrieved policy does not contain sufficient

matching evidence for the question.



\## Observation



The retrieval score exceeded the selected threshold.

However, the support checker detected insufficient

matching evidence and rejected the answer.



\## Conclusion



The additional support-checking stage detected an

unsupported question that could pass the retrieval

threshold alone.



The checker is based on lexical coverage and is not

a full semantic entailment model.



