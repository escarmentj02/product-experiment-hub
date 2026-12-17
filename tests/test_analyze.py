import unittest
from analyze import analyze


class AnalysisTests(unittest.TestCase):
    def test_identical_cohorts_have_zero_lift(self):
        for conversions in (5, 10):
            with self.subTest(conversions=conversions):
                result = analyze(conversions, 10, conversions, 10)
                self.assertEqual(result["absolute_lift"], 0)
                self.assertEqual(result["z_score"], 0)
                self.assertEqual(result["decision_hint"], "investigate further")
    def test_reports_positive_lift(self):
        result = analyze(100, 1000, 120, 1000)
        self.assertGreater(result["relative_lift"], 0)

    def test_rejects_invalid_visitor_counts(self):
        with self.assertRaisesRegex(ValueError, "visitor counts must be positive"):
            analyze(0, 0, 1, 10)

    def test_rejects_conversions_above_visitors(self):
        with self.assertRaisesRegex(ValueError, "conversions must be between"):
            analyze(11, 10, 1, 10)

    def test_rejects_zero_control_conversions(self):
        with self.assertRaisesRegex(ValueError, "control conversions must be positive"):
            analyze(0, 10, 1, 10)

    def test_rejects_non_integer_counts(self):
        with self.assertRaisesRegex(ValueError, "counts must be integers"):
            analyze(1.5, 10, 2, 10)

    def test_rejects_boolean_counts(self):
        with self.assertRaisesRegex(ValueError, "counts must be integers"):
            analyze(True, 10, 2, 10)
