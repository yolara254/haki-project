"""Structural checks for the reference-only synthetic corpus."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "evaluation" / "datasets" / "synthetic-kenyan-legal-seed-v0.1"
DATA = CORPUS / "synthetic-legal-documents.jsonl"
SCHEMA = CORPUS / "schemas" / "synthetic-corpus-record.schema.json"


def load_records():
    with DATA.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


class SyntheticCorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_records()
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    def test_expected_seed_size_and_language_mix(self):
        self.assertEqual(len(self.records), 25)
        self.assertEqual(sum(r["language"] == "en" for r in self.records), 20)
        self.assertEqual(sum(r["language"] == "sw" for r in self.records), 5)

    def test_records_are_synthetic_and_reference_only(self):
        for record in self.records:
            self.assertIs(record["synthetic"], True)
            self.assertRegex(record["document_id"], r"^SYN-DOC-[0-9]{4}$")
            self.assertIn("reference", record)
            self.assertNotIn("prediction", record)
            self.assertNotIn("prediction", record["reference"])

    def test_entity_spans_are_valid_source_text_offsets(self):
        for record in self.records:
            source = record["source_text"]
            for entity in record["reference"]["entities"]:
                self.assertGreaterEqual(entity["start"], 0)
                self.assertGreater(entity["end"], entity["start"])
                self.assertLessEqual(entity["end"], len(source))
                self.assertTrue(source[entity["start"]:entity["end"]].strip())
                self.assertTrue(entity["label"])

    def test_reference_fields_are_present(self):
        for record in self.records:
            self.assertIsInstance(record["reference"]["fields"], dict)
            self.assertTrue(record["source_text"].strip())
            self.assertTrue(record["document_type"])

    def test_schema_declares_reference_only_format(self):
        self.assertIn("reference", self.schema["required"])
        self.assertNotIn("prediction", self.schema["required"])
        self.assertEqual(self.schema["properties"]["synthetic"]["const"], True)


if __name__ == "__main__":
    unittest.main()
