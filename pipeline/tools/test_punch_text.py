"""Punchlines in the words around a video (Max 2026-12-18): title, caption line 1, description line 2. Run: python3 -m unittest test_punch_text."""
import json, os, subprocess, sys, tempfile, unittest

import punch_text, upload_youtube

HERE = os.path.dirname(os.path.abspath(__file__))
SAID = "Jeffries: Biden ate your homework and you want credit. Trump: He didn't father this child, but he's got to raise it."
GOOD = {
    "title": 'Jeffries and Trump: "Biden ate your homework"',
    "social_text": 'Jeffries to Trump: "Biden ate your homework"\n2 of 3 claims played up.\nhttps://litmusreport.com/',
    "description": 'https://litmusreport.com/\n"He didn\'t father this child... but he\'s got to raise it", said Trump.\n#LITMUS',
    "tags": ["news"], "transcript": "said.txt",
}


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        open(os.path.join(self.d, "said.txt"), "w").write(SAID)

    def bad(self, **kw):
        pkg = dict(GOOD, **kw)
        return punch_text.package_problems(pkg, self.d)

    def test_quotes_from_the_transcript_pass(self):
        self.assertEqual(self.bad(), [])

    def test_a_summary_title_fails(self):
        b = self.bad(title="Jeffries and Trump clash over Biden's record")
        self.assertTrue(any("title" in x and "no quoted line" in x for x in b), b)

    def test_a_made_up_quote_fails(self):
        b = self.bad(title='Jeffries: "Biden did your homework for you"')
        self.assertTrue(any("not word for word" in x for x in b), b)

    def test_a_fragment_under_three_words_fails(self):
        self.assertTrue(any("fewer than 3" in x for x in self.bad(title='Jeffries to Trump: "your homework"')))

    def test_social_line_one_is_checked_not_the_rest(self):
        b = self.bad(social_text="Jeffries and Trump argue about Biden\n2 of 3 claims played up.\nhttps://litmusreport.com/")
        self.assertTrue(any(x.startswith("punchline: social_text") for x in b), b)

    def test_description_line_one_is_the_link_so_line_two_is_judged(self):
        b = self.bad(description="https://litmusreport.com/\nWatch Jeffries and Trump on Biden.\n#LITMUS")
        self.assertTrue(any(x.startswith("punchline: description") for x in b), b)
        self.assertTrue(any("no line to check" in x for x in self.bad(description="https://litmusreport.com/")))

    def test_quotes_with_no_transcript_fail(self):
        pkg = {k: v for k, v in GOOD.items() if k != "transcript"}
        self.assertTrue(any("no \"transcript\"" in x for x in punch_text.package_problems(pkg, self.d)))

    def test_a_hook_needs_a_why_and_may_not_read_as_a_summary(self):
        ok = {"title": {"kind": "hook", "why": "the dodge in four words"}}
        self.assertEqual(self.bad(title="Jeffries v Trump: Biden ate your homework", punch=ok), [])
        self.assertTrue(any("needs punch.title.why" in x for x in self.bad(title="Jeffries v Trump: homework", punch={"title": {"kind": "hook"}})))
        for summary in ("Trump tells Jeffries about Biden", "Making the President look bad", "How Trump answered Jeffries"):
            b = self.bad(title=summary, punch=ok)
            self.assertTrue(any("reads as a summary" in x for x in b), (summary, b))

    def test_maxs_waiver_covers_the_package(self):
        self.assertEqual(self.bad(title="A summary", punch_waiver={"quote": "ship it as is", "by": "Max"}), [])
        self.assertNotEqual(self.bad(title="A summary", punch_waiver={"quote": "", "by": "Max"}), [])
        self.assertNotEqual(self.bad(title="A summary", punch_waiver={"quote": "ok", "by": "Claude"}), [])

    def test_cli_exits_one_with_the_reasons(self):
        p = os.path.join(self.d, "package.json"); json.dump(dict(GOOD, title="A summary"), open(p, "w"))
        r = subprocess.run([sys.executable, os.path.join(HERE, "punch_text.py"), p], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertIn("punch_text:", r.stderr)

    # the uploader refuses before a byte is sent
    def test_uploader_refuses_a_summary_title_and_ads_are_exempt(self):
        v = os.path.join(self.d, "final.mp4"); open(v, "wb").write(b"x")
        pkg = dict(GOOD, title="A summary of the exchange")
        b = upload_youtube.package_problems(pkg, video=v, check_rubric=False, pkg_dir=self.d)
        self.assertTrue(any("punchline: title" in x for x in b), b)
        ok = upload_youtube.package_problems(dict(pkg, rubric="ad"), video=v, check_rubric=False, pkg_dir=self.d)
        self.assertFalse(any("punchline" in x for x in ok))
        good = upload_youtube.package_problems(GOOD, video=v, check_rubric=False, pkg_dir=self.d)
        self.assertFalse(any("punchline" in x for x in good), good)


if __name__ == "__main__":
    unittest.main()
