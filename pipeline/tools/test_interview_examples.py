"""The interview one-shots and anti-patterns stay wired into the Producer (Max 2026-12-19: "we need to add one-shots and
anti-patterns to this skill"). Run: python3 -B -m unittest test_interview_examples"""
import os, unittest
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


class T(unittest.TestCase):
    def test_files_exist_and_producer_reads_them_first(self):
        prod = open(os.path.join(R, "prompts", "producer.md")).read()
        for f in ("interview-good.md", "interview-bad.md"):
            self.assertTrue(os.path.isfile(os.path.join(R, "examples", f)), f)
            self.assertIn("pipeline/examples/" + f, prod)
        self.assertLess(prod.index("interview-good.md"), prod.index("0. **Source gate"))

    def test_text_only_means_no_narrator(self):
        bad = open(os.path.join(R, "examples", "interview-bad.md")).read()
        self.assertIn("NO NARRATOR VOICE", bad)


if __name__ == "__main__":
    unittest.main()
