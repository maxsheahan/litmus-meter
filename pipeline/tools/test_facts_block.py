"""Max 2026-12-17: every video leads with "Just the facts". Each funnel's build without the card must FAIL (headlines: test_headlines.JustTheFacts;
Shorts, interview Shorts and countdowns: here, through check_short item 38; the Deep Dive page: litmus-private deepDiveJustFacts.test.ts)."""
import copy, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re, facts_block as fb

def norm_words(s):  # the same function as av.norm_words (av needs scipy, which CI does not install)
    return [w for w in re.sub(r"[^a-z0-9' ]+", " ", s.lower().replace("\u2019", "'")).split() if w]


BLOCK = {"who": [{"name": "Howard Lutnick", "line": "Howard Lutnick is Commerce Secretary; his department licenses chip exports.", "source": "https://www.commerce.gov/about/leadership"}],
         "facts": [{"text": "He ran Cantor Fitzgerald and left it to his sons.", "source": "https://www.sec.gov/edgar/search/"}]}
SPEC = {"id": "lutnick-pushback", "justFacts": BLOCK, "opening": {"top": BLOCK["who"][0]["line"], "bottom": BLOCK["facts"][0]["text"]}}
row = lambda s, name="lutnick-pushback": fb.short_row(s, (name,), norm_words)


class ShortFunnels(unittest.TestCase):
    def test_with_the_card_passes(self): self.assertEqual(row(SPEC)[0], "PASS")

    def test_short_without_the_block_fails(self):
        s = copy.deepcopy(SPEC); del s["justFacts"]
        st, m = row(s); self.assertEqual(st, "FAIL"); self.assertIn("justFacts is missing", m[0])

    def test_interview_short_without_the_card_on_screen_fails(self):
        s = copy.deepcopy(SPEC); s["opening"] = {"top": "Did anyone push back?", "bottom": "Garcia on CNN"}
        st, m = row(s, "friendly-garcia-cnn"); self.assertEqual(st, "FAIL"); self.assertIn("word for word", m[0])

    def test_spin_unsourced_and_long_lines_fail(self):
        s = copy.deepcopy(SPEC); s["justFacts"]["facts"][0]["text"] = "He shockingly dumped his firm on his sons!"
        s["opening"]["bottom"] = s["justFacts"]["facts"][0]["text"]
        self.assertTrue(any("spin words" in m for m in row(s)[1]))
        s = copy.deepcopy(SPEC); s["justFacts"]["who"][0]["source"] = ""
        self.assertTrue(any("no https source" in m for m in row(s)[1]))
        s = copy.deepcopy(SPEC); s["justFacts"]["who"][0]["line"] = "Howard Lutnick " + "is Commerce Secretary " * 8
        self.assertTrue(any("max 140" in m for m in row(s)[1]))

    def test_the_pieces_made_before_the_rule_are_exempt(self):
        s = copy.deepcopy(SPEC); del s["justFacts"]
        for name in ("veto-1217-headlines", "warren-axios", "warren-cantor-delay"):
            self.assertEqual(row(s, name)[0], "N/A")


class Block(unittest.TestCase):
    def test_deep_dive_block_needs_3_to_5_facts(self):
        b = {"who": BLOCK["who"], "facts": BLOCK["facts"] * 2}
        self.assertTrue(any("2 fact lines (needs 3-5)" in p for p in fb.validate(b)))
        self.assertEqual(fb.validate({"who": BLOCK["who"], "facts": BLOCK["facts"] * 3}), [])

    def test_who_line_must_name_the_person(self):
        b = copy.deepcopy(BLOCK); b["who"][0]["name"] = "Elizabeth Warren"
        self.assertTrue(any("does not name them" in p for p in fb.validate(b, short=True)))

    def test_effective_now(self):
        self.assertTrue(fb.applies_page("2026-12-17", "lutnick-second-deep-dive"))
        self.assertFalse(fb.applies_page("2026-12-17", fb.EXEMPT_DEEP_DIVE_SLUGS[0]))
        self.assertFalse(fb.applies_page("2026-12-16"))


if __name__ == "__main__": unittest.main()
