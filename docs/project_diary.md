

\# University Policy AI – Project Diary



\*\*Student:\*\* B. Lalith Charan Reddy  

\*\*Register Number:\*\* 24WU0102174  

\*\*Project Code:\*\* U02  

\*\*Project Title:\*\* University Policy Answers That Cite Evidence or Abstain  

\*\*Date:\*\* 20 December 2026



\---



\## Entry 1 – Initial Implementation



\### Work completed



1\. Created the University Policy AI project directory.

2\. Created a synthetic university policy dataset in JSON format.

3\. Implemented a TF-IDF-based policy retrieval system.

4\. Used cosine similarity to retrieve relevant policies.

5\. Implemented the always-answer baseline.

6\. Implemented a threshold-only baseline.

7\. Selected a retrieval threshold using development questions.

8\. Implemented a rule-based lexical support checker.

9\. Implemented the threshold plus support-checking approach.

10\. Prepared initial experiment records and project documentation.



\### Development configuration



\- Programming language: Python 3.14.2

\- Retrieval method: TF-IDF

\- Similarity measure: Cosine similarity

\- Selected development threshold: 0.4837

\- Support checker: Rule-based lexical coverage



\### Initial observations



The threshold-only approach correctly abstained on

some unsupported questions.



However, the question about hostel attendance

percentage received a similarity score of 0.5069

and passed the retrieval threshold even though the

retrieved hostel policy did not provide the requested

attendance percentage.



The additional support checker detected insufficient

lexical evidence and abstained.



\### Problems encountered



\- Initially entered JSON content and shell commands

&#x20; directly into Command Prompt instead of saving

&#x20; the content in the appropriate files.

\- Corrected the file creation process using Notepad.

\- Some supported questions received similarity scores

&#x20; below the selected threshold.

\- The lexical support checker is still a basic

&#x20; heuristic and requires further evaluation.



\### Current status



The three initial approaches have been implemented

and run on selected synthetic examples.



The README and architecture documentation have

been prepared.



\### Next steps



1\. Verify all project files and dependencies.

2\. Review the dataset and question labels.

3\. Expand the development and held-out test datasets.

4\. Evaluate all three approaches using the same

&#x20;  questions.

5\. Define and calculate evaluation metrics.

6\. Improve evidence-support checking.

7\. Prepare the final repository and submission archive.



\---



\*\*Note:\*\* These are preliminary implementation

observations. Final evaluation and conclusions

will be recorded after completing the experiments.



