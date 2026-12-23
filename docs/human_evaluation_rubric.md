# Human Evaluation Rubric (Separate from the Operational Checker)

## Purpose

This rubric is for a human reviewer to judge the quality of each system output. It is not executed by the system and does not change the Approach C decision. The lexical support checker is only an operational heuristic; it is not the ground-truth evaluator.

## Per-case scoring

Record one row per case and approach with the case ID, approach, returned answer/abstention, cited policy ID, and reviewer notes. Score the following independently:

| Dimension | Score | Human judgement |
|---|---:|---|
| Answer correctness | 0 / 1 / 2 | 0 = incorrect or misleading; 1 = partly correct/incomplete; 2 = correct and directly answers the question. Use N/A when the system abstains. |
| Evidence relevance | 0 / 1 / 2 | 0 = irrelevant policy; 1 = related but insufficient; 2 = directly relevant evidence. |
| Evidence support | 0 / 1 / 2 | 0 = evidence does not support the answer; 1 = partial support; 2 = every material claim is supported by the cited text. |
| Abstention appropriateness | 0 / 1 / 2 | 0 = answered when it should abstain or abstained when answer was clearly supported; 1 = defensible but imperfect; 2 = correct answer/abstention choice. |

## Reviewer procedure

1. Read the question and the gold annotation before judging the system output.
2. Read the retrieved policy text, not just the policy ID.
3. Judge answer correctness separately from whether the citation points to a real policy.
4. Judge whether the evidence entails the answer, including numerical limits, negation, conditions and exceptions.
5. For abstentions, decide whether the supplied documents genuinely lack enough information or whether the system unnecessarily abstained.
6. Record a short reason for every score below the maximum.
7. If two reviewers disagree, retain both scores and document the disagreement; do not silently average or overwrite it.

## Reporting

Report the number of cases scored and the number of reviewers. Report each dimension separately. Do not treat lexical coverage, evidence-span string matching, or citation-ID matching as human semantic judgement. The current ten-case synthetic diagnostic set is too small to support broad generalisations.
