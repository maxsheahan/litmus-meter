import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from litmus_analysis import dashboard


def dash():
    def pg(uid, t0, t1, w):
        return {"uid": uid, "speaker": "host", "role": "interviewer", "t0": t0, "t1": t1, "words": [{"i": 0, "w": w, "t0": t0, "t1": t1}]}
    prov = {"frame": {"head": "OWN ASSERTION", "note": None, "provisional": True}}
    return {"modes": [{"mode": "interviewer", "t0": 0.0}, {"mode": "guest", "t0": 9.0}],
            "pages": [pg("U001", 0.0, 3.0, "a"), pg("U002", 3.0, 6.0, "b"), pg("U003", 6.0, 9.0, "c")],
            "timeline": [{"t": 0.0, "src": 0.0, "interviewer": dict(prov)}, {"t": 6.0, "src": 6.0, "interviewer": dict(prov)}]}


F = [{"uids": ["U001", "U002"], "head": "ADVERSARIAL FRAMING", "chips": ["DIRECT", "SPECIFIC", "BLAMES"], "note": "n1"},
     {"uids": ["U003"], "head": "HEDGED OPINION", "chips": ["DIRECT", "GENERAL", "JUDGMENT"], "note": "n2"}]


class StatementFrames(unittest.TestCase):
    def test_each_statement_move_shows_head_chips_note_from_its_first_word(self):
        out = dashboard.apply_statement_frames(dash(), F)
        fr = {e["t"]: e["interviewer"]["frame"] for e in out["timeline"]}
        self.assertEqual(fr[0.0]["chips"], ["DIRECT", "SPECIFIC", "BLAMES"])
        self.assertEqual(fr[6.0]["head"], "HEDGED OPINION")
        self.assertFalse(fr[6.0].get("provisional"))

    def test_a_statement_nobody_framed_stops_the_build(self):
        with self.assertRaises(ValueError):
            dashboard.apply_statement_frames(dash(), F[:1])

    def test_frame_needs_three_chips_and_a_note(self):
        bad = [dict(F[0], chips=["ONE"]), F[1]]
        with self.assertRaises(ValueError):
            dashboard.apply_statement_frames(dash(), bad)

    def test_a_question_frame_is_never_overwritten(self):
        d = dash()
        d["timeline"][1]["interviewer"] = {"frame": {"head": "LEADING QUESTION", "note": "x", "chips": ["A", "B", "C"]}}
        out = dashboard.apply_statement_frames(d, F)
        self.assertEqual({e["t"]: e["interviewer"]["frame"]["head"] for e in out["timeline"]}[6.0], "LEADING QUESTION")


if __name__ == "__main__":
    unittest.main()
