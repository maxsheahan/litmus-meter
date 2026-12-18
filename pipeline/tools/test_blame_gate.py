"""Blame is a duck (Max 2026-12-18). Run: cd pipeline/tools && python3 -m unittest test_blame_gate"""
import copy, json, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blame_gate as B

ASKED = "if your department has done such a swell job of enforcing our export control laws, then how did the Communist Party of China get this many NVIDIA advanced chips?"


def L(i, text, call="straight", chips=None):
    return {"id": f"lutnick-{i}", "speaker": "Howard Lutnick", "text": text, "claim": True, "call": call, "chips": chips or []}


# the 12-17 Kennedy "Biden ate your homework" lines, calls as the meter gave them
KENNEDY = {"speaker": "Howard Lutnick", "asked": ASKED, "answer_row": {"ducked": 0, "answered": []},
           "card": {"columns": [{"speaker": "Howard Lutnick", "answers": {"ducked": 0, "asked": 7}}]},
           "lines": [L(1, "Incredibly, the Biden administration approved an H-800 chip, which was basically 50% of the best chip in the world."),
                     L(2, "So you could buy two and you'd have the same power without a license and unlimited sales."),
                     L(3, "And then they approved an H-20 chip, which had the second most memory in the world."),
                     L(4, "And they sold a million and a half of those without a license to China.", "downplaying"),
                     L(5, "And that is the core driver of the compute in China.", "downplaying"),
                     L(6, "Well, I don't know why they were star struck by Jensen Huang. This department was not.", "downplaying"),
                     L(7, "These are facts. Okay? These are facts.")]}


class BlameGate(unittest.TestCase):
    def test_the_kennedy_lines_fail(self):
        a = B.analyse(KENNEDY)
        self.assertEqual(a["missing"], ["lutnick-1", "lutnick-2", "lutnick-3"])   # Max: "like 3 lines is straight. That should be ducks."
        self.assertEqual(len(B.problems(KENNEDY)), 3)

    def test_played_down_lines_keep_their_call(self):
        s = copy.deepcopy(KENNEDY); B.apply(s)
        self.assertEqual([l["call"] for l in s["lines"][3:6]], ["downplaying"] * 3)
        self.assertTrue(all(not B._ducked(l) for l in s["lines"][3:]))

    def test_apply_ducks_them_and_the_counts(self):
        s = copy.deepcopy(KENNEDY); B.apply(s)
        self.assertEqual(B.problems(s), [])
        self.assertEqual(s["answer_row"]["ducked"], 3)
        self.assertEqual(s["card"]["columns"][0]["answers"]["ducked"], 3)

    def test_the_own_office_line_ends_the_run(self):
        a = B.analyse(KENNEDY)
        self.assertNotIn("lutnick-7", a["run"])

    def test_a_question_about_someone_else_is_not_gated(self):
        s = copy.deepcopy(KENNEDY); s["asked"] = "What did the Biden administration approve for China?"
        self.assertEqual(B.problems(s), [])

    def test_no_blame_no_flag(self):
        s = copy.deepcopy(KENNEDY)
        s["lines"] = [L(1, "We licensed no H-200 chips to China."), L(2, "That is the record.")]
        self.assertEqual(B.problems(s), [])

    def test_blame_with_his_own_account_goes_to_review(self):
        s = copy.deepcopy(KENNEDY)
        s["lines"] = [L(1, "Biden approved it, but we shut that down when I arrived.")]
        self.assertEqual(B.problems(s), [])
        self.assertEqual(B.analyse(s)["review"], ["lutnick-1"])


if __name__ == "__main__":
    unittest.main()
