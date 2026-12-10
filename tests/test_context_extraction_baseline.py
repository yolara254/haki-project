import unittest

from tools.run_context_extraction_baseline import extract


class ContextExtractionBaselineTests(unittest.TestCase):
    def _surfaces(self, text):
        return [(text[e["start"]:e["end"]], e["label"]) for e in extract(text)]

    def test_person_requires_explicit_role_cue(self):
        text = "The accused, Daniel Kibet, attended the hearing."
        self.assertIn(("Daniel Kibet", "PERSON_FICTIONAL"), self._surfaces(text))

    def test_swahili_person_cue(self):
        text = "Mimi, Chiku Amani, nasema kuwa nilikuwa hapo."
        self.assertIn(("Chiku Amani", "PERSON_FICTIONAL"), self._surfaces(text))

    def test_court_name_and_contextual_place(self):
        text = "The matter is listed at Milimani Law Courts and the witness lives in Kayole."
        spans = self._surfaces(text)
        self.assertIn(("Milimani Law Courts", "LOCATION"), spans)
        self.assertIn(("Kayole", "LOCATION"), spans)

    def test_swahili_location_cue(self):
        text = "Ombi liliandikwa tarehe 12 Oktoba 2026 huko Mombasa."
        self.assertIn(("Mombasa", "LOCATION"), self._surfaces(text))

    def test_no_person_without_cue(self):
        text = "Asha Njeri attended the meeting."
        self.assertNotIn(("Asha Njeri", "PERSON_FICTIONAL"), self._surfaces(text))

    def test_offsets_select_exact_surface(self):
        text = "Notice addressed to Brian Otieno."
        for item in extract(text):
            self.assertEqual(text[item["start"]:item["end"]], "Brian Otieno")


if __name__ == "__main__":
    unittest.main()
