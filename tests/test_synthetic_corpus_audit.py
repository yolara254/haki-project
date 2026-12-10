"""Tests for the synthetic corpus mechanical integrity audit."""
import unittest

from tools.audit_synthetic_corpus import audit


class SyntheticCorpusAuditTests(unittest.TestCase):
    def test_committed_corpus_passes_mechanical_checks(self):
        result = audit()
        self.assertTrue(result["mechanical_checks_passed"], result["errors"])
        self.assertEqual(result["records"], 25)
        self.assertEqual(result["unique_document_ids"], 25)
        self.assertEqual(result["entity_annotations"], 97)
        self.assertEqual(result["structured_fields"], 148)

    def test_report_does_not_claim_semantic_review(self):
        result = audit()
        self.assertIn("NOT PERFORMED", result["semantic_review_status"])


if __name__ == "__main__":
    unittest.main()
