"""Preflight: the uploader's refusals, checkable before Max's yes (2026-12-15). Run: python3 -m unittest test_upload_preflight."""
import unittest
from upload_youtube import package_problems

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


if __name__ == "__main__":
    unittest.main()
