import unittest

from tools.run_extraction_baseline import extract


class ExtractionBaselineTests(unittest.TestCase):
    def test_case_reference_and_english_date_offsets(self):
        text = "File SYN-CASE-1234 was listed on 4 March 2026."
        entities, fields = extract(text)
        self.assertEqual(fields, {"case_reference": "SYN-CASE-1234"})
        self.assertEqual(
            [(text[e["start"]:e["end"]], e["label"]) for e in entities],
            [
                ("SYN-CASE-1234", "CASE_REFERENCE_SYNTHETIC"),
                ("4 March 2026", "DATE"),
            ],
        )

    def test_swahili_date_month(self):
        text = "Kikao tarehe 6 Septemba 2026."
        entities, fields = extract(text)
        self.assertEqual(
            [(text[e["start"]:e["end"]], e["label"]) for e in entities],
            [("6 Septemba 2026", "DATE")],
        )
        self.assertEqual(fields, {})

    def test_no_inferred_person_or_location(self):
        text = "Asha Njeri attended Makadara Law Courts."
        entities, fields = extract(text)
        self.assertEqual(entities, [])
        self.assertEqual(fields, {})

    def test_multiple_matches_are_sorted(self):
        text = "On 4 March 2026, SYN-CASE-1234 was listed."
        entities, _ = extract(text)
        self.assertEqual([e["start"] for e in entities], sorted(e["start"] for e in entities))


if __ = "__main__":
    unittest.main()
