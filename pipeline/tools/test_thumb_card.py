#!/usr/bin/env python3
"""Tests for thumb_card.mjs --check (the faces-and-names thumbnail, Max 2026-12-11). Run: python3 -B -m unittest test_thumb_card"""
import json, os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def check(d, photos=("a.jpg", "b.jpg")):
    with tempfile.TemporaryDirectory() as t:
        for p in photos:
            open(os.path.join(t, p), "wb").write(b"\xff\xd8\xff")
        f = os.path.join(t, "thumb.json"); json.dump(d, open(f, "w"))
        return subprocess.run(["node", os.path.join(HERE, "thumb_card.mjs"), "--check", f], capture_output=True, text=True)


HOOK = {"kind": "hook", "why": "the line he opens with, in his own register"}
SOLO = {"layout": "solo", "kicker": "Ask me about Jensen", "punch": HOOK, "panels": [{"photo": "a.jpg", "name": "Trump", "stamp": {"text": "Ducked", "tone": "up"}}]}


SEVEN = {"layout": "seven", "noun": "Dinner", "credit": "Photo: Russian Foreign Ministry / Maria Zakharova via Telegram",
         "strips": ["b.jpg"], "panels": [{"photo": "a.jpg"}]}


HEADLINES = {"layout": "headlines", "noun": "G20", "count": "Thirteen",
             "cards": [{"outlet": "Fox News", "heat": 1.9, "headline": "Trump declares *undisputed leader*"}]}


class TikTokCover(unittest.TestCase):
    def test_box_is_the_centered_three_by_four(self):
        P = json.load(open(os.path.join(HERE, "..", "analysis", "safe-areas", "profiles.json")))["tiktok_cover_box"]
        self.assertEqual((P["x1"] - P["x0"]) * 4, (P["y1"] - P["y0"]) * 3)
        self.assertEqual(P["y0"] + P["y1"], 1920)  # centered
        self.assertAlmostEqual(0.75 * 1920, P["y1"] - P["y0"])  # the cover scale fills the box exactly


class Looks(unittest.TestCase):
    def test_every_theme_is_accepted(self):
        for th in ("ink", "orange", "teal", "cream", "blue"):
            r = check(dict(SOLO, theme=th)); self.assertEqual(r.returncode, 0, r.stderr)

    def test_unknown_theme_is_refused(self):
        r = check(dict(SOLO, theme="neon")); self.assertEqual(r.returncode, 1); self.assertIn("theme", r.stderr)

    def test_flip_is_for_the_deepdive_layout_only(self):
        r = check(dict(SOLO, arrange="flip")); self.assertEqual(r.returncode, 1); self.assertIn("flip", r.stderr)
        dd = {"layout": "deepdive", "words": "Three of six", "punch": HOOK, "arrange": "flip", "panels": [{"photo": "a.jpg", "name": "Lutnick"}]}
        self.assertEqual(check(dd).returncode, 0)


class Check(unittest.TestCase):
    def test_headlines_passes_without_panels(self):
        r = check(HEADLINES); self.assertEqual(r.returncode, 0, r.stderr)

    def test_headlines_needs_count_word(self):
        d = dict(HEADLINES, count="13 outlets"); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("count", r.stderr)

    def test_headlines_card_needs_score(self):
        d = dict(HEADLINES, cards=[{"outlet": "Fox News", "heat": 0, "headline": "x"}]); r = check(d)
        self.assertEqual(r.returncode, 1); self.assertIn("heat", r.stderr)

    def test_headlines_hook_strip_passes(self):
        r = check(dict(HEADLINES, hook="Not one of them mentions survivors", punch=HOOK)); self.assertEqual(r.returncode, 0, r.stderr)

    def test_headlines_faces_pass(self):
        """Max 2026-12-20, "get a picture on there": one or two round faces with names under the hook."""
        r = check(dict(HEADLINES, faces=[{"photo": "a.jpg", "name": "Thomas Massie"}, {"photo": "b.jpg", "name": "Melania Trump"}]))
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_headlines_faces_refused_when_wrong(self):
        r = check(dict(HEADLINES, faces=[{"photo": "missing.jpg", "name": "Thomas Massie"}])); self.assertEqual(r.returncode, 1); self.assertIn("not found", r.stderr)
        r = check(dict(HEADLINES, faces=[{"photo": "a.jpg", "name": ""}])); self.assertEqual(r.returncode, 1); self.assertIn("name", r.stderr)
        r = check(dict(HEADLINES, faces=[{"photo": "a.jpg", "name": "A"}] * 3)); self.assertEqual(r.returncode, 1); self.assertIn("1 or 2", r.stderr)

    def test_headlines_hook_too_long_fails(self):
        r = check(dict(HEADLINES, hook="x" * 45, punch=HOOK)); self.assertEqual(r.returncode, 1); self.assertIn("hook", r.stderr)

    def test_seven_passes_without_a_name(self):
        r = check(SEVEN); self.assertEqual(r.returncode, 0, r.stderr)

    def test_seven_needs_credit(self):
        d = dict(SEVEN, credit=""); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("credit", r.stderr)

    def test_seven_noun_is_one_word(self):
        d = dict(SEVEN, noun="Big Dinner"); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("noun", r.stderr)

    def test_seven_strip_must_exist(self):
        d = dict(SEVEN, strips=["nope.png"]); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("not found", r.stderr)

    def test_good_solo_passes(self):
        r = check(SOLO); self.assertEqual(r.returncode, 0, r.stderr)

    def test_missing_name_fails(self):
        d = json.loads(json.dumps(SOLO)); d["panels"][0]["name"] = ""
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("name missing", r.stderr)

    def test_job_instead_of_name_is_too_long(self):
        d = json.loads(json.dumps(SOLO)); d["panels"][0]["name"] = "Chairman of the Federal Reserve"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("last name", r.stderr)

    def test_bad_stamp_tone_fails(self):
        d = json.loads(json.dumps(SOLO)); d["panels"][0]["stamp"]["tone"] = "red"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("up or down", r.stderr)

    def test_stack_needs_two_panels(self):
        d = {"layout": "stack", "panels": SOLO["panels"]}
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("takes 2 panels", r.stderr)

    def test_lineup_needs_headline(self):
        d = {"layout": "lineup", "punch": HOOK, "panels": [{"photo": "a.jpg", "name": "A"}, {"photo": "b.jpg", "name": "B"}]}
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("headline", r.stderr)

    def test_missing_photo_fails(self):
        d = json.loads(json.dumps(SOLO)); d["panels"][0]["photo"] = "nope.jpg"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("not found", r.stderr)


if __name__ == "__main__":
    unittest.main()


DD = {"layout": "deepdive", "words": "*Globalism is over,* folks", "punch": HOOK, "panels": [{"photo": "a.jpg", "name": "VANCE"}]}


class DeepDive(unittest.TestCase):
    """The one-face Daily Deep Dive thumbnail (Max 2026-12-13 "Deep dive sucks too")."""

    def test_good_deepdive_passes(self):
        r = check(DD); self.assertEqual(r.returncode, 0, r.stderr)

    def test_two_faces_fail(self):
        d = json.loads(json.dumps(DD)); d["panels"].append({"photo": "b.jpg", "name": "TRUMP"})
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("1 panels", r.stderr)

    def test_too_many_words_fail(self):
        d = json.loads(json.dumps(DD)); d["words"] = "Seven outlets told the shutdown deal"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("3 to 5 words", r.stderr)

    def test_old_busy_fields_fail(self):
        d = json.loads(json.dumps(DD)); d["tally"] = "_5 of 6_ played it down"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("tally", r.stderr)
