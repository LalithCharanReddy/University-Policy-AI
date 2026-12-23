"""Standard-library tests. Run with: python -m unittest discover -s tests -v"""
import json
import unittest
from pathlib import Path

from src.retriever import load_documents, calculate_idf, retrieve
from src.support_checker import normalize_words, check_support
from evaluate_all import decide, evaluate_metrics

ROOT = Path(__file__).resolve().parents[1]


class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = load_documents(str(ROOT / "data" / "faq_documents.json"))
        cls.idf = calculate_idf(cls.documents)
        cls.threshold = float((ROOT / "results" / "selected_threshold.txt").read_text().strip())

    def test_normalization_current_implementation(self):
        self.assertEqual(normalize_words("students policies"), ["student", "policie"])

    def test_supported_attendance_support_checker(self):
        supported, coverage = check_support(
            "What percentage attendance must students maintain in each course?",
            self.documents[0]["content"]
        )
        self.assertTrue(supported)
        self.assertAlmostEqual(coverage, 0.75)

    def test_hostel_attendance_near_match_is_rejected_by_checker(self):
        doc, _ = retrieve("What is the hostel attendance percentage?", self.documents, self.idf)
        self.assertEqual(doc["id"], "P006")
        supported, coverage = check_support("What is the hostel attendance percentage?", doc["content"])
        self.assertFalse(supported)
        self.assertAlmostEqual(coverage, 1 / 3)

    def test_negative_wording_is_not_reliably_understood(self):
        doc, _ = retrieve("Is attendance below 75 percent allowed?", self.documents, self.idf)
        supported, coverage = check_support("Is attendance below 75 percent allowed?", doc["content"])
        self.assertTrue(supported)
        self.assertAlmostEqual(coverage, 0.6)

    def test_zero_overlap_returns_no_document(self):
        doc, score = retrieve("xyz qqq zzz", self.documents, self.idf)
        self.assertIsNone(doc)
        self.assertEqual(score, 0.0)

    def test_approach_b_zero_overlap_abstains_even_at_zero_threshold(self):
        result = decide("B", "xyz qqq zzz", self.documents, self.idf, 0.0, 0.5)
        self.assertEqual(result["decision"], "ABSTAIN")
        self.assertEqual(result["reason"], "no_matching_document_retrieved")

    def test_evaluation_annotations_have_verbatim_evidence_spans(self):
        cases = json.loads((ROOT / "data" / "evaluation_cases.json").read_text(encoding="utf-8"))
        by_id = {d["id"]: d for d in self.documents}
        for case in cases:
            if case["answerable"]:
                self.assertIn(case["evidence_span"], by_id[case["gold_policy_id"]]["content"])
            else:
                self.assertTrue(case["expected_abstention_reason"])

    def test_all_diagnostic_cases_run_through_all_three_approaches(self):
        cases = json.loads((ROOT / "data" / "evaluation_cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cases), 10)
        phenomena = {case["phenomenon"] for case in cases}
        self.assertTrue({
            "direct_supported_question", "unsupported_lexical_near_match",
            "ambiguous_question", "paraphrase", "numerical_condition",
            "negation_and_numeric_boundary", "percentage_question", "zero_overlap"
        }.issubset(phenomena))
        support_cutoff = float((ROOT / "results" / "selected_support_cutoff.txt").read_text().strip())
        for case in cases:
            for approach in ("A", "B", "C"):
                result = decide(approach, case["question"], self.documents, self.idf,
                                self.threshold, support_cutoff)
                self.assertIn(result["decision"], {"ANSWER", "ABSTAIN"})
                self.assertIsInstance(result["similarity_score"], float)
                if result["decision"] == "ANSWER":
                    self.assertIsNotNone(result["retrieved_policy_id"])
                    self.assertIsNotNone(result["evidence_id"])

    def test_metric_denominators_follow_project_plan(self):
        rows = [
            {"expected_answerable": True, "observed_decision": "ANSWER", "answer_correctness_proxy": True, "citation_supported": True},
            {"expected_answerable": True, "observed_decision": "ABSTAIN", "answer_correctness_proxy": False, "citation_supported": None},
            {"expected_answerable": False, "observed_decision": "ANSWER", "answer_correctness_proxy": None, "citation_supported": False},
            {"expected_answerable": False, "observed_decision": "ABSTAIN", "answer_correctness_proxy": None, "citation_supported": None},
        ]
        metrics = evaluate_metrics(rows)
        self.assertEqual(metrics["answer_coverage"]["numerator"], 2)
        self.assertEqual(metrics["answer_coverage"]["denominator"], 4)
        self.assertEqual(metrics["answerable_question_coverage"]["numerator"], 1)
        self.assertEqual(metrics["answerable_question_coverage"]["denominator"], 2)
        self.assertEqual(metrics["unsupported_answer_rate"]["numerator"], 1)
        self.assertEqual(metrics["unsupported_answer_rate"]["denominator"], 2)


if __name__ == "__main__":
    unittest.main()
