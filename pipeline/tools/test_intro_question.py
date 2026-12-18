import json, os, tempfile, unittest
import check_spotlight as cs


def run_dir(host):
    d = tempfile.mkdtemp()
    json.dump({"lines": [{"speaker": "John Kennedy", "text": host}, {"speaker": "Howard Lutnick", "id": "lutnick-1", "text": "No."}]},
              open(os.path.join(d, "spec-v1.json"), "w"))
    return d


HOST = "I think, Mr. Secretary, that you're really hurting the President of the United States. And I think you're hurting your country."


class IntroQuestion(unittest.TestCase):
    def test_did_they_answer_still_needs_a_question_mark(self):
        ok, _ = cs.intro_question("did-they-answer", {"asked": "You're really hurting the President of the United States?"}, run_dir(HOST))
        self.assertTrue(ok)
        ok, _ = cs.intro_question("did-they-answer", {"asked": "You're really hurting the President of the United States."}, run_dir(HOST))
        self.assertFalse(ok)

    def test_no_question_takes_the_askers_own_words_under_a_label(self):
        d = {"asked": "you're really hurting the President of the United States. And I think you're hurting your country.", "no_question": True, "said": "Kennedy said:"}
        self.assertTrue(cs.intro_question("did-they-answer", d, run_dir(HOST))[0])

    def test_no_question_refuses_words_the_asker_never_said_or_a_missing_label(self):
        bad = {"asked": "Did you refuse to list Megaspeed for months?", "no_question": True, "said": "Kennedy said:"}
        self.assertFalse(cs.intro_question("did-they-answer", bad, run_dir(HOST))[0])
        nolabel = {"asked": "you're really hurting the President of the United States", "no_question": True}
        self.assertFalse(cs.intro_question("did-they-answer", nolabel, run_dir(HOST))[0])


if __name__ == "__main__":
    unittest.main()
