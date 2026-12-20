

\# Threshold-Only Experiment



\## Configuration

Retriever: TF-IDF

Similarity: Cosine similarity

Selected threshold: 0.4837

Development dataset: 8 synthetic questions



\## Observations



The threshold-only approach correctly abstained

on several unsupported questions.



However, it also produced an incorrect answer

for the question:



"What is the hostel attendance percentage?"



The system retrieved the Hostel Policy with a

similarity score of 0.5069, which exceeded the

selected threshold.



However, the retrieved policy did not contain

information about hostel attendance percentage.



This demonstrates that retrieval similarity

alone cannot guarantee answer support.



\## Limitation



The threshold-only approach can accept irrelevant

or insufficiently supporting documents when

their lexical similarity is high.



\## Next Step



Implement an additional answer-support checking

mechanism to identify unsupported answers and

improve abstention decisions.



