"""Non-interactive, reproducible evaluation of approaches A, B and C.
Run from the project root: python evaluate_all.py
The evaluation set is descriptive/held-out and must never be used for tuning.
"""
from __future__ import annotations
import json
import platform
import hashlib
from datetime import datetime, timezone
from pathlib import Path

from src.retriever import load_documents, calculate_idf, retrieve
from src.support_checker import check_support

ROOT = Path(__file__).resolve().parent
DOCS_PATH = ROOT / "data" / "faq_documents.json"
CASES_PATH = ROOT / "data" / "evaluation_cases.json"
THRESHOLD_PATH = ROOT / "results" / "selected_threshold.txt"
SUPPORT_CUTOFF_PATH = ROOT / "results" / "selected_support_cutoff.txt"
OUT_PATH = ROOT / "results" / "evaluation_results.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def decide(approach: str, question: str, documents: list, idf: dict, threshold: float, support_cutoff: float):
    doc, score = retrieve(question, documents, idf)
    coverage = None
    supported = None
    decision = "ABSTAIN"
    reason = None
    answer = None
    evidence_id = None

    if doc is None:
        reason = "no_matching_document_retrieved"
        return {
            "decision": decision, "reason": reason, "retrieved_policy_id": None,
            "similarity_score": score, "support_coverage": coverage,
            "answer": answer, "evidence_id": evidence_id
        }

    if approach == "A":
        decision = "ANSWER"
        answer = doc["content"]
        evidence_id = doc["id"]
    elif score < threshold:
        reason = "retrieval_score_below_development_threshold"
    elif approach == "B":
        decision = "ANSWER"
        answer = doc["content"]
        evidence_id = doc["id"]
    elif approach == "C":
        supported, coverage = check_support(question, doc["content"], min_coverage=support_cutoff)
        if supported:
            decision = "ANSWER"
            answer = doc["content"]
            evidence_id = doc["id"]
        else:
            reason = "lexical_support_checker_rejected"
    else:
        raise ValueError(f"Unknown approach: {approach}")

    return {
        "decision": decision, "reason": reason,
        "retrieved_policy_id": doc["id"], "similarity_score": score,
        "support_coverage": coverage, "support_checker_supported": supported,
        "answer": answer, "evidence_id": evidence_id
    }


def safe_ratio(numerator: int, denominator: int):
    return numerator / denominator if denominator else None


def evaluate_metrics(rows: list[dict]):
    total = len(rows)
    answerable = [r for r in rows if r["expected_answerable"]]
    unanswerable = [r for r in rows if not r["expected_answerable"]]
    answered = [r for r in rows if r["observed_decision"] == "ANSWER"]
    correct_decisions = sum(
        r["observed_decision"] == ("ANSWER" if r["expected_answerable"] else "ABSTAIN")
        for r in rows
    )
    correct_answers = sum(
        r["expected_answerable"] and r["answer_correctness_proxy"] is True
        for r in rows
    )
    citation_supported = sum(r["citation_supported"] is True for r in answered)
    unsupported_answers = sum(not r["expected_answerable"] for r in answered)
    unnecessary_abstentions = sum(
        r["expected_answerable"] and r["observed_decision"] == "ABSTAIN"
        for r in rows
    )
    return {
        "case_count": total,
        "answerable_case_count": len(answerable),
        "unanswerable_case_count": len(unanswerable),
        "answered_case_count": len(answered),
        "answerability_decision_accuracy": {
            "value": safe_ratio(correct_decisions, total),
            "numerator": correct_decisions, "denominator": total,
            "definition": "correct ANSWER/ABSTAIN decisions divided by all evaluation cases"
        },
        "answer_correctness_proxy": {
            "value": safe_ratio(correct_answers, len(answerable)),
            "numerator": correct_answers, "denominator": len(answerable),
            "definition": "answerable cases whose returned extractive paragraph contains the full annotated evidence span, divided by all answerable cases; this is an automated proxy, not human semantic judgement"
        },
        "citation_support_rate": {
            "value": safe_ratio(citation_supported, len(answered)),
            "numerator": citation_supported, "denominator": len(answered),
            "definition": "answered cases whose evidence ID equals the annotated gold policy ID and whose annotated evidence span occurs in that policy, divided by all answered cases"
        },
        "answer_coverage": {
            "value": safe_ratio(len(answered), total),
            "numerator": len(answered), "denominator": total,
            "definition": "all evaluation cases receiving ANSWER divided by all evaluation cases"
        },
        "answerable_question_coverage": {
            "value": safe_ratio(len([r for r in answerable if r["observed_decision"] == "ANSWER"]), len(answerable)),
            "numerator": len([r for r in answerable if r["observed_decision"] == "ANSWER"]),
            "denominator": len(answerable),
            "definition": "answerable cases receiving ANSWER divided by all answerable cases"
        },
        "unsupported_answer_rate": {
            "value": safe_ratio(unsupported_answers, len(unanswerable)),
            "numerator": unsupported_answers, "denominator": len(unanswerable),
            "definition": "unanswerable cases receiving ANSWER divided by all unanswerable cases"
        },
        "unnecessary_abstention_rate": {
            "value": safe_ratio(unnecessary_abstentions, len(answerable)),
            "numerator": unnecessary_abstentions, "denominator": len(answerable),
            "definition": "answerable cases receiving ABSTAIN divided by all answerable cases"
        }
    }


