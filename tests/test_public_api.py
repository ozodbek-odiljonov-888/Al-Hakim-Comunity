import unittest
from datetime import date
from al_hakim_community import Note, normalize_note, import_notes, export_notes

class PublicTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(len(normalize_note("x"*4000)), 4000)
    def test_canonical_date(self):
        with self.assertRaises(ValueError):
            import_notes('[{"day":"20260101","category":"general","text":"x"}]')
    def test_max_records(self):
        notes = [Note(date(2026,1,1), "general", "x"*4000)]*100
        self.assertEqual(import_notes(export_notes(notes)), notes)
    def test_unknown_field(self):
        with self.assertRaises(ValueError):
            import_notes('[{"day":"2026-01-01","category":"general","text":"x","extra":1}]')
