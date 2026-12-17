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


SOLO = {"layout": "solo", "kicker": "on *Jensen Huang*", "panels": [{"photo": "a.jpg", "name": "Trump", "stamp": {"text": "Ducked", "tone": "up"}}]}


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


class Check(unittest.TestCase):
    def test_headlines_passes_without_panels(self):
        r = check(HEADLINES); self.assertEqual(r.returncode, 0, r.stderr)

    def test_headlines_needs_count_word(self):
        d = dict(HEADLINES, count="13 outlets"); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("count", r.stderr)

    def test_headlines_card_needs_score(self):
        d = dict(HEADLINES, cards=[{"outlet": "Fox News", "heat": 0, "headline": "x"}]); r = check(d)
        self.assertEqual(r.returncode, 1); self.assertIn("heat", r.stderr)

    def test_headlines_hook_strip_passes(self):
        r = check(dict(HEADLINES, hook="Not one of them mentions survivors")); self.assertEqual(r.returncode, 0, r.stderr)

    def test_headlines_hook_too_long_fails(self):
        r = check(dict(HEADLINES, hook="x" * 45)); self.assertEqual(r.returncode, 1); self.assertIn("hook", r.stderr)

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
        d = {"layout": "lineup", "panels": [{"photo": "a.jpg", "name": "A"}, {"photo": "b.jpg", "name": "B"}]}
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("headline", r.stderr)

    def test_missing_photo_fails(self):
        d = json.loads(json.dumps(SOLO)); d["panels"][0]["photo"] = "nope.jpg"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("not found", r.stderr)


if __name__ == "__main__":
    unittest.main()


DD = {"layout": "deepdive", "words": "Tells G20 *globalism is over*", "panels": [{"photo": "a.jpg", "name": "VANCE"}]}


class DeepDive(unittest.TestCase):
    """The one-face Daily Deep Dive thumbnail (Max 2026-12-13 "Deep dive sucks too")."""

    def test_good_deepdive_passes(self):
        r = check(DD); self.assertEqual(r.returncode, 0, r.stderr)

    def test_two_faces_fail(self):
        d = json.loads(json.dumps(DD)); d["panels"].append({"photo": "b.jpg", "name": "TRUMP"})
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("1 panels", r.stderr)

    def test_too_many_words_fail(self):
        d = json.loads(json.dumps(DD)); d["words"] = "How seven outlets told the shutdown deal"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("3 to 5 words", r.stderr)

    def test_old_busy_fields_fail(self):
        d = json.loads(json.dumps(DD)); d["tally"] = "_5 of 6_ played it down"
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn("tally", r.stderr)


class Looks(unittest.TestCase):
    """Videos posted back to back must not share a background look (Max 2026-12-17). Run: python3 -B -m unittest test_thumb_card"""

    def pick(self, key, ledger, dry=True):
        env = dict(os.environ, LOOK_LEDGER=ledger)
        r = subprocess.run(["node", os.path.join(HERE, "look_pick.mjs"), key] + (["--dry"] if dry else []), capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return int(r.stdout.strip())

    def test_back_to_back_never_repeat_and_cycle_all_five(self):
        with tempfile.TemporaryDirectory() as t:
            led = os.path.join(t, "ledger.json")
            seq = [self.pick(f"story-{i}", led, dry=False) for i in range(10)]
            self.assertTrue(all(a != b for a, b in zip(seq, seq[1:])), seq)
            self.assertEqual(sorted(set(seq)), [0, 1, 2, 3, 4], seq)
            self.assertEqual(sorted(seq[:5]), [0, 1, 2, 3, 4], seq)  # every look is used once before any repeats

    def test_same_key_keeps_its_look_on_rerender(self):
        with tempfile.TemporaryDirectory() as t:
            led = os.path.join(t, "ledger.json")
            a = self.pick("story-a", led, dry=False); self.pick("story-b", led, dry=False)
            self.assertEqual(self.pick("story-a", led, dry=False), a)
            self.assertEqual(len(json.load(open(led))), 2)

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            led = os.path.join(t, "ledger.json"); self.pick("story-a", led)
            self.assertFalse(os.path.exists(led))

    def test_look_out_of_range_fails_check(self):
        for bad in (5, -1, "1", 1.5):
            r = check(dict(HEADLINES, look=bad)); self.assertEqual(r.returncode, 1, bad); self.assertIn("look", r.stderr)
        r = check(dict(HEADLINES, look=3)); self.assertEqual(r.returncode, 0, r.stderr)


class LookTables(unittest.TestCase):
    """The picker hands out 0..LOOK_COUNT-1 for every layout, so each look table in the template must have that many entries."""

    def test_every_layout_has_a_look_for_every_number(self):
        import re
        tpl = open(os.path.join(HERE, "..", "cards", "thumb-template.html")).read()
        n = int(re.search(r"LOOK_COUNT = (\d+)", open(os.path.join(HERE, "look_pick.mjs")).read()).group(1))
        for name in ("HX", "DD", "SV"):
            body = re.search(r"const %s = \[\n(.*?)\n\];" % name, tpl, re.S).group(1)
            self.assertEqual(len(re.findall(r"^  \{", body, re.M)), n, name)
