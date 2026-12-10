"""Tests for synthetic scan fixture generation."""
import tempfile
import unittest
from pathlib import Path

from tools.generate_synthetic_scans import render_record


class SyntheticScanTests(unittest.TestCase):
    def test_render_is_deterministic_and_creates_png(self):
        record = {
            "document_id": "SYN-DOC-0001",
            "source_text": "A fictional legal assistance note for OCR testing.",
        }
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.png"
            second = Path(tmp) / "second.png"
            render_record(record, first)
            render_record(record, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertTrue(first.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))


if __name__ == "__main__":
    unittest.main()
