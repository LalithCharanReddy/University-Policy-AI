
import json
from src.retriever import load_documents, calculate_idf, retrieve

documents = load_documents("data/faq_documents.json")

with open("data/development_questions.json", "r", encoding="utf-8-sig") as file:
    questions = json.load(file)

idf = calculate_idf(documents)

with open("results/selected_threshold.txt", "r", encoding="utf-8") as file:
    threshold = float(file.read())

print("SELECTED THRESHOLD:", round(threshold, 4))
print("=" * 65)

for item in questions:
    document, score = retrieve(item["question"], documents, idf)

    predicted = score >= threshold
    actual = item["answerable"]

    if predicted == actual:
        result = "CORRECT"
    else:
        result = "INCORRECT"

    print("\nQuestion:", item["question"])
    print("Expected answerable:", actual)
    print("Retrieved:", document["title"] if document else "None")
    print("Score:", round(score, 4))
    print("Predicted:", "ANSWER" if predicted else "ABSTAIN")
    print("Result:", result)

    print("-" * 65)