def main():
    documents = load_documents(str(DOCS_PATH))
    cases = load_json(CASES_PATH)
    threshold = float(THRESHOLD_PATH.read_text(encoding="utf-8").strip())
    support_cutoff = float(SUPPORT_CUTOFF_PATH.read_text(encoding="utf-8").strip())
    idf = calculate_idf(documents)
    doc_by_id = {d["id"]: d for d in documents}

    # Validate annotations before running any approach.
    for case in cases:
        if case["answerable"]:
            if case["gold_policy_id"] not in doc_by_id:
                raise ValueError(f"{case['case_id']}: unknown gold policy ID")
            content = doc_by_id[case["gold_policy_id"]]["content"]
            span = case["evidence_span"]
            if not span or span not in content:
                raise ValueError(f"{case['case_id']}: evidence span not found verbatim")
        elif not case["expected_abstention_reason"]:
            raise ValueError(f"{case['case_id']}: missing expected abstention reason")

    source_files = [
        ROOT / "src" / "retriever.py", ROOT / "src" / "support_checker.py",
        ROOT / "evaluate_all.py", ROOT / "select_support_cutoff.py",
        ROOT / "data" / "faq_documents.json", ROOT / "data" / "development_questions.json",
        ROOT / "data" / "evaluation_cases.json", ROOT / "results" / "selected_threshold.txt",
        ROOT / "results" / "selected_support_cutoff.txt"
    ]
    source_sha256 = {path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in source_files}
    report = {
        "run_metadata": {
            "source_and_input_sha256": source_sha256,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": platform.python_version(),
            "retriever": "project custom TF-IDF-style implementation; source: src/retriever.py",
            "generator": "none; deterministic extractive return of retrieved policy content",
            "threshold": threshold,
            "support_coverage_cutoff": support_cutoff,
            "support_cutoff_source": "selected using data/development_questions.json only",
            "threshold_source": "results/selected_threshold.txt; selected using data/development_questions.json only",
            "development_case_count": len(load_json(ROOT / "data" / "development_questions.json")),
            "evaluation_cases_file": "data/evaluation_cases.json",
            "warning": "This small synthetic evaluation set is for diagnostic testing, not a statistically reliable final benchmark. Do not tune on it."
        },
        "approaches": {}
    }

    for approach in ("A", "B", "C"):
        rows = []
        for case in cases:
            observed = decide(approach, case["question"], documents, idf, threshold, support_cutoff)
            gold_id = case["gold_policy_id"]
            span = case["evidence_span"]
            citation_supported = bool(
                observed["decision"] == "ANSWER" and gold_id is not None
                and observed["evidence_id"] == gold_id
                and span in doc_by_id[gold_id]["content"]
            )
            answer_correctness_proxy = None
            if case["answerable"] and observed["decision"] == "ANSWER":
                answer_correctness_proxy = bool(span in (observed["answer"] or ""))
            elif case["answerable"]:
                answer_correctness_proxy = False
            rows.append({
                "case_id": case["case_id"], "question": case["question"],
                "phenomenon": case["phenomenon"],
                "expected_answerable": case["answerable"],
                "expected_policy_id": gold_id,
                "expected_evidence_span": span,
                "expected_answer": case["expected_answer"],
                "expected_abstention_reason": case["expected_abstention_reason"],
                "observed_decision": observed["decision"],
                "observed_abstention_reason": observed["reason"],
                "retrieved_policy_id": observed["retrieved_policy_id"],
                "similarity_score": round(observed["similarity_score"], 6),
                "threshold": threshold,
            "support_coverage_cutoff": support_cutoff,
            "support_cutoff_source": "selected using data/development_questions.json only",
                "support_coverage": None if observed["support_coverage"] is None else round(observed["support_coverage"], 6),
                "support_checker_supported": observed.get("support_checker_supported"),
                "returned_answer": observed["answer"],
                "returned_evidence_id": observed["evidence_id"],
                "citation_supported": citation_supported if observed["decision"] == "ANSWER" else None,
                "answer_correctness_proxy": answer_correctness_proxy
            })
        report["approaches"][approach] = {
            "per_case_results": rows,
            "metrics": evaluate_metrics(rows)
        }

    OUT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Evaluation saved: {OUT_PATH.relative_to(ROOT)}")
    print(f"Cases: {len(cases)} | Threshold: {threshold:.6f}")
    for approach, result in report["approaches"].items():
        metrics = result["metrics"]
        print(
            f"Approach {approach}: decision_accuracy="
            f"{metrics['answerability_decision_accuracy']['value']}, "
            f"answer_coverage={metrics['answer_coverage']['value']}, "
            f"unsupported_answer_rate={metrics['unsupported_answer_rate']['value']}"
        )


if __name__ == "__main__":
    main()
