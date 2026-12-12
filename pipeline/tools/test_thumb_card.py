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


class Check(unittest.TestCase):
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
