"""Tests for ruling_lint.py. Run: python3 -m unittest test_ruling_lint (from pipeline/tools)."""
import json, os, subprocess, sys, tempfile, unittest
from ruling_lint import lint, load_rulings, strings, GLOBAL

HERE = os.path.dirname(os.path.abspath(__file__))
ONE_SPEECH = [{"phrase": "one speech", "why": "Max 12-15: one dinner, two stories"}]


class T(unittest.TestCase):
    def test_g20_v3_line_b7_is_caught(self):
        # The exact miss from 2026-12-15: v3 rendered with this line after the ruling.
        lines = {"b7": "Seven headlines, one speech, from one point oh to four point eight."}
        bad = lint(ONE_SPEECH, (("voice-lines.json", w, t) for w, t in strings(lines)))
        self.assertEqual(len(bad), 1)
        self.assertIn("b7", bad[0])

    def test_case_quotes_and_spaces_ignored(self):
        self.assertTrue(lint(ONE_SPEECH, [("f", "x", "ONE  Speech.")]))
        self.assertTrue(lint([{"phrase": "don't respect"}], [("f", "x", "Don’t respect")]))

    def test_clean_text_passes(self):
        self.assertEqual(lint(ONE_SPEECH, [("f", "x", "One dinner. Seven headlines.")]), [])

    def test_global_rulings_load(self):
        phrases = [b["phrase"] for b in load_rulings([GLOBAL])]
        self.assertIn("litmustimes.com", phrases)

    def test_a_quote_max_turned_down_is_refused_in_every_video(self):
        # 12-29: the quote he called opaque in the morning came back in that evening's video.
        said = {"beats": [{"line": "“Did we find a statement, somewhere along the line?”"}, {"line": "Did we find a statement somewhere? No."}]}
        self.assertEqual(len(lint(load_rulings([GLOBAL]), (("p.json", w, t) for w, t in strings(said)))), 2)
        self.assertEqual(lint(load_rulings([GLOBAL]), [("p.json", "x", "We may go all the way.")]), [])

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            r, good, bad = (os.path.join(d, n) for n in ("rulings.json", "good.json", "bad.json"))
            json.dump({"banned": ONE_SPEECH}, open(r, "w"))
            json.dump({"b1": "One dinner."}, open(good, "w"))
            json.dump({"b1": "One speech."}, open(bad, "w"))
            run = lambda f: subprocess.run([sys.executable, os.path.join(HERE, "ruling_lint.py"), "--rulings", r, f],
                                           capture_output=True, text=True)
            self.assertEqual(run(good).returncode, 0)
            self.assertEqual(run(bad).returncode, 1)


if __name__ == "__main__":
    unittest.main()
