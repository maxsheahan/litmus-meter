"""Tests for loaded_word.py. Run: python3 -m unittest test_loaded_word (from pipeline/tools)."""
import unittest
from loaded_word import classify, in_quotes


class T(unittest.TestCase):
    def test_quoted(self):
        self.assertEqual(classify(["Vance declares 'era of globalism is over,' challenges CEOs"], "globalism"), "quoted")

    def test_attributed(self):
        self.assertEqual(classify(["Vance says the globalism era 'is over'"], "globalism"), "attributed")

    def test_own_voice(self):
        self.assertEqual(classify(["Policies that have ended the era of globalism."], "globalism"), "own voice")

    def test_absent_and_apostrophe(self):
        self.assertEqual(classify(["Vance rips Mamdani's agenda"], "globalism"), "absent")
        self.assertFalse(in_quotes("Mamdani's globalism", 10))
