import unittest

from haki_eval.metrics import (
    edit_distance,
    field_extraction_metrics,
    human_review_metrics,
    privacy_leakage_metrics,
    span_detection_metrics,
    text_error_metrics,
)


class MetricsTests(unittest.TestCase):
    def test_edit_distance(self):
        self.assertEqual(edit_distance("kitten", "sitting"), 3)

    def test_text_metrics(self):
        result = text_error_metrics([("A legal file", "A legal file")])
        self.assertEqual(result["wer"], 0)
        self.assertEqual(result["cer"], 0)

    def test_span_metrics(self):
        result = span_detection_metrics([
            ([{"start": 0, "end": 4, "label": "PERSON"}],
             [{"start": 0, "end": 4, "label": "person"}])
        ])
        self.assertEqual(result["precision"], 1)
        self.assertEqual(result["recall"], 1)
        self.assertEqual(result["f1"], 1)

    def test_field_metrics(self):
        result = field_extraction_metrics([
            ({"court": "Example Court", "date": "2026-01-01"},
             {"court": "Example Court", "date": "2026-01-02", "extra": "x"})
        ])
        self.assertEqual(result["correct"], 1)
        self.assertEqual(result["incorrect"], 1)
        self.assertEqual(result["unexpected"], 1)

    def test_privacy_check_does_not_echo_values(self):
        result = privacy_leakage_metrics([{
            "privacy": {
                "prohibited_values": ["Fictional Person"],
                "outputs": ["CLIENT_001", "Fictional Person requests help"],
            }
        }])
        self.assertEqual(result["direct_string_leaks"], 1)
        self.assertNotIn("Fictional Person", str(result))

    def test_human_review_average(self):
        result = human_review_metrics([
            {"human_review": {"factual_support": 4}},
            {"human_review": {"factual_support": 2}},
        ])
        self.assertEqual(result["factual_support"]["mean"], 3)

    def test_human_review_rejects_invalid_score(self):
        with self.assertRaises(ValueError):
            human_review_metrics([{"human_review": {"factual_support": 6}}])


if __name__ == "__main__":
    unittest.main()
