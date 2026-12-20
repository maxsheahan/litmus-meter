#!/usr/bin/env python3
"""The punchline gate for thumbnails and TikTok covers (Max 2026-12-18: "Punchlines in the thumbnails and covers").
"Making the President look bad" is a summary; "Biden ate your homework" is a punchline. Run: python3 -B -m unittest test_punchline_gate"""
import json, os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SAID = ("Look, Trump didn't father this child... but he's got to raise it. And I'll tell you, Biden ate your homework, "
        "and nobody on this panel will say so. We were told the check was in the mail.")
HOOK = {"kind": "hook", "why": "his own register, a dig and not a description"}


def check(d, transcript=SAID, name="said.txt"):
    with tempfile.TemporaryDirectory() as t:
        open(os.path.join(t, "a.jpg"), "wb").write(b"\xff\xd8\xff")
        if transcript is not None:
            open(os.path.join(t, name), "w").write(transcript if isinstance(transcript, str) else json.dumps(transcript))
            d = dict(d, transcript=name)
        f = os.path.join(t, "thumb.json"); json.dump(d, open(f, "w"))
        r = subprocess.run(["node", os.path.join(HERE, "thumb_card.mjs"), "--check", f], capture_output=True, text=True)
        return r.returncode, r.stderr


def dd(words, **k):
    return dict({"layout": "deepdive", "words": words, "panels": [{"photo": "a.jpg", "name": "Kennedy"}]}, **k)


class Quote(unittest.TestCase):
    def test_the_speakers_own_line_passes(self):
        rc, err = check(dd("*Biden ate your homework*")); self.assertEqual(rc, 0, err)

    def test_ellipsis_marks_a_cut(self):
        rc, err = check(dd("Didn't father… raise it")); self.assertEqual(rc, 0, err)

    def test_case_quotes_and_punctuation_are_ignored(self):
        rc, err = check(dd("“Biden ate your HOMEWORK!”")); self.assertEqual(rc, 0, err)

    def test_the_summary_is_refused(self):  # the exact miss
        rc, err = check(dd("Making the President look bad")); self.assertEqual(rc, 1); self.assertIn("punchline", err)

    def test_a_paraphrase_is_refused(self):
        rc, err = check(dd("Trump must raise child")); self.assertEqual(rc, 1); self.assertIn("not word for word", err)

    def test_quote_order_matters(self):
        rc, err = check(dd("Raise it… didn't father this child")); self.assertEqual(rc, 1)

    def test_no_transcript_no_quote(self):
        rc, err = check(dd("Biden ate your homework"), transcript=None); self.assertEqual(rc, 1); self.assertIn("transcript", err)

    def test_a_fragment_is_not_a_line(self):
        rc, err = check(dd("Biden ate")); self.assertEqual(rc, 1)  # too few words for the deepdive layout, and not a line

    def test_json_transcripts_work(self):
        rc, err = check(dd("Biden ate your homework"), transcript=[{"t": 1, "text": "and Biden ate your homework"}], name="lines.json"); self.assertEqual(rc, 0, err)

    def test_a_panel_quote_must_be_verbatim(self):
        d = dd("Biden ate your homework"); d["panels"][0]["quote"] = "Trump should raise the child"
        rc, err = check(d); self.assertEqual(rc, 1); self.assertIn("word for word", err)
        d["panels"][0]["quote"] = "he's got to raise it"
        rc, err = check(d); self.assertEqual(rc, 0, err)


class Hook(unittest.TestCase):
    def test_a_flagged_hook_passes_without_a_transcript(self):
        rc, err = check(dd("Biden ate the homework", punch=HOOK), transcript=None); self.assertEqual(rc, 0, err)

    def test_a_hook_needs_its_why(self):
        rc, err = check(dd("Biden ate the homework", punch={"kind": "hook"}), transcript=None); self.assertEqual(rc, 1); self.assertIn("punch.why", err)

    def test_a_hook_may_not_be_a_summary(self):
        for bad in ("Kennedy tells Trump to raise it", "Making Trump look bad", "How Biden ate homework", "Hurting the President again",
                    "Warns Trump on deficit", "Trump looks bad again", "Inside the Senate hearing"):
            rc, err = check(dd(bad, punch=HOOK), transcript=None); self.assertEqual(rc, 1, bad); self.assertIn("summary", err)

    def test_the_old_deepdive_words_are_caught(self):  # tests/producer.md carried "Tells G20 *globalism is over*"
        rc, err = check(dd("Tells G20 *globalism is over*", punch=HOOK), transcript=None); self.assertEqual(rc, 1)

    def test_unknown_kind_refused(self):
        rc, err = check(dd("Biden ate your homework", punch={"kind": "summary", "why": "x" * 20})); self.assertEqual(rc, 1)


