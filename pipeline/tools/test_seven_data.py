#!/usr/bin/env python3
"""Tests for seven_data.py (ONE <EVENT>. SEVEN HEADLINES.). Fixture: the Dec 12 Senate stopgap story, the episode Max
named "ONE VOTE. SEVEN HEADLINES." (2026-12-15). Run: python3 pipeline/tools/test_seven_data.py"""
import copy, json, os, sys, unittest

sys.path.insert(0, os.path.dirname(__file__))
from seven_data import build  # noqa: E402

STORY = json.load(open(os.path.join(os.path.dirname(__file__), "fixtures", "seven-stopgap-story.json")))
WITH_AP = copy.deepcopy(STORY)
WITH_AP["members"].append({"articleId": "ap", "outletName": "AP", "title": "Senate sends stopgap to Trump", "composite": 1.2,
                           "sourceLean": "center"})
BRIEF = {"noun": "vote", "event": "The Senate passed the stopgap 82-14 and averted a shutdown.",
         "marks": {"Fox News": ["blasts through infighting"]}}


class SevenData(unittest.TestCase):
    def test_reference_episode_fails_news_only(self):
        # Reason's piece is an opinion column; with news only the Dec 12 story has six outlets (Max 2026-12-15)
        self.assertTrue(any("needs seven" in e for e in build(STORY, BRIEF)[1]))

    def test_news_seven(self):
        d, errs = build(WITH_AP, BRIEF)
        self.assertEqual(errs, [])
        self.assertEqual(len(d["heads"]), 7)
        self.assertEqual(d["one"], "ONE VOTE.")
        heats = [h["heat"] for h in d["heads"]]
        self.assertEqual(heats, sorted(heats))  # calmest first
        self.assertNotIn("Reason", [h["outlet"] for h in d["heads"]])
        titles = {m["title"] for m in WITH_AP["members"]}
        self.assertTrue(all(h["title"] in titles for h in d["heads"]))  # verbatim

    def test_mark_must_be_verbatim(self):
        b = copy.deepcopy(BRIEF); b["marks"] = {"Fox News": ["blasted through"]}
        self.assertTrue(any("not in the headline" in e for e in build(WITH_AP, b)[1]))

    def test_number_must_be_in_story(self):
        b = copy.deepcopy(BRIEF); b["event"] = "The Senate passed the stopgap 81-14."
        self.assertTrue(any("'81'" in e for e in build(WITH_AP, b)[1]))

    def test_fewer_than_seven_outlets_refused(self):
        s = copy.deepcopy(WITH_AP); s["members"] = s["members"][:6]
        self.assertTrue(any("needs seven" in e for e in build(s, BRIEF)[1]))

    def test_more_than_seven_keeps_calmest_and_hottest(self):
        s = copy.deepcopy(WITH_AP)
        for i, h in enumerate((2.0, 3.1, 1.2)):
            s["members"].append({"articleId": f"x{i}", "outletName": f"Outlet {i}", "title": f"Headline {i}", "composite": h,
                                 "sourceLean": "left"})
        d, errs = build(s, BRIEF)
        self.assertEqual(errs, [])
        self.assertEqual(len(d["heads"]), 7)
        self.assertEqual(d["heads"][0]["heat"], 1.0)
        self.assertEqual(d["heads"][-1]["heat"], 3.1)

    def test_narrow_heat_gap_refused(self):
        s = copy.deepcopy(WITH_AP)
        for m in s["members"]:
            m["composite"] = min(m["composite"], 1.8)
        self.assertTrue(any("heat gap" in e for e in build(s, BRIEF)[1]))

    def test_banned_words(self):
        b = copy.deepcopy(BRIEF); b["sum"] = "Our accurate read."
        self.assertTrue(any("accurate" in e for e in build(WITH_AP, b)[1]))

    def test_opinion_never_counts(self):
        s = copy.deepcopy(WITH_AP)
        s["members"].append({"articleId": "op", "outletName": "Fox News — Opinion", "title": "An opinion headline", "composite": 4.9,
                             "sourceLean": "right", "howItWasTold": "Opinion column arguing..."})
        d, _ = build(s, BRIEF)
        self.assertNotIn("An opinion headline", [h["title"] for h in d["heads"]])

if __name__ == "__main__":
    unittest.main()
