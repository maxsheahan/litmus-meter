"""Preflight: the uploader's refusals, checkable before Max's yes (2026-12-15). Run: python3 -m unittest test_upload_preflight."""
import unittest
from upload_youtube import package_problems, site_entry

GOOD = {"title": "Trump's G20 dinner: one speech, seven headlines", "description": "https://litmusreport.com/\n\nx", "tags": ["news"]}


class T(unittest.TestCase):
    def test_good_package_passes(self):
        self.assertEqual(package_problems(GOOD), [])

    def test_old_domain_still_passes(self):
        self.assertEqual(package_problems(dict(GOOD, description="https://litmustimes.com/\nx")), [])

    def test_wrong_first_line_refused(self):
        bad = package_problems(dict(GOOD, description="Watch: https://example.com/"))
        self.assertTrue(any("line 1" in b for b in bad))

    def test_empty_description_refused_not_crash(self):
        self.assertTrue(package_problems(dict(GOOD, description="")))

    def test_long_title_refused(self):
        self.assertTrue(any("title" in b for b in package_problems(dict(GOOD, title="x" * 101))))


    def test_before_grade_skips_only_the_rubric(self):
        import tempfile, os
        v = os.path.join(tempfile.mkdtemp(), "final.mp4"); open(v, "wb").write(b"x")
        self.assertTrue(any("rubric" in b for b in package_problems(GOOD, video=v, check_rubric=True)))
        self.assertFalse(any("rubric" in b for b in package_problems(GOOD, video=v, check_rubric=False)))

    def test_waiver_covers_only_the_bytes_it_names_and_needs_maxs_quote(self):
        import tempfile, os, hashlib
        v = os.path.join(tempfile.mkdtemp(), "final.mp4"); open(v, "wb").write(b"x")
        h = hashlib.sha256(b"x").hexdigest()
        ok = dict(GOOD, rubric_waiver={"quote": "These feel good enough", "by": "Max", "video_sha256": h})
        self.assertFalse(any("rubric" in b for b in package_problems(ok, video=v)))
        self.assertTrue(any("rubric" in b for b in package_problems(dict(ok, rubric_waiver=dict(ok["rubric_waiver"], video_sha256="0" * 64)), video=v)))
        self.assertTrue(any("rubric" in b for b in package_problems(dict(ok, rubric_waiver=dict(ok["rubric_waiver"], quote="")), video=v)))

    def test_ad_is_exempt_from_the_shorts_rubric_but_an_unnamed_format_is_not(self):
        import tempfile, os
        v = os.path.join(tempfile.mkdtemp(), "ad.mp4"); open(v, "wb").write(b"x")
        self.assertFalse(any("rubric" in b for b in package_problems(dict(GOOD, rubric="ad"), video=v)))
        self.assertTrue(any("rubric" in b for b in package_problems(dict(GOOD, rubric="trailer"), video=v)))

    # Site step (Max 2026-12-15): a held upload names its story so the same turn puts it on the page.
    def test_held_upload_without_story_refused(self):
        bad = package_problems(GOOD, env={"LITMUS_UPLOAD_HOLD": "1"})
        self.assertTrue(any("site story" in b for b in bad))

    def test_held_upload_with_story_passes(self):
        pkg = dict(GOOD, story="trump-tells-g20-leaders-he-does-not-respect-some-t7g20d", seconds=98)
        self.assertEqual(package_problems(pkg, env={"LITMUS_UPLOAD_HOLD": "1"}), [])

    def test_held_watch_only_passes(self):
        self.assertEqual(package_problems(dict(GOOD, watch_only=True), env={"LITMUS_UPLOAD_HOLD": "1"}), [])

    def test_scheduled_upload_needs_no_story(self):
        self.assertEqual(package_problems(GOOD, env={}), [])

    def test_story_without_seconds_refused(self):
        self.assertTrue(any("seconds" in b for b in package_problems(dict(GOOD, story="s"), env={})))

    def test_site_entry_line(self):
        line = site_entry(dict(GOOD, story="g20-slug", seconds=98), "l9lEg8p4ZMc", "2026-12-15")
        self.assertEqual(line, '{ id: "l9lEg8p4ZMc", kind: "short", title: "Trump\'s G20 dinner: one speech, seven headlines", '
                               'seconds: 98, published: "2026-12-15", story: "g20-slug" },')
        self.assertIsNone(site_entry(dict(GOOD, watch_only=True), "x", "2026-12-15"))


class ScheduledHeld(unittest.TestCase):
    """Max 2026-12-19: a build made before his page OK (LITMUS_SCHEDULED_HELD=1) only uploads held."""
    def test_scheduled_build_must_be_held(self):
        from upload_youtube import scheduled_problem
        self.assertIsNone(scheduled_problem({}))
        self.assertTrue(scheduled_problem({"LITMUS_SCHEDULED_HELD": "1"}))
        self.assertIsNone(scheduled_problem({"LITMUS_SCHEDULED_HELD": "1", "LITMUS_UPLOAD_HOLD": "1"}))
        self.assertTrue(scheduled_problem({"LITMUS_SCHEDULED_HELD": "1", "LITMUS_UPLOAD_PRIVACY": "unlisted"}))
        self.assertIsNone(scheduled_problem({"LITMUS_SCHEDULED_HELD": "1", "LITMUS_UPLOAD_PRIVACY": "public"}))


class StraightToPublic(unittest.TestCase):
    """Max 2026-12-29: the Deep Dive video goes public as soon as it is up, "unless you see alarm bells"."""
    def setUp(self):
        import hashlib, os, tempfile
        self.page = os.path.join(tempfile.mkdtemp(), "2026-12-30.json")
        with open(self.page, "w") as f: f.write("{}")
        self.pkg = dict(GOOD, title="Daily Deep Dive: a story", rubric="deep-dive", story="s", seconds=80, alarms=[],
                        page={"file": self.page, "sha256": hashlib.sha256(b"{}").hexdigest()})

    def bad(self, env=None, **over):
        from upload_youtube import public_problems
        return public_problems({**self.pkg, **over}, env or {})

    def test_clean_deep_dive_goes_public(self):
        self.assertEqual(self.bad(), [])

    def test_each_alarm_bell_holds_it(self):
        self.assertTrue(self.bad(rubric="headlines"))
        self.assertTrue(self.bad(title="Kennedy vs. Lutnick"))
        self.assertTrue(self.bad(story=""))
        self.assertTrue(self.bad(supersedes="aaaaaaaaaaa"))
        self.assertTrue(self.bad(alarms=None))
        self.assertIn("alarm: a private person's photo", self.bad(alarms=["a private person's photo"]))
        self.assertTrue(self.bad(page=None))
        self.assertTrue(self.bad(env={"LITMUS_UPLOAD_HOLD": "1"}))

    def test_page_changed_after_the_build_holds_it(self):
        with open(self.page, "w") as f: f.write('{"new": 1}')
        self.assertTrue(any("page changed" in b for b in self.bad()))

    def test_unknown_privacy_still_refused(self):
        from upload_youtube import upload_privacy
        self.assertEqual(upload_privacy({"LITMUS_UPLOAD_PRIVACY": "public"}), "public")
        with self.assertRaises(SystemExit): upload_privacy({"LITMUS_UPLOAD_PRIVACY": "everyone"})


if __name__ == "__main__":
    unittest.main()
