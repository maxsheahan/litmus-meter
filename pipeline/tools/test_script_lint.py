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

    def test_unpunctuated_or_mispunctuated_line_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        lines = [dict(x) for x in d["lines"]]
        lines[1]["text"] = lines[1]["text"].rstrip(".?!")
        self.assertTrue(any("does not end" in x for x in lint(d["brief"], lines)))
        lines = [dict(x) for x in d["lines"]]
        lines[1]["text"] = "Why did the story split."
        self.assertTrue(any("reads as a question" in x for x in lint(d["brief"], lines)))

    def test_person_without_who_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        b = dict(d["brief"], people=[{"name": "JD Vance"}])
        self.assertTrue(any("who" in x for x in lint(b, d["lines"])))

    def test_fragment_fails(self):
        d = json.load(open(os.path.join(EX, "deep-dive-script-good.json")))
        lines = [dict(x) for x in d["lines"]]; lines[2]["text"] = "Up next Doral"
        self.assertTrue(any("complete sentence" in x or "too short" in x for x in lint(d["brief"], lines)))


class Echo(unittest.TestCase):
    """Max 2026-12-13: "it's hard to see the headline and then have to depend on the audio to explain what he's referring to"."""
    def ex(self):
        return json.load(open(os.path.join(EX, "deep-dive-script-good.json")))

    def test_good_example_echoes_its_screen(self):
        d = self.ex()
        self.assertEqual(lint(d["brief"], d["lines"], d["screen"]), [])

    def test_paraphrased_headline_fails(self):
        d = self.ex(); lines = [dict(x) for x in d["lines"]]
        lines[0]["text"] = "Vice President JD Vance told G twenty business leaders an economic era is over. Here is how the news told it."
        self.assertTrue(any(x.startswith("s0 headline") for x in lint(d["brief"], lines, d["screen"])))

    def test_unread_headlines_fail(self):
        d = self.ex(); lines = [dict(x) for x in d["lines"]]
        s3 = next(x for x in lines if x["seg"] == "s3"); s3["text"] = "Same speech, two headlines, and they read very differently."
        e = lint(d["brief"], lines, d["screen"])
        self.assertTrue(any("s3 headline A" in x for x in e) and any("s3 headline B" in x for x in e))

    def test_loaded_row_outlet_unsaid_fails(self):
        d = self.ex(); lines = [dict(x) for x in d["lines"]]
        sw = next(x for x in lines if x["seg"] == "sw"); sw["text"] = "Globalism is his word for the opposite of putting American workers first. Outlets used it differently."
        self.assertTrue(any(x.startswith("sw: the screen shows") for x in lint(d["brief"], lines, d["screen"])))

    def test_numbers_are_not_matched(self):
        from script_lint import content
        self.assertEqual(content("Vance spoke to G20 leaders on Dec. 12"), ["vance", "spoke", "leaders", "dec"])
