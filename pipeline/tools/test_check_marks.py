import os, sys, unittest
sys.path.insert(0, os.path.dirname(__file__))
import check_marks as cm

METER = {"lines": [{"text": "We tripled the output.", "at": 90.85, "until": 93.3, "call": "overplaying"},
                   {"text": "We published it fast.", "at": 109.9, "until": 112.84, "call": "downplaying"}]}


class Marks(unittest.TestCase):
    def test_blue_under_a_played_up_line_fails(self):
        d = {"highlights": [{"kind": "downplay", "at": 92.93}], "tally": []}
        self.assertTrue(any("blue" in p for p in cm.problems(d, METER)))

    def test_matching_colours_pass(self):
        d = {"highlights": [{"kind": "overplay", "at": 92.93}, {"kind": "downplay", "at": 111.0}], "tally": []}
        self.assertEqual(cm.problems(d, METER), [])

    def test_highlight_outside_any_line_or_other_kinds_are_not_judged(self):
        d = {"highlights": [{"kind": "downplay", "at": 40.0}, {"kind": "ph", "at": 92.0}, {"kind": "request", "at": 92.0}], "tally": []}
        self.assertEqual(cm.problems(d, METER), [])

    def test_tally_step_against_the_call_fails(self):
        d = {"highlights": [], "tally": [{"t": 0, "up": 0, "down": 0}, {"t": 93.3, "up": 0, "down": 1}]}
        self.assertTrue(any("tally rose" in p for p in cm.problems(d, METER)))

    def test_tally_step_with_the_call_passes(self):
        d = {"highlights": [], "tally": [{"t": 0, "up": 0, "down": 0}, {"t": 93.3, "up": 1, "down": 0}]}
        self.assertEqual(cm.problems(d, METER), [])

    def test_loud_fake_news_dismissal_called_up_fails(self):
        m = {"lines": [{"text": "Stop quoting fake news.", "at": 90.85, "until": 93.3, "call": "overplaying"}]}
        out = cm.problems({"highlights": [], "tally": []}, m)
        self.assertTrue(any("played DOWN" in p for p in out))

    def test_fake_news_dismissal_called_down_passes(self):
        m = {"lines": [{"text": "Stop quoting fake news.", "at": 90.85, "until": 93.3, "call": "downplaying"}]}
        self.assertEqual(cm.problems({"highlights": [{"kind": "downplay", "at": 92.93}], "tally": []}, m), [])


if __name__ == "__main__":
    unittest.main()


def test_every_underline_must_be_a_meter_mark():
    """Massie lesson 3: a highlight outside the meter's marks fails; a spec without meter_marks is not judged."""
    import check_marks as cm
    words = [{"i": i, "w": w, "t0": i * 0.5, "t1": i * 0.5 + 0.4} for i, w in enumerate("it was never about the money at all".split())]
    dash = {"pages": [{"words": words}], "highlights": [{"w0": 3, "w1": 5, "kind": "downplay", "at": 3.0}],
            "meter_marks": [{"at0": 1.5, "at1": 2.9}]}
    assert cm.mark_range_problems(dash) == []
    dash["highlights"].append({"w0": 0, "w1": 1, "kind": "overplay", "at": 1.0})      # a hand-picked underline
    assert "not inside any meter mark" in cm.mark_range_problems(dash)[0]
    dash["highlights"].append({"w0": 0, "w1": 1, "kind": "fallacy", "at": 1.0})       # other kinds are not marks
    assert len(cm.mark_range_problems(dash)) == 1
    del dash["meter_marks"]
    assert cm.mark_range_problems(dash) == []


def test_badge_may_not_precede_its_mark_word():
    """Massie lesson 18: the PLAYED UP badge showed ~0.5 s before the word."""
    import check_marks as cm
    tl = lambda t: [{"t": t, "guest": {"ph": {"unit": "M1"}, "emphasis": {"direction": "overplay"}}}]
    dash = {"meter_marks": [{"at0": 10.0, "at1": 10.6, "line": 1}], "timeline": tl(9.5)}
    assert "before its first mark word" in cm.badge_problems(dash)[0]
    assert cm.badge_problems(dict(dash, timeline=tl(9.95))) == []
    assert cm.badge_problems(dict(dash, timeline=tl(11.0))) == []
    stale = [{"t": 9.0, "guest": {"ph": {"unit": "M1"}, "emphasis": {"direction": "overplay", "stale": True}}}]
    assert cm.badge_problems(dict(dash, timeline=stale)) == []
