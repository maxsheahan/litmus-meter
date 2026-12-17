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
