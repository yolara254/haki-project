import json
import tempfile
import unittest
from pathlib import Path

from tools.analyze_extraction_baseline import analyze


class ExtractionAnalysisTests(unittest.TestCase):
    def test_exact_entity_and_field_metrics(self):
        corpus = [{
            "document_id": "SYN-DOC-0001",
            "synthetic": True,
            "source_text": "SYN-CASE-1001",
            "reference": {
                "entities": [{"start": 0, "end": 13, "label": "CASE_REFERENCE_SYNTHETIC"}],
                "fields": {"case_reference": "SYN-CASE-1001", "court": "A"},
            },
        }]
        predictions = [{
            "document_id": "SYN-DOC-0001",
            "ocr_text": "SYN-CASE-1001",
            "entities": [{"start": 0, "end": 13, "label": "CASE_REFERENCE_SYNTHETIC"}],
            "fields": {"case_reference": "SYN-CASE-1001"},
        }]
        with tempfile.TemporaryDirectory() as directory:
            c = Path(directory) / "corpus.jsonl"
            p = Path(directory) / "predictions.jsonl"
            c.write_text(json.dumps(corpus[0]) + "\n", encoding="utf-8")
            p.write_text(json.dumps(predictions[0]) + "\n", encoding="utf-8")
            report = analyze(c, p)
        self.assertEqual(report["entity_exact_span_label"]["true_positive"], 1)
        self.assertEqual(report["entity_exact_span_label"]["false_negative"], 0)
        self.assertEqual(report["fields_exact_value"]["exact_match"], 1)
        self.assertEqual(report["fields_exact_value"]["mismatch"], 1)

    def test_mismatched_document_coverage_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            c = Path(directory) / "corpus.jsonl"
            p = Path(directory) / "predictions.jsonl"
            c.write_text(json.dumps({
                "document_id": "SYN-DOC-0001", "synthetic": True,
                "reference": {"entities": [], "fields": {}},
            }) + "\n", encoding="utf-8")
            p.write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                analyze(c, p)


if __name__ == "__main__":
    unittest.main()
