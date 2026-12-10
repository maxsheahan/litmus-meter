#!/usr/bin/env python3
"""Tests for add_marks.py. Run: python3 -B -m unittest test_add_marks (from pipeline/tools)."""
import json, unittest
from add_marks import add_marks, load_words


def heard(text, t0, dt=0.3):
    return [(w.strip(".,").lower(), round(t0 + i * dt, 2), round(t0 + (i + 1) * dt, 2)) for i, w in enumerate(text.split())]


def spec():
    q = "Did the chips get to China?"
    a1 = "Well, the issue of protecting access is an ongoing challenge for every country."
    a2 = "We work hard every single day to block things from getting there."
    a3 = "I talked to the secretary this morning."
    return {"speaker": "Rubio", "lines": [
        {"speaker": "Host", "text": q, "at": 0.0, "until": 2.0},
        {"speaker": "Rubio", "id": "c1", "text": a1, "at": 3.0, "until": 6.9, "call": "downplaying",
         "tag": {"label": "Selective answer", "kind": "move", "words": "is an ongoing challenge"}},
        {"speaker": "Rubio", "id": "c2", "text": a2, "at": 7.0, "until": 10.6, "call": "downplaying", "tag": None},
        {"speaker": "Rubio", "id": "c3", "text": a3, "at": 11.0, "until": 13.1, "call": "straight", "tag": None}]}, \
        heard(q, 0.0) + heard(a1, 3.0) + heard(a2, 7.0) + heard(a3, 11.0)


class T(unittest.TestCase):
    def test_meter_words_and_pick_are_timed_from_heard_words(self):
        s, W = spec()
        out, rep, pr = add_marks(s, W, {"c2": ["work hard"]})
        self.assertEqual(pr, [])
        m1 = out["lines"][1]["marks"][0]; m2 = out["lines"][2]["marks"][0]
        self.assertEqual((m1["words"], m1["at0"], m1["at1"]), ("is an ongoing challenge", 4.8, 6.0))   # words 7 to 10 of the line
        self.assertEqual((m2["words"], m2["at0"], m2["at1"]), ("work hard", 7.3, 7.9))
        self.assertNotIn("marks", out["lines"][0]); self.assertNotIn("marks", out["lines"][3])
        self.assertNotIn("marks", s["lines"][1])                                                        # input untouched
        self.assertEqual(rep["underlined"], 6)

    def test_a_moved_line_with_no_underline_is_refused(self):
        s, W = spec()
        _, _, pr = add_marks(s, W)
        self.assertTrue(any(p.startswith("c2: called downplaying and has no underline") for p in pr))
        _, _, pr = add_marks(s, W, {"c2": []})
        self.assertTrue(any("empty pick" in p for p in pr))

    def test_words_not_in_caption_and_unknown_line_are_refused(self):
        s, W = spec()
        _, _, pr = add_marks(s, W, {"c2": ["work very hard"], "zz": ["x"]})
        self.assertTrue(any("is not in the caption" in p for p in pr)); self.assertTrue(any("'zz'" in p for p in pr))

    def test_more_than_half_a_sentence_is_refused_and_meter_words_are_cut(self):
        s, W = spec()
        _, _, pr = add_marks(s, W, {"c2": ["We work hard every single day to block"]})
        self.assertTrue(any("max half" in p for p in pr))
        s["lines"][3].update(call="downplaying", tag={"words": "talked to the secretary this morning"})
        out, rep, pr = add_marks(s, W, {"c2": ["work hard"]})
        self.assertEqual(out["lines"][3]["marks"][0]["words"], "secretary this morning")              # 7 words, half = 3
        self.assertTrue(any("cut to their last 3" in r.get("note", "") for r in rep["lines"]))

    def test_total_share_cap(self):
        s, W = spec()
        _, _, pr = add_marks(s, W, {"c1": ["is an ongoing challenge for every"], "c2": ["hard every single day to"], "c3": ["the secretary this"]})
        self.assertTrue(any("max 25%" in p for p in pr))

    def test_second_copy_and_a_corrected_name(self):
        s, W = spec()
        s["lines"][2]["text"] = "We block things, and Nvidia helps us block things from getting there."
        W = [w for w in W if not 7.0 <= w[1] < 11.0] + heard("We block things and in video helps us block things from getting there.", 7.0, 0.25)
        W.sort(key=lambda w: w[1])
        out, _, pr = add_marks(s, W, {"c2": [{"words": "block things", "nth": 2}]})
        self.assertEqual(pr, [])
        self.assertEqual((out["lines"][2]["marks"][0]["at0"], out["lines"][2]["marks"][0]["at1"]), (9.0, 9.5))
        out, _, pr = add_marks(s, W, {"c2": ["Nvidia helps"]})
        self.assertEqual(pr, [])
        self.assertEqual(out["lines"][2]["marks"][0]["at0"], 8.0)                                     # where "and" ends

    def test_unheard_words_are_refused_not_guessed(self):
        s, W = spec()
        _, _, pr = add_marks(s, [w for w in W if w[1] < 7.0], {"c2": ["work hard"]})
        self.assertTrue(any("could not be timed" in p for p in pr))

    def test_a_claim_over_two_captions_needs_one_underline(self):
        s, W = spec()
        s["lines"][3].update(id="c2", call="downplaying", cont=True)
        out, _, pr = add_marks(s, W, {"c2": ["work hard"]})
        self.assertEqual(pr, []); self.assertNotIn("marks", out["lines"][3])
        out, _, pr = add_marks(s, W, {"#3": ["this morning"]})
        self.assertEqual(pr, []); self.assertEqual(out["lines"][3]["marks"][0]["words"], "this morning")

    def test_whisper_json_loader(self):
        j = {"transcription": [{"text": " Well,", "offsets": {"from": 3000, "to": 3300}}, {"text": " the", "offsets": {"from": 3300, "to": 3600}}]}
        self.assertEqual(load_words(j), [("well", 3.0, 3.3), ("the", 3.3, 3.6)])


if __name__ == "__main__":
    unittest.main()
