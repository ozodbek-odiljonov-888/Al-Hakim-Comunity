import unittest
from datetime import date
from src.journal import Note, export_notes, import_notes

class JournalTests(unittest.TestCase):
    def test_roundtrip(self):
        notes = [Note(date(2026,1,1), "activity", "  Sayr   qildim ")]
        self.assertEqual(import_notes(export_notes(notes)), notes)
    def test_empty(self):
        self.assertEqual(import_notes("[]"), [])
    def test_invalid(self):
        for payload in ('{}', '[{}]', '[{"day":"2026-01-01","day":"2026-01-02","category":"general","text":"x"}]', ' '*500001, '[null]'):
            with self.subTest(payload=payload[:40]):
                with self.assertRaises(ValueError):
                    import_notes(payload)
    def test_category(self):
        with self.assertRaises(ValueError):
            Note(date.today(), "diagnosis", "x")
    def test_limit(self):
        with self.assertRaises(ValueError):
            export_notes([Note(date.today(), "general", "x")]*101)
