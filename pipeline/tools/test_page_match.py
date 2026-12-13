"""Tests for page_match.py (pre-upload page check). Run: python3 -m unittest test_page_match (from pipeline/tools)."""
import unittest
from page_match import check, words

STORY = {"phMin": 1.0, "phMax": 4.6, "outletCount": 3, "underplayRead": {"playedDown": 1, "judged": 3},
         "sagaRead": {"playedDown": 15, "judged": 38, "stories": 4}}
DATA = {"outlets": [{"heat": 1.0}, {"heat": 2.5}, {"heat": 4.6}], "played": {"label": "15 OF 38 REPORTS PLAYED IT DOWN"}}
THUMB = {"headline": "Shutdown *stopgap*", "tally": "_15 of 38_ played it down", "heat": {"dots": [4.6, 1.0, 2.5]}}
PKG = {"title": "Daily Deep Dive: Shutdown stopgap | Thune", "social_text": "Daily Deep Dive: Shutdown stopgap | Thune\n15 of 38 reports played it down. Heat 1.0 to 4.6.\nx"}
LINES = [{"seg": "s2", "text": "Three outlets covered it."}, {"seg": "s4", "text": "Across the fight, fifteen of thirty-eight reports played it down."}]


class T(unittest.TestCase):
    def test_words(self):
        self.assertEqual((words(15), words(38), words(7)), ("fifteen", "thirty-eight", "seven"))

    def test_match_passes(self):
        self.assertEqual(check(STORY, DATA, THUMB, PKG, LINES), [])

    def test_story_only_count_fails_when_page_sums_saga(self):
        d = dict(DATA, played={"label": "1 OF 3 REPORTS PLAYED IT DOWN"})
        self.assertTrue(any("label" in e for e in check(STORY, d, THUMB, PKG, LINES)))

    def test_narrated_outlet_count_must_match(self):
        l = [{"seg": "s2", "text": "Seven outlets covered it."}, LINES[1]]
        self.assertTrue(any("outlets" in e for e in check(STORY, DATA, THUMB, PKG, l)))

    def test_abstract_title_fails(self):
        p = dict(PKG, title="How three outlets told the deal")
        self.assertTrue(any("Daily Deep Dive" in e for e in check(STORY, DATA, THUMB, p, LINES)))

    def test_one_face_thumbnail_passes(self):  # 2026-12-13 layout: no tally, no heat lane
        t = {"layout": "deepdive", "words": "Senate passes *the stopgap*", "panels": [{"photo": "a.jpg", "name": "THUNE"}]}
        self.assertEqual(check(STORY, DATA, t, PKG, LINES), [])

    def test_thumbnail_face_must_be_named_in_title(self):
        t = {"layout": "deepdive", "words": "Senate passes *the stopgap*", "panels": [{"photo": "a.jpg", "name": "SCHUMER"}]}
        self.assertTrue(any("SCHUMER" in e for e in check(STORY, DATA, t, PKG, LINES)))


if __name__ == "__main__":
    unittest.main()
