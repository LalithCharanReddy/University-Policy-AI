
from src.retriever import load_documents, calculate_idf, retrieve
import json


# Load policy documents
documents = load_documents("data/faq_documents.json")

# Load development questions
with open(
    "data/development_questions.json",
    "r",
    encoding="utf-8-sig"
) as file:
    development_data = json.load(file)

# Calculate IDF
idf = calculate_idf(documents)


# Evaluate a threshold using development data
development_scores = []

for item in development_data:
    document, score = retrieve(
        item["question"], documents, idf
    )

    development_scores.append(
        (score, item["answerable"])
    )


# Find the threshold with the best balanced accuracy
candidates = sorted(set(
    [0.0, 1.0] +
    [score for score, label in development_scores]
))

best_threshold = 0.0
best_accuracy = -1.0

for threshold in candidates:
    true_positive = 0
    true_negative = 0
    positive_total = 0
    negative_total = 0

    for score, actual in development_scores:
        predicted = score >= threshold

        if actual:
            positive_total += 1
            if predicted:
                true_positive += 1
        else:
            negative_total += 1
            if not predicted:
                true_negative += 1

    sensitivity = (
        true_positive / positive_total
        if positive_total else 0
    )

    specificity = (
        true_negative / negative_total
        if negative_total else 0
    )

    balanced_accuracy = (sensitivity + specificity) / 2

    if balanced_accuracy > best_accuracy:
        best_accuracy = balanced_accuracy
        best_threshold = threshold


print("=" * 55)
print(" UNIVERSITY POLICY AI - THRESHOLD-ONLY BASELINE")
print("=" * 55)

print("\nDevelopment questions:", len(development_data))
print("Selected threshold:", round(best_threshold, 4))
print("Development balanced accuracy:", round(best_accuracy, 4))

# Save the selected threshold
with open(
    "results/selected_threshold.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(str(best_threshold))


print("\nThreshold saved successfully.")

# Test the system interactively
while True:
    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using University Policy AI!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    document, score = retrieve(question, documents, idf)

    print("\nSimilarity Score:", round(score, 4))

    if document is not None and score >= best_threshold:
        print("Decision: ANSWER")
        print("Retrieved Policy:", document["title"])
        print("Policy ID:", document["id"])
        print("Answer:", document["content"])
        print("Evidence:", document["id"])

    else:
        print("Decision: ABSTAIN")
        if document is None:
            print("Reason: No matching policy was retrieved.")
        else:
            print("Reason: Retrieval score is below the threshold.")
