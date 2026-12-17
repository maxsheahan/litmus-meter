import json, os, sys, unittest
sys.path.insert(0, os.path.dirname(__file__))
import punct

HERE = os.path.dirname(__file__)


def pg(role, text, t0=0.0, spk=None):
    return {"role": role, "speaker": spk or role, "t0": t0, "t1": t0 + 1, "words": [{"w": w} for w in text.split()]}


class Punct(unittest.TestCase):
    def test_good_turns_pass(self):
        self.assertEqual(punct.problems([pg("interviewer", "Did you ignore the president?"), pg("guest", "No. That is false.", 2)]), [])

    def test_turn_without_terminal_punctuation_fails(self):
        self.assertTrue(any("no . ? or !" in p for p in punct.problems([pg("guest", "No that is false")])))

    def test_turn_spanning_pages_is_judged_at_its_end(self):
        pages = [pg("guest", "I said no and"), pg("guest", "that is false.", 2)]
        self.assertEqual(punct.problems(pages), [])

    def test_when_clause_statement_is_not_a_question(self):
        p = punct.problems([pg("interviewer", "When the rule was finally issued, you put out a press release.")])
        self.assertEqual(p, [])

    def test_when_did_question_with_a_period_still_fails(self):
        p = punct.problems([pg("interviewer", "When did you delay the rule.")])
        self.assertTrue(any("reads as a question" in x for x in p))

    def test_question_with_a_period_fails(self):
        p = punct.problems([pg("interviewer", "Did you ignore the president.")])
        self.assertTrue(any("reads as a question" in x for x in p))

    def test_a_guest_sentence_that_opens_like_a_question_is_a_statement(self):
        self.assertEqual(punct.problems([pg("guest", "What I said is true.")]), [])

    def test_a_label_with_a_colon_is_not_a_question(self):
        self.assertEqual(punct.line_problems("What comes next: Vance is weighing a run."), [])

    def test_long_run_on_fails(self):
        self.assertTrue(any("sentence end" in p for p in punct.problems([pg("guest", " ".join(["word"] * 45) + ".")])))

    def test_ack_pages_are_skipped(self):
        a = pg("guest", "mm"); a["ack"] = True
        self.assertEqual(punct.problems([a]), [])

    def test_line_problems(self):
        self.assertEqual(punct.line_problems("Seven headlines, one story."), [])
        self.assertTrue(punct.line_problems("Seven headlines, one story"))
        self.assertTrue(punct.line_problems("Why did it happen."))
        self.assertEqual(punct.line_problems("Why did it happen?"), [])

    def test_apply_copies_punctuation_and_keeps_letters(self):
        pages = [pg("interviewer", "so i want to ask did you decide"), pg("guest", "no that is false", 2)]
        n = punct.apply(pages, "So, I want to ask: did you decide? No. That is false.")
        self.assertGreater(n, 3)
        txt = " ".join(w["w"] for p in pages for w in p["words"])
        self.assertEqual(txt, "So, I want to ask: did you decide? No. That is false.")
        self.assertEqual(punct.problems(pages), [])

    def test_which_statement_opener_is_not_a_question(self):
        self.assertFalse(punct._question_shaped("Which is the fancy DC way of saying it was your job and you refused to do it."))
        self.assertTrue(punct._question_shaped("Which is it?"))

    def test_real_unpunctuated_spec_fails(self):
        f = os.path.join(HERE, "..", "shorts", "fixtures", "dash-spec-bessent.json")
        self.assertTrue(punct.problems(json.load(open(f))["pages"]))


if __name__ == "__main__":
    unittest.main()
