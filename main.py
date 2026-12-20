
from src.retriever import load_documents, calculate_idf, retrieve

# Load synthetic university policy documents
documents = load_documents("data/faq_documents.json")

# Calculate IDF values
idf = calculate_idf(documents)

print("=" * 55)
print("       UNIVERSITY POLICY AI - BASELINE SYSTEM")
print("=" * 55)

print("Loaded policy documents:", len(documents))
print("System: Always-answer baseline")

while True:
    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using University Policy AI!")
        break

    if not question.strip():
        print("Please enter a valid question.")
        continue

    # Retrieve the most relevant policy
    document, score = retrieve(question, documents, idf)

    if document is None:
        print("No matching document was found.")
        continue

    # Always-answer baseline
    print("\nRetrieved Policy:", document["title"])
    print("Policy ID:", document["id"])
    print("Similarity Score:", round(score, 4))

    # Extractive answer from the retrieved policy
    print("\nAnswer:", document["content"])

    print("\nEvidence:", document["id"])
    print("-" * 55)