class Layouts(unittest.TestCase):
    def test_each_layouts_line_is_checked(self):
        bad = "Making the President look bad"
        cases = [{"layout": "solo", "kicker": bad, "panels": [{"photo": "a.jpg", "name": "Trump"}]},
                 {"layout": "stack", "band": bad, "panels": [{"photo": "a.jpg", "name": "A"}, {"photo": "a.jpg", "name": "B"}]},
                 {"layout": "lineup", "headline": bad, "panels": [{"photo": "a.jpg", "name": "A"}, {"photo": "a.jpg", "name": "B"}]},
                 {"layout": "headlines", "noun": "G20", "count": "Thirteen", "hook": bad,
                  "cards": [{"outlet": "Fox News", "heat": 1.9, "headline": "x"}]}]
        for d in cases:
            rc, err = check(d); self.assertEqual(rc, 1, d["layout"]); self.assertIn("punchline", err)

    def test_seven_is_exempt_and_hook_is_optional_on_headlines(self):
        seven = {"layout": "seven", "noun": "Dinner", "credit": "Photo: x", "panels": [{"photo": "a.jpg"}]}
        rc, err = check(seven, transcript=None); self.assertEqual(rc, 0, err)
        hl = {"layout": "headlines", "noun": "G20", "count": "Thirteen", "cards": [{"outlet": "Fox News", "heat": 1.9, "headline": "x"}]}
        rc, err = check(hl, transcript=None); self.assertEqual(rc, 0, err)


class Docs(unittest.TestCase):
    """Every place that tells a session how to write cover text carries the rule (a recipe edited out of step fails here)."""
    ROOT = os.path.join(HERE, "..", "..")
    FILES = ["pipeline/prompts/producer.md", "pipeline/prompts/deep-dive-video.md", "pipeline/prompts/seven-headlines.md",
             "pipeline/prompts/producer-compilation.md", "plugins/litmus/skills/shorts-video/SKILL.md",
             "plugins/litmus/skills/headlines-video/SKILL.md", "plugins/litmus/skills/deep-dive/SKILL.md"]

    def test_every_recipe_names_the_gate(self):
        for f in self.FILES:
            t = open(os.path.join(self.ROOT, f)).read()
            self.assertIn("punchline", t.lower(), f); self.assertIn("punchline_gate", t, f)


if __name__ == "__main__":
    unittest.main()


class Speaker(unittest.TestCase):
    """Massie lesson 15: cover words belong to the speaker who said them."""
    LAB = "Von: Did you take the money or did you not?\nMassie: I never took one dollar, and nobody can show otherwise.\nVon: Fair enough, sir."

    def test_host_words_under_the_guest_panel_are_refused(self):
        d = dict(dd("*Did you take the money*"), panels=[{"photo": "a.jpg", "name": "Massie"}])
        rc, err = check(d, transcript=self.LAB); self.assertEqual(rc, 1); self.assertIn("speaker:", err); self.assertIn("von", err)

    def test_guest_words_under_the_guest_panel_pass(self):
        d = dict(dd("*I never took one dollar*"), panels=[{"photo": "a.jpg", "name": "Massie"}])
        rc, err = check(d, transcript=self.LAB); self.assertEqual(rc, 0, err)

    def test_series_naming_the_speaker_is_allowed(self):
        d = dict(dd("*Did you take the money*", series="Von asks Massie"), panels=[{"photo": "a.jpg", "name": "Massie"}])
        rc, err = check(d, transcript=self.LAB); self.assertEqual(rc, 0, err)

    def test_panel_quote_checked_too(self):
        d = {"layout": "stack", "band": "Money question", "punch": HOOK, "panels": [{"photo": "a.jpg", "name": "Massie", "quote": "Did you take the money or did you not"}, {"photo": "a.jpg", "name": "Von"}]}
        rc, err = check(d, transcript=self.LAB); self.assertEqual(rc, 1); self.assertIn("panel 0 quote", err)
