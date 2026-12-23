"""Focused support-checker tests discoverable by unittest."""
import unittest
from src.support_checker import normalize_words, check_support


class SupportCheckerTests(unittest.TestCase):
    def test_normalize_words(self):
        result = normalize_words("students policies")
        self.assertEqual(result, ["student", "policie"])

    def test_check_support_positive(self):
        supported, coverage = check_support(
            "attendance policy",
            "attendance policy is mandatory"
        )
        self.assertTrue(supported)
        self.assertGreaterEqual(coverage, 0.5)


if __name__ == "__main__":
    unittest.main()
