"""Tests for story_data.py (deep-dive video data). Run: python3 -m unittest test_story_data (from pipeline/tools)."""
import unittest
from story_data import build, outlet, is_opinion


def story():
    m = lambda key, name, heat, title, how="Plain report.", markers=(), aid=1, **kw: dict(
        articleId=aid, outletKey=key, outletName=name, sourceLean="center", title=title, composite=heat, howItWasTold=how,
        excerpt={"markers": [dict(text=t, intensity=i) for t, i in markers]}, **kw)
    return {"slug": "s", "eventStatement": "The Senate voted 82-14 on Friday to fund the government through March 19.",
            "assessment": {"text": "Senate leader John Thune and Speaker Mike Johnson split. Rick Scott held the vote. Democrats take over Jan. 3."},
            "members": [m("nbc", "NBC News", 1.0, "Senate votes to avert a shutdown", aid=1),
                        m("fox", "Fox News — Politics", 2.5, "Senate blasts through infighting", aid=2),
                        m("fox2", "Fox News — Politics", 1.2, "Second Fox report", aid=5),
                        m("reason", "Reason", 4.6, "The War Won't End", how="Opinion column that presses verdicts.",
                          markers=[("absurd and irresponsible.", 4), ("Budgeting in three-month increments is absurd and irresponsible.", 4), ("meh", 2)], aid=3),
                        m("post", "New York Post", 1.5, "Senate passes stopgap", aid=4, underplay={"how": ["It passed without drama."]})],
            "underplayRead": {"playedDown": 1, "judged": 5},
            "readersEye": {"outlet": "New York Post", "articleId": 4, "think": "long think", "know": "Rick Scott held up the vote.", "knowFrom": "The Hill and Fox News"}}


def brief(**kw):
    b = {"headline": "Senate averts a shutdown to March 19", "people": [{"name": "John Thune"}, {"name": "Rick Scott"}],
         "facts": [{"big": "82-14", "text": "Senate passes it"}, {"big": "March 19", "text": "funded until then"}],
         "next": {"big": "Jan. 3", "text": "Democrats take over", "why": "They must fund the government by March 19."}}
    b.update(kw); return b


class T(unittest.TestCase):
    def test_ok(self):
        d, e = build(story(), brief())
        self.assertEqual(e, [])
        self.assertEqual(len(d["outlets"]), 4)  # one dot per outlet: Fox's hottest report
        self.assertEqual([o["heat"] for o in d["outlets"] if o["name"] == "Fox News"], [2.5])
        self.assertEqual(d["hot"]["line"], "Budgeting in three-month increments is absurd and irresponsible.")
        self.assertTrue(d["hot"]["opinion"])
        self.assertEqual((d["two"]["a"]["outlet"], d["two"]["b"]["outlet"]), ("Fox News", "NBC News"))  # opinion left out
        self.assertEqual(d["played"]["think"], "“It passed without drama.”")
        self.assertEqual(d["played"]["label"], "1 OF 5 REPORTS PLAYED IT DOWN")

    def test_saga_count_matches_page(self):
        st = story(); st["sagaRead"] = {"playedDown": 15, "judged": 38, "stories": 4}
        d, e = build(st, brief())
        self.assertEqual(e, [])
        self.assertEqual(d["played"]["label"], "15 OF 38 REPORTS PLAYED IT DOWN")

    def test_next_needs_why_and_present_tense(self):
        _, e = build(story(), brief(next={"big": "Jan. 3", "text": "Democrats take over"}))
        self.assertTrue(any("next.why" in x for x in e))
        _, e = build(story(), brief(next={"big": "Jan. 3", "text": "Democrats were set to take over", "why": "They must fund the government by March 19."}))
        self.assertEqual(e, [])  # "were set to" is fine; only "was set to" style past phrasing is flagged
        _, e = build(story(), brief(next={"big": "Jan. 3", "text": "The vote was set to happen", "why": "Democrats take over."}))
        self.assertTrue(any("tense" in x for x in e))

    def test_one_fact_only_when_clip_or_word_carries_it(self):
        one = [{"big": "82-14", "text": "Senate passes it"}]
        _, e = build(story(), brief(facts=one))
        self.assertTrue(any("2 to 4 facts" in x for x in e))
        _, e = build(story(), brief(facts=one, loaded_word={"word": "stopgap", "by": "John Thune"},
                                    terms=[{"word": "stopgap", "means": "a short-term funding bill"}]))
        self.assertFalse(any("facts" in x for x in e))

    def test_number_not_in_story(self):
        _, e = build(story(), brief(facts=[{"big": "4 hours", "text": "to spare"}, {"big": "82-14", "text": "x"}]))
        self.assertTrue(any("'4'" in x for x in e))

    def test_person_not_in_story(self):
        _, e = build(story(), brief(people=[{"name": "Chuck Schumer"}]))
        self.assertTrue(any("Schumer" in x for x in e))

    def test_mark_must_be_verbatim(self):
        _, e = build(story(), brief(two_marks={"A": ["blasted"]}))
        self.assertTrue(any("two_marks" in x for x in e))

    def test_banned_word_and_numbering(self):
        _, e = build(story(), brief(next={"big": "1.", "text": "accurate"}))
        self.assertTrue(any("accurate" in x for x in e))

    def test_played_think_must_be_report_words(self):
        _, e = build(story(), brief(played_think="It was a breeze."))
        self.assertTrue(any("played_think" in x for x in e))
        _, e = build(story(), brief(played_think="passed without drama"))
        self.assertEqual(e, [])

    def test_names(self):
        self.assertEqual(outlet("BBC News — US & Canada"), "BBC News")
        self.assertEqual(outlet("Washington Examiner"), "Wash. Examiner")
        self.assertTrue(is_opinion({"howItWasTold": "Opinion column that ..."}))
        self.assertFalse(is_opinion({"howItWasTold": "Plain report of the vote."}))


if __name__ == "__main__":
    unittest.main()
