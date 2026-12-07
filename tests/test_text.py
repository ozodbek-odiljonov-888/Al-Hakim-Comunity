import unittest
from src.uz_health_text import normalize_note

class TextTests(unittest.TestCase):
    def test_spaces(self):
        self.assertEqual(normalize_note("  Bugun   sayr qildim. "), "Bugun sayr qildim.")
    def test_invalid(self):
        for value in (" ", "x"*4001, "a\x00b", "a\u202eb"):
            with self.subTest(value=repr(value)):
                with self.assertRaises(ValueError):
                    normalize_note(value)
    def test_type(self):
        with self.assertRaises(TypeError):
            normalize_note(None)
    def test_unicode(self):
        self.assertEqual(normalize_note("o‘zim"), "o‘zim")
