

\# University Policy AI - System Architecture



\## 1. Overview



The system accepts a student question, retrieves the

most relevant university policy and decides whether

to provide an answer or abstain.



\## 2. Architecture



```text

&#x20;         Student Question

&#x20;                |

&#x20;                v

&#x20;       Question Processing

&#x20;                |

&#x20;                v

&#x20;         TF-IDF Retriever

&#x20;                |

&#x20;                v

&#x20;       Cosine Similarity

&#x20;                |

&#x20;                v

&#x20;        Retrieved Policy

&#x20;                |

&#x20;                v

&#x20;      +-------------------+

&#x20;      | Decision Approach |

&#x20;      +-------------------+

&#x20;         /      |       \\

&#x20;        /       |        \\

&#x20;       A        B         C

&#x20;       |        |         |

&#x20;    Always   Threshold  Threshold

&#x20;    Answer    Check     Check

&#x20;                         |

&#x20;                         v

&#x20;                    Support Checker

&#x20;                         |

&#x20;                         v

&#x20;                 Answer or Abstain

```



\## 3. Main Components



\### Policy Dataset



Stores synthetic university policy documents

in JSON format, including policy IDs, titles

and policy content.



\### Retriever



Uses TF-IDF document representation and cosine

similarity to identify the most relevant policy.



\### Answer Generator



The current baseline returns the retrieved policy

content as an extractive answer.



\### Threshold Module



Compares the retrieval similarity score against

a threshold selected using development questions.



\### Support Checker



Uses lexical coverage rules to check whether

important question terms appear in the retrieved

policy content.



\### Abstention Module



Rejects a response when the retrieval threshold

or support-checking condition is not satisfied.



\## 4. Experimental Approaches



A. Always-answer baseline:

Returns the retrieved policy without an abstention

threshold.



B. Threshold-only baseline:

Answers only when the retrieval score reaches

the selected threshold.



C. Threshold plus support checker:

Requires both the threshold and lexical support

conditions to pass.



\## 5. Current Limitations



The system uses a small synthetic dataset.

Lexical matching does not guarantee semantic

understanding or factual entailment.



Further evaluation is required using a separate

held-out test dataset.

```



Save with \*\*Ctrl + S\*\*.



\## After saving



Run:



```cmd

dir docs

```



Send me the screenshot or output.



Then we'll prepare your cumulative \*\*Project Diary\*\* and check the complete project folder before creating the submission ZIP.



Remember: we should submit only files that actually exist and describe the current implementation honestly.

