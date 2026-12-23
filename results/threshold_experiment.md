# Threshold-Only Experiment — Corrected Source Record

## Configuration

- Retriever: custom TF-IDF-style implementation in `src/retriever.py`
- Similarity: cosine similarity
- Development dataset: 8 synthetic questions in `data/development_questions.json`
- Selected retrieval threshold: 0.4837477455842398 (displayed as 0.4837)
- Development balanced accuracy: 0.8750 (87.5%)

The threshold and balanced accuracy are both calculated on the same eight-question development set. This is development performance, not independent test performance.

## Reproduced unsupported near-match

Question: What is the hostel attendance percentage?

- Retrieved policy: Hostel Policy (P006)
- Similarity score: 0.506904 (displayed as 0.5069)
- Threshold: 0.483748
- Threshold-only decision: ANSWER

The retrieved policy does not specify a hostel attendance percentage. This is a false positive for the threshold-only approach and motivates a separate support-checking stage.

## Safety correction

The interactive threshold baseline now checks that a document was actually retrieved before attempting to return its content. Therefore a zero-overlap question safely abstains even if a threshold of zero is used.

## Limitation

Retrieval similarity is a measure of lexical relevance in this implementation. It does not establish that the retrieved passage contains evidence sufficient to answer the question.
