
from src.retriever import load_documents, calculate_idf, retrieve
from src.support_checker import check_support


# Load policy documents
documents = load_documents("data/faq_documents.json")

# Load the development-selected threshold
with open(
    "results/selected_threshold.txt",
    "r",
    encoding="utf-8"
) as file:
    threshold = float(file.read())

# Load support-checker coverage cutoff selected on development data
with open("results/selected_support_cutoff.txt", "r", encoding="utf-8") as file:
    support_cutoff = float(file.read())

# Calculate IDF
idf = calculate_idf(documents)

print("=" * 60)
print(" UNIVERSITY POLICY AI - APPROACH C")
print(" THRESHOLD + SUPPORT CHECKER")
print("=" * 60)

print("Selected retrieval threshold:", round(threshold, 4))
print("Selected support coverage cutoff:", round(support_cutoff, 4))


while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using University Policy AI!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    # Retrieve the most relevant policy
    document, score = retrieve(question, documents, idf)

    print("\nSimilarity Score:", round(score, 4))

    if document is None:
        print("Decision: ABSTAIN")
        print("Reason: No matching policy was retrieved.")
        continue

    print("Retrieved Policy:", document["title"])
    print("Policy ID:", document["id"])

    # First check: retrieval threshold
    if score < threshold:
        print("\nDecision: ABSTAIN")
        print("Reason: Retrieval score is below threshold.")
        continue

    # Second check: evidence support
    supported, coverage = check_support(
        question,
        document["content"],
        min_coverage=support_cutoff
    )

    print("Support Coverage:", round(coverage, 4))

    if supported:
        print("\nDecision: ANSWER")
        print("Answer:", document["content"])
        print("Evidence:", document["id"])

    else:
        print("\nDecision: ABSTAIN")
        print("Reason: Retrieved policy does not contain")
        print("sufficient matching evidence for the question.")
