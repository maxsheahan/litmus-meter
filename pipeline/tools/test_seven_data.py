#!/usr/bin/env python3
"""Tests for seven_data.py (ONE <EVENT>. SEVEN HEADLINES.). Fixtures: the Dec 12 Senate stopgap story (the episode Max
named "ONE VOTE. SEVEN HEADLINES.") and the Dec 15 G20 dinner story with its arc brief.
Run: python3 pipeline/tools/test_seven_data.py"""
import copy, json, os, sys, unittest

sys.path.insert(0, os.path.dirname(__file__))
from seven_data import build  # noqa: E402

FX = os.path.join(os.path.dirname(__file__), "fixtures")
STOPGAP = json.load(open(os.path.join(FX, "seven-stopgap-story.json")))
G20 = json.load(open(os.path.join(FX, "seven-g20-story.json")))
BRIEF = json.load(open(os.path.join(FX, "seven-g20-brief.json")))


def errs(story=G20, **kw):
    b = copy.deepcopy(BRIEF)
    b.update(kw)
    return build(story, b)[1]


class SevenData(unittest.TestCase):
    def test_g20_episode(self):
        d, e = build(G20, BRIEF)
        self.assertEqual(e, [])
        self.assertEqual(d["one"], "ONE SPEECH.")
        heats = [h["heat"] for h in d["heads"]]
        self.assertEqual(heats, sorted(heats))
        self.assertEqual((heats[0], heats[-1]), (1.0, 3.9))
        titles = {m["title"] for m in G20["members"]}
        self.assertTrue(all(h["title"] in titles for h in d["heads"]))  # verbatim

    def test_stopgap_fails_news_only(self):
        # Reason's piece is an opinion column; news only leaves six outlets (Max 2026-12-15)
        self.assertTrue(any("needs seven" in e for e in build(STOPGAP, {"noun": "vote", "event": "x", "arc": []})[1]))

    def test_opinion_never_picked(self):
        b = copy.deepcopy(BRIEF)
        b["pick"][0] = {"outlet": "MS NOW", "title": "Inviting Russia"}
        self.assertTrue(any("pick" in e for e in build(G20, b)[1]))

    def test_signed_column_is_opinion(self):
        b = copy.deepcopy(BRIEF)
        b["pick"][3] = {"outlet": "Wash. Examiner", "title": "Russia gets the G20 photos"}
        self.assertTrue(any("pick" in e for e in build(G20, b)[1]))

    def test_mark_must_be_verbatim(self):
        self.assertTrue(any("not in the headline" in e for e in errs(marks={"HuffPost": ["Embarrassing Confession"]})))

    def test_number_must_be_in_story(self):
        self.assertTrue(any("'19'" in e for e in errs(event="Trump told 19 leaders he does not respect them.")))

    def test_below_line_must_be_in_report(self):
        b = copy.deepcopy(BRIEF)
        b["arc"][4]["lines"] = ["a 20-foot statue"]
        self.assertTrue(any("not in New York Post" in e for e in build(G20, b)[1]))

    def test_every_headline_shown(self):
        b = copy.deepcopy(BRIEF)
        b["arc"][1]["outlets"] = ["The Hill", "NewsNation"]
        self.assertTrue(any("missing" in e and "Wash. Examiner" in e for e in build(G20, b)[1]))

    def test_narrow_heat_gap_refused(self):
        s = copy.deepcopy(G20)
        for m in s["members"]:
            m["composite"] = min(m["composite"], 1.8)
        self.assertTrue(any("heat gap" in e for e in build(s, BRIEF)[1]))

    def test_banned_words(self):
        b = copy.deepcopy(BRIEF)
        b["arc"][5]["text"] = "Our accurate read."
        self.assertTrue(any("accurate" in e for e in build(G20, b)[1]))


if __name__ == "__main__":
    unittest.main()
