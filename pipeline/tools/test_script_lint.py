"""Tests for script_lint.py. Run: python3 -m unittest test_script_lint (from pipeline/tools)."""
import json, os, unittest
from script_lint import lint

EX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples")


class T(unittest.TestCase):
    def test_good_example_passes(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        self.assertEqual(lint(d["brief"], d["lines"]), [])

    def test_doral_teaser_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        lines = [dict(x) for x in d["lines"]]
        lines[-2]["text"] = "Next, President Trump was set to open the G twenty leaders' summit in Doral on December fourteenth."
        e = lint(d["brief"], lines)
        self.assertTrue(any("What comes next" in x for x in e))
        self.assertTrue(any("promises" in x for x in e))

    def test_unexplained_loaded_term_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        b = dict(d["brief"], terms=[])
        self.assertTrue(any("globalism" in x for x in lint(b, d["lines"])))

    def test_person_without_who_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        b = dict(d["brief"], people=[{"name": "JD Vance"}])
        self.assertTrue(any("who" in x for x in lint(b, d["lines"])))

    def test_fragment_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        lines = [dict(x) for x in d["lines"]]; lines[2]["text"] = "Up next Doral"
        self.assertTrue(any("complete sentence" in x or "too short" in x for x in lint(d["brief"], lines)))
