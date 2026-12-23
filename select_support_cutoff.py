"""Select the Approach C lexical coverage cutoff on development data only."""
import json
from pathlib import Path
from src.retriever import load_documents, calculate_idf, retrieve
from src.support_checker import check_support

ROOT = Path(__file__).resolve().parent

def main():
    docs = load_documents(str(ROOT / "data" / "faq_documents.json"))
    with (ROOT / "data" / "development_questions.json").open(encoding="utf-8-sig") as f:
        dev = json.load(f)
    idf = calculate_idf(docs)
    observed = []
    for item in dev:
        doc, score = retrieve(item["question"], docs, idf)
        if doc is None:
            coverage, percentage_ok = 0.0, False
        else:
            _, coverage = check_support(item["question"], doc["content"], min_coverage=0.0)
            q_words = set(item["question"].lower().replace("%", " percent ").split())
            percentage_requested = bool({"percentage", "percent"} & q_words)
            policy_text = doc["content"].lower()
            percentage_ok = not percentage_requested or "percent" in policy_text or "%" in policy_text
        observed.append((coverage, percentage_ok, bool(item["answerable"])))

    candidates = sorted({0.0, 1.0, *(x[0] for x in observed)})
    best = None
    for cutoff in candidates:
        tp = tn = positives = negatives = 0
        for coverage, percentage_ok, actual in observed:
            predicted = percentage_ok and coverage >= cutoff
            if actual:
                positives += 1
                tp += int(predicted)
            else:
                negatives += 1
                tn += int(not predicted)
        sensitivity = tp / positives if positives else 0.0
        specificity = tn / negatives if negatives else 0.0
        score = (sensitivity + specificity) / 2
        candidate = (score, cutoff)
        if best is None or candidate > best:
            best = candidate

    out = ROOT / "results" / "selected_support_cutoff.txt"
    out.write_text(f"{best[1]:.12f}\n", encoding="utf-8")
    print(f"Development questions: {len(dev)}")
    print(f"Selected support coverage cutoff: {best[1]:.4f}")
    print(f"Development balanced accuracy for checker heuristic: {best[0]:.4f}")
    print("Saved to results/selected_support_cutoff.txt")

if __name__ == "__main__":
    main()
