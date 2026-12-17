import re
import unittest
from pathlib import Path

T = Path(__file__).resolve().parents[3] / "scripts/shorts/template-dash2.html"


class Marks(unittest.TestCase):
    def test_every_word_mark_is_a_solid_underline(self):
        css = T.read_text()
        rules = re.findall(r"#tx \.w\.hl-[a-z]+\{[^}]*\}", css)
        self.assertGreaterEqual(len(rules), 5)
        for r in rules:
            self.assertNotIn("dotted", r, r)  # Max 12-17: dotted underlines read as noise; marks are solid

    def test_captions_are_paged_by_measuring(self):
        css = T.read_text()
        self.assertIn("function repage(", css)
        self.assertIn("PAGES=repage(", css)


if __name__ == "__main__":
    unittest.main()
