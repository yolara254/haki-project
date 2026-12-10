"""Tests for joining independent predictions to reference-only corpus records."""
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_eval_input import build_records


class PredictionAdapterTests(unittest.TestCase):
    def write_jsonl(self, path, records):
        path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")

    def test_joins_predictions_by_document_id_without_overwriting_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus = root / "corpus.jsonl"
            predictions = root / "predictions.jsonl"
            self.write_jsonl(corpus, [{
                "document_id": "SYN-DOC-0001", "synthetic": True,
                "source_text": "Asha Njeri attended court.",
                "reference": {
                    "entities": [{"start": 0, "end": 10, "label": "PERSON_FICTIONAL"}],
                    "fields": {"person": "Asha Njeri"}
                }
            }])
            self.write_jsonl(predictions, [{
                "document_id": "SYN-DOC-0001", "ocr_text": "Asha Njeri attended court.",
                "entities": [{"start": 0, "end": 10, "label": "PERSON_FICTIONAL"}],
                "fields": {"person": "Asha Njeri"}
            }])
            result = build_records(corpus, predictions)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["ocr"]["reference"], "Asha Njeri attended court.")
            self.assertEqual(result[0]["identifiers"]["reference"][0]["label"], "PERSON_FICTIONAL")
            self.assertEqual(result[0]["identifiers"]["prediction"][0]["label"], "PERSON_FICTIONAL")

    def test_rejects_missing_predictions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus, predictions = root / "corpus.jsonl", root / "predictions.jsonl"
            self.write_jsonl(corpus, [{"document_id":"SYN-DOC-0001","synthetic":True,"source_text":"Text","reference":{"entities":[],"fields":{}}}])
            self.write_jsonl(predictions, [])
            with self.assertRaisesRegex(ValueError, "missing corpus records"):
                build_records(corpus, predictions)

    def test_rejects_duplicate_prediction_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus, predictions = root / "corpus.jsonl", root / "predictions.jsonl"
            self.write_jsonl(corpus, [{"document_id":"SYN-DOC-0001","synthetic":True,"source_text":"Text","reference":{"entities":[],"fields":{}}}])
            row = {"document_id":"SYN-DOC-0001","ocr_text":"Text","entities":[],"fields":{}}
            self.write_jsonl(predictions, [row, row])
            with self.assertRaisesRegex(ValueError, "Duplicate prediction"):
                build_records(corpus, predictions)

    def test_rejects_prediction_offsets_outside_predicted_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus, predictions = root / "corpus.jsonl", root / "predictions.jsonl"
            self.write_jsonl(corpus, [{"document_id":"SYN-DOC-0001","synthetic":True,"source_text":"Text","reference":{"entities":[],"fields":{}}}])
            self.write_jsonl(predictions, [{"document_id":"SYN-DOC-0001","ocr_text":"Hi","entities":[{"start":0,"end":5,"label":"X"}],"fields":{}}])
            with self.assertRaisesRegex(ValueError, "invalid offsets"):
                build_records(corpus, predictions)


if __name__ == "__main__":
    unittest.main()
