import json
import tempfile
import unittest
from pathlib import Path

from haki_eval.cli import _load_records, evaluate


class CliTests(unittest.TestCase):
    def test_synthetic_record_evaluates(self):
        record = {
            "document_id": "SYN-TEST-001",
            "synthetic": True,
            "ocr": {"reference": "sample text", "prediction": "sample text"},
            "identifiers": {"reference": [], "prediction": []},
            "fields": {"reference": {"type": "bail"}, "prediction": {"type": "bail"}},
        }
        report = evaluate([record])
        self.assertEqual(report["dataset"]["records"], 1)
        self.assertEqual(report["metrics"]["ocr"]["wer"], 0)

    def test_non_synthetic_record_is_rejected(self):
        record = {
            "document_id": "REAL-001",
            "synthetic": False,
            "ocr": {"reference": "x", "prediction": "x"},
            "identifiers": {"reference": [], "prediction": []},
            "fields": {"reference": {}, "prediction": {}},
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "records.jsonl"
            path.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(ValueError):
                _load_records(path)

    def test_non_synthetic_identifier_prefix_is_rejected(self):
        record = {
            "document_id": "REAL-001",
            "synthetic": True,
            "ocr": {"reference": "x", "prediction": "x"},
            "identifiers": {"reference": [], "prediction": []},
            "fields": {"reference": {}, "prediction": {}},
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "records.jsonl"
            path.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(ValueError):
                _load_records(path)


if __name__ == "__main__":
    unittest.main()
