#!/usr/bin/env python3
"""Tests for seven_data.py (ONE <EVENT>. SEVEN HEADLINES.). Fixture: the Dec 12 Senate stopgap story, the episode Max
named "ONE VOTE. SEVEN HEADLINES." (2026-12-15). Run: python3 pipeline/tools/test_seven_data.py"""
import copy, json, os, sys, unittest

sys.path.insert(0, os.path.dirname(__file__))
from seven_data import build  # noqa: E402

STORY = json.load(open(os.path.join(os.path.dirname(__file__), "fixtures", "seven-stopgap-story.json")))
BRIEF = {"noun": "vote", "event": "The Senate passed the stopgap 82-14 and averted a shutdown.",
         "marks": {"Fox News": ["blasts through infighting"]}}


class SevenData(unittest.TestCase):
    def test_reference_episode(self):
        d, errs = build(STORY, BRIEF)
        self.assertEqual(errs, [])
        self.assertEqual(len(d["heads"]), 7)
        self.assertEqual(d["one"], "ONE VOTE.")
        heats = [h["heat"] for h in d["heads"]]
        self.assertEqual(heats, sorted(heats))  # calmest first, builds to the hottest
        self.assertEqual(d["heads"][0]["outlet"], "NBC News")
        self.assertEqual(d["heads"][-1]["outlet"], "Reason")
        titles = {m["title"] for m in STORY["members"]}
        self.assertTrue(all(h["title"] in titles for h in d["heads"]))  # verbatim

    def test_mark_must_be_verbatim(self):
        b = copy.deepcopy(BRIEF); b["marks"] = {"Fox News": ["blasted through"]}
        self.assertTrue(any("not in the headline" in e for e in build(STORY, b)[1]))

    def test_number_must_be_in_story(self):
        b = copy.deepcopy(BRIEF); b["event"] = "The Senate passed the stopgap 81-14."
        self.assertTrue(any("'81'" in e for e in build(STORY, b)[1]))

    def test_fewer_than_seven_outlets_refused(self):
        s = copy.deepcopy(STORY); s["members"] = s["members"][:6]
        self.assertTrue(any("needs seven" in e for e in build(s, BRIEF)[1]))

    def test_more_than_seven_keeps_calmest_and_hottest(self):
        s = copy.deepcopy(STORY)
        for i, h in enumerate((2.0, 3.1, 1.2)):
            s["members"].append({"articleId": f"x{i}", "outletName": f"Outlet {i}", "title": f"Headline {i}", "composite": h,
                                 "sourceLean": "left"})
        d, errs = build(s, BRIEF)
        self.assertEqual(errs, [])
        self.assertEqual(len(d["heads"]), 7)
        self.assertEqual(d["heads"][0]["heat"], 1.0)
        self.assertEqual(d["heads"][-1]["heat"], 4.6)

    def test_narrow_heat_gap_refused(self):
        s = copy.deepcopy(STORY)
        for m in s["members"]:
            m["composite"] = min(m["composite"], 1.8)
        self.assertTrue(any("heat gap" in e for e in build(s, BRIEF)[1]))

    def test_banned_words(self):
        b = copy.deepcopy(BRIEF); b["sum"] = "Our accurate read."
        self.assertTrue(any("accurate" in e for e in build(STORY, b)[1]))

    def test_news_report_beats_opinion_for_an_outlet(self):
        s = copy.deepcopy(STORY)
        s["members"].append({"articleId": "op", "outletName": "Fox News — Opinion", "title": "An opinion headline", "composite": 4.9,
                             "sourceLean": "right", "howItWasTold": "Opinion column arguing..."})
        d, _ = build(s, BRIEF)
        fox = next(h for h in d["heads"] if h["outlet"] == "Fox News")
        self.assertFalse(fox["opinion"])


if __name__ == "__main__":
    unittest.main()
