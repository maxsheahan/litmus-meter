import copy
import unittest

from stack_statements import apply, check, verify

SPEC = {"clip_seconds": 20.0,
        "pages": [{"speaker": "host", "words": [{"w": w} for w in "I think you're hurting the President. And the country.".split()]}],
        "timeline": [{"t": 0.0, "src": 0.0, "guest": None, "interviewer": {"frame": {"head": "LISTENING"}}, "question": None, "qtag": None},
                     {"t": 12.0, "src": 12.0, "guest": {"x": 1}, "interviewer": {"ledger": {}}, "question": None, "qtag": None}]}
ST = [{"at": 5.0, "quote": "you're hurting the President", "tags": ["A", "B", "C"], "head": "H", "chips": ["X"], "note": "n"}]


class Stack(unittest.TestCase):
    def test_stage_reaches_later_guest_state(self):
        s = apply(copy.deepcopy(SPEC), ST)
        self.assertEqual([e["t"] for e in s["timeline"]], [0.0, 5.0, 12.0])
        self.assertEqual(s["timeline"][2]["interviewer"]["frame"]["note"], "n")
        self.assertEqual(s["timeline"][2]["qtag"], ["A", "B", "C"])
        self.assertEqual(s["timeline"][0]["interviewer"]["frame"]["head"], "LISTENING")
        self.assertEqual(verify(s, ST), [])

    def test_until_hands_back_to_the_analysis(self):
        spec = copy.deepcopy(SPEC)
        spec["timeline"].append({"t": 15.0, "src": 15.0, "guest": None, "interviewer": {"frame": {"head": "Q", "note": "own"}}, "question": "real", "qtag": ["x"]})
        st = [dict(ST[0], until=15.0)]
        s = apply(spec, st)
        self.assertEqual(s["timeline"][2]["interviewer"]["frame"]["note"], "n")  # the 12 s state
        self.assertEqual(s["timeline"][3]["question"], "real")
        self.assertEqual(verify(s, st), [])

    def test_paraphrase_fails(self):
        bad = [dict(ST[0], quote="you hurt the President")]
        self.assertTrue(any("verbatim" in e for e in check(SPEC, bad)))

    def test_long_note_and_two_tags_fail(self):
        bad = [dict(ST[0], note="x" * 91, tags=["A", "B"])]
        self.assertEqual(len(check(SPEC, bad)), 2)


if __name__ == "__main__":
    unittest.main()
