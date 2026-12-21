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

    def test_interview_short_without_the_block_fails(self):
        s = copy.deepcopy(SPEC); s["justFacts"]["who"] = []
        st, m = row(s, "friendly-garcia-cnn"); self.assertEqual(st, "FAIL"); self.assertIn("no who-is line", m[0])

    def test_spin_unsourced_and_long_lines_fail(self):
        s = copy.deepcopy(SPEC); s["justFacts"]["facts"][0]["text"] = "He shockingly dumped his firm on his sons!"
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
        self.assertEqual(fb.validate({"who": BLOCK["who"], "facts": BLOCK["facts"] * 3, "tests": [{"claim": "He cut his ties", "fact": 0}]}), [])

    def test_a_stated_reason_needs_the_fact_that_tests_it(self):
        """Max 2026-12-17: any fact testing a stated reason or claim belongs in the block, even a small number."""
        mk = lambda tests, facts=None: {"who": BLOCK["who"], "facts": facts or BLOCK["facts"] * 3, **({"tests": tests} if tests is not None else {})}
        self.assertTrue(any("no tests entry" in p for p in fb.validate(mk(None))))
        self.assertTrue(any("no tests entry" in p for p in fb.validate(mk([]))))
        self.assertTrue(any("points at no fact line" in p for p in fb.validate(mk([{"claim": "x", "fact": 7}]))))
        self.assertTrue(any("marked noSource but" in p for p in fb.validate(mk([{"claim": "x", "fact": 0, "noSource": True}]))))
        none = BLOCK["facts"] * 2 + [{"text": "No report we read counts how many victims are named.", "source": "https://www.aljazeera.com/x"}]
        self.assertTrue(any("mark it noSource" in p for p in fb.validate(mk([{"claim": "x", "fact": 2}], none))))
        self.assertEqual(fb.validate(mk([{"claim": "x", "fact": 2, "noSource": True}], none)), [])
        self.assertEqual(fb.validate(mk(None, BLOCK["facts"]), short=True), [])  # a Short's card is exempt from the tests entry

    def test_who_line_must_name_the_person(self):
        b = copy.deepcopy(BLOCK); b["who"][0]["name"] = "Elizabeth Warren"
        self.assertTrue(any("does not name them" in p for p in fb.validate(b, short=True)))

    def test_effective_now(self):
        self.assertTrue(fb.applies_page("2026-12-17", "lutnick-second-deep-dive"))
        self.assertFalse(fb.applies_page("2026-12-17", fb.EXEMPT_DEEP_DIVE_SLUGS[0]))
        self.assertFalse(fb.applies_page("2026-12-16"))


PAGE = {"date": "2026-12-18",
        "bodyHtml": '<p class="lede"><span class="dd-breaking">Breaking</span><b>Congress overrode.</b> The House voted 415 to 5 and the Senate 98 to 1.</p>',
        "facts": [{"id": "vote", "label": "419 to 4", "text": "The House passed it 419 to 4."}, {"id": "gop", "label": "Republicans", "text": "Sen. Cotton opposed it."},
                  {"id": "rare", "label": "rare", "text": "Something only two reports say, 12 times."}],
        "MX": [{"facts": {"vote": True, "gop": True, "rare": i < 2}} for i in range(4)],
        "justFacts": {"who": [{"name": "A", "line": "A is a senator.", "source": "https://x.gov/a"}],
                      "facts": [{"text": "The House passed it 419 to 4, then overrode it 415 to 5; the Senate overrode it 98 to 1.", "source": "https://x.gov/b"}],
                      "covers": {"vote": {"line": "facts:0"}, "gop": {"omit": "named in the story body, not a number"}}}}


def probs(p): return [m for _, m in fb.completeness(p)]


class Completeness(unittest.TestCase):
    """Max 2026-12-17 "every fact's important, not just the big ones": the block carries what the fact map and BREAKING line carry."""
    def test_complete_block_passes(self): self.assertEqual(probs(PAGE), [])

    def test_stale_outcome_fails(self):  # the veto page: block says "would have become law" while BREAKING says it was overridden
        p = copy.deepcopy(PAGE); p["justFacts"]["facts"][0]["text"] = "The House passed it 419 to 4."
        self.assertTrue(any("415" in m and "BREAKING" in m for m in probs(p)))

    def test_fact_in_many_reports_needs_cover_or_reasoned_omit(self):
        p = copy.deepcopy(PAGE); del p["justFacts"]["covers"]["gop"]
        self.assertTrue(any('"gop"' in m for m in probs(p)))
        p["justFacts"]["covers"]["gop"] = {"omit": "no"}
        self.assertTrue(any("reason" in m for m in probs(p)))

    def test_cover_line_must_hold_the_numbers(self):
        p = copy.deepcopy(PAGE); p["justFacts"]["facts"][0]["text"] = "The House overrode it 415 to 5; the Senate 98 to 1."
        self.assertTrue(any('"vote"' in m and "419" in m for m in probs(p)))

    def test_rare_fact_and_unknown_id(self):
        self.assertFalse(any('"rare"' in m for m in probs(PAGE)))  # in 2 reports: under CARRIED_BY
        p = copy.deepcopy(PAGE); p["justFacts"]["covers"]["ghost"] = {"omit": "padding the covers map to pass"}
        self.assertTrue(any("ghost" in m for m in probs(p)))

    def test_grade_table_has_five_rows(self):
        g = fb.grade(PAGE); self.assertEqual(len(g), 5); self.assertTrue(all(x[1] in ("PASS", "FAIL") for x in g))




class Dd30(unittest.TestCase):
    """The 30-second cut has no facts beat (deep-dive-30s.md); only it is exempt, by format or id."""
    def test_format_or_id_marks_dd30(self):
        self.assertTrue(fb.is_dd30({"format": "dd30"}))
        self.assertTrue(fb.is_dd30({"id": "trend-mn-easter-dd30-2026-12-21"}))

    def test_full_videos_are_not_dd30(self):
        self.assertFalse(fb.is_dd30({"id": "deep-dive-2026-12-21"}))
        self.assertFalse(fb.is_dd30({}))
        self.assertFalse(fb.is_dd30(None))


if __name__ == "__main__": unittest.main()
