#!/usr/bin/env python3
"""Fixture tests for the polish gates (Max 2026-12-18). Run: python3 -B -m unittest test_polish   (from pipeline/headlines)"""
import copy, os, tempfile, unittest

import numpy as np

import polish, rubric
from test_headlines import tl, beat

SEGS = {"b0": {"start": 0, "vs": 1.32, "secs": 3.0, "end": 5.3}, "facts": {"start": 5.3, "vs": 5.9, "secs": 5.0, "end": 11.9}}


def img(**kw):
    d = {"kind": "img", "name": "g", "w": 800, "tin": 12.0, "tout": 16.0, "minfont": 40.0, "src_w": 1600}; d.update(kw); return d


def pl(beats, **kw):
    return tl(beats=beats, polish_required=True, segs=SEGS, **kw)


class Crisp(unittest.TestCase):
    def test_2x_passes_upscaled_and_unmeasured_fail(self):
        self.assertEqual(polish.crisp_problems(pl([{"id": "b1", "items": [img()]}])), [])
        self.assertTrue(any("1.0x" in f for f in polish.crisp_problems(pl([{"id": "b1", "items": [img(src_w=800)]}]))))
        self.assertTrue(any("not recorded" in f for f in polish.crisp_problems(pl([{"id": "b1", "items": [img(src_w=None)]}]))))

    def test_wired_into_lint_timeline_only_when_required(self):
        b = [{"id": "b1", "items": [img(src_w=800)]}]
        self.assertTrue(any("sharp" in f or "soft" in f for f in rubric.lint_timeline(pl(b))))
        self.assertEqual(rubric.lint_timeline(tl(beats=b)), [])


class Flashing(unittest.TestCase):
    def test_three_in_a_second_fails(self):
        b = {"id": "b1", "items": [{"kind": "strip", "html": "a b", "tin": 20.0 + i * 0.4, "tout": 30.0} for i in range(3)]}
        self.assertTrue(polish.flash_problems(pl([b])))
        b["items"][2]["tin"] = 21.5
        self.assertEqual(polish.flash_problems(pl([b])), [])

    def test_facts_cards_count_as_one(self):
        f = {"id": "facts", "items": [{"kind": "quote", "html": "x", "tin": 5.3, "tout": 12.0} for _ in range(5)]}
        self.assertEqual(polish.flash_problems(pl([f])), [])

    def test_dwell_still_enforced(self):
        self.assertTrue(rubric.lint_timeline(pl([beat("quote", "one two three four five six seven eight", 20.0, 20.9)])))


class HookBeat(unittest.TestCase):
    def test_gap_after_hook(self):
        f = {"id": "facts", "items": [{"kind": "quote", "html": "x", "tin": 5.3, "tout": 12.0}]}
        self.assertEqual(polish.hook_gap_problems(pl([f])), [])           # hook voiced to 4.32, card at 5.3
        f["items"][0]["tin"] = 4.6
        self.assertTrue(polish.hook_gap_problems(pl([f])))


def frame(dark=True, tab=True):
    a = np.full((480, 270, 3), 0xC8 if not dark else 0x10, np.uint8)
    if tab: a[60:90, 15:120] = (0xF0, 0x7F, 0x2A)
    return a


class FactsCard(unittest.TestCase):
    def test_dark_card_with_tab_passes(self):
        self.assertEqual(polish.facts_card_problems(frame()), [])

    def test_plain_list_fails(self):
        self.assertTrue(any("dark" in f for f in polish.facts_card_problems(frame(dark=False))))
        self.assertTrue(any("plain list" in f for f in polish.facts_card_problems(frame(tab=False))))


def theme(sr, secs=20, loop=None):
    r = np.random.RandomState(1)
    x = r.randn(int(secs * sr)).astype(np.float32)
    if loop:  # a looping electronic bed repeats exactly: the bed's own repeats must not count as a restart
        L = int(loop * sr); x = np.tile(x[:L], len(x) // L + 1)[:len(x)]
    return x


class Music(unittest.TestCase):
    sr = 4000

    def mix(self, bed, extra=None):
        m = bed.copy()
        if extra is not None: m[extra[0]:] += bed[:len(bed) - extra[0]]
        return m + 0.3 * np.random.RandomState(2).randn(len(bed)).astype(np.float32)

    def test_once_passes_even_for_a_looping_bed(self):
        for lp in (None, 4.0):
            bed = theme(self.sr, loop=lp)
            self.assertEqual(polish.music_problems(bed, self.mix(bed), self.sr), [], lp)

    def test_restart_and_doubling_fail(self):
        bed = theme(self.sr)
        self.assertTrue(any("second theme onset" in f for f in polish.music_problems(bed, self.mix(bed, (int(9.0 * self.sr), 0)), self.sr)))
        self.assertTrue(any("second theme onset" in f for f in polish.music_problems(bed, self.mix(bed, (int(0.4 * self.sr), 0)), self.sr)))

    def test_late_start_fails(self):
        bed = theme(self.sr); late = np.concatenate([np.zeros(int(1.5 * self.sr), np.float32), bed])[:len(bed)]
        self.assertTrue(any("not at the start" in f for f in polish.music_problems(bed, late, self.sr)))


PROD = {"date": "2026-12-18", "title": {"lines": ["Massie got", "voted out."]}, "thumbnail": {}, "beats": [{"id": "b1", "show": [{"strip": "Massie lost by 12 points"}]}], "closing": {"payoff": {"lines": ["He lost."]}}}
DD = {"spine": {"people": ["Thomas Massie", "Donald Trump"]}}
FACE = os.path.join(tempfile.mkdtemp(), "massie.jpg"); open(FACE, "wb").write(b"jpg")


class People(unittest.TestCase):
    def test_named_person_needs_face_and_card(self):
        self.assertTrue(any("no entry" in f for f in polish.people_problems(PROD, DD)))
        p = copy.deepcopy(PROD); p["people"] = [{"name": "Thomas Massie", "photo": FACE, "name_card": True}]
        self.assertEqual(polish.people_problems(p, DD), [])           # Trump is never named on screen: no card needed
        p["people"][0]["name_card"] = False; self.assertTrue(any("name card" in f for f in polish.people_problems(p, DD)))
        p["people"][0].update(name_card=True, photo=""); self.assertTrue(any("face" in f for f in polish.people_problems(p, DD)))

    def test_photo_that_is_not_a_file_fails(self):
        # 12-19: portraits.py printed bare file names, autofill copied them, and plan.py silently drew no faces
        p = copy.deepcopy(PROD); p["people"] = [{"name": "Thomas Massie", "photo": "massie.jpg", "name_card": True}]
        self.assertTrue(any("not a file here" in f for f in polish.people_problems(p, DD)))

    def test_older_pieces_untouched(self):
        p = copy.deepcopy(PROD); p["date"] = "2026-12-17"; self.assertEqual(polish.people_problems(p, DD), [])


class Cover(unittest.TestCase):
    def test_centre_must_be_the_thumbnail(self):
        th = np.random.RandomState(3).randint(0, 255, (1440, 810, 3), dtype=np.uint8)
        cov = np.zeros((1920, 1080, 3), np.uint8); cov[240:1680, 135:945] = th
        self.assertEqual(polish.cover_problems(cov, th), [])
        full = np.random.RandomState(4).randint(0, 255, (1920, 1080, 3), dtype=np.uint8)   # the unshrunk thumbnail used as the cover
        self.assertTrue(polish.cover_problems(full, th))
        self.assertTrue(any("1080x1920" in f for f in polish.cover_problems(cov[:1900], th)))


class ColdOpen(unittest.TestCase):
    """Max 2026-12-18: cold open footage before the hook; the theme starts once, right after the clip (cold_open.py)."""
    sr = 4000

    def test_caption_draws_the_speakers_words_in_lines(self):
        """Max 12-19 ("caption her words only"): the clip carries the speaker's own words, wrapped, above the lower third;
        no caption text draws nothing."""
        import cold_open as c
        f = c._caption("There are some very powerful people that they're protecting.")
        self.assertEqual(f.count("drawtext="), 3)
        self.assertIn("There are some very", f)
        self.assertIn("protecting.", f)
        self.assertTrue(f.endswith(","))
        self.assertEqual(c._caption(""), "")

    def pre(self, bed, secs):
        k = int(secs * self.sr); m = np.concatenate([np.zeros(k, np.float32), bed])
        return m + 0.3 * np.random.RandomState(3).randn(len(m)).astype(np.float32)

    def test_theme_after_the_clip_passes_and_at_zero_fails(self):
        bed = theme(self.sr)
        self.assertEqual(polish.music_problems(bed, self.pre(bed, 4.0), self.sr, offset=4.0), [])
        self.assertTrue(polish.music_problems(bed, self.pre(bed, 0.0)[:len(bed)], self.sr, offset=4.0))

    def test_second_onset_after_cold_open_fails(self):
        bed = theme(self.sr); m = self.pre(bed, 4.0); e = int(10 * self.sr); m[e:] += bed[:len(m) - e]
        self.assertTrue(any("second theme onset" in f for f in polish.music_problems(bed, m, self.sr, offset=4.0)))

    def test_result_rules(self):
        import cold_open as c
        self.assertEqual(c.problems({"mode": "clip", "secs": 4.0, "note": ""}, 4.0), [])
        self.assertEqual(c.problems({"mode": "still", "secs": 3.5, "note": "no clean clip: still with quote card"}, 3.5), [])
        self.assertTrue(c.problems({"mode": "still", "secs": 3.5, "note": ""}, None))        # fallback must be noted
        self.assertTrue(c.problems({"mode": "clip", "secs": 7.0, "note": ""}, None))         # too long
        self.assertTrue(c.problems({"mode": "clip", "secs": 2.0, "note": ""}, None))         # too short
        self.assertTrue(c.problems({"mode": "clip", "secs": 4.0, "note": ""}, 0.0))          # theme at 0 under the clip
        self.assertEqual(c.problems({"mode": "none", "secs": 0, "note": "no clean clip found"}, None), [])  # never fails the video
        self.assertTrue(c.problems({"mode": "none", "secs": 0, "note": ""}, None))

    def test_body_follows_the_fresh_mix(self):
        """A re-run's step 8 rewrites final.mp4; attach must take it as the body, not the first run's stale body.mp4."""
        import cold_open as c, tempfile, time, os
        with tempfile.TemporaryDirectory() as d:
            f, b = os.path.join(d, "final.mp4"), os.path.join(d, "body.mp4")
            orig = c.build_prefix; c.build_prefix = lambda spec, tmp: (None, "none", "test")
            try:
                open(f, "w").write("mix1"); c.attach(d, {})
                self.assertEqual(open(b).read(), "mix1")
                c.attach(d, {})                                   # 8.5 alone: final unchanged, body kept
                self.assertEqual(open(b).read(), "mix1")
                time.sleep(0.05); open(f, "w").write("mix2"); c.attach(d, {})   # new step 8
                self.assertEqual(open(b).read(), "mix2")
            finally: c.build_prefix = orig

    def test_missing_block_fails(self):
        import cold_open as c
        self.assertTrue(c.missing_spec(None) and c.missing_spec({}))
        self.assertIsNone(c.missing_spec({"skip": "no clean clip found"}))
        self.assertIsNone(c.missing_spec({"clip": "https://clerk.house.gov/a.mp4"}))

    def test_sources(self):
        import cold_open as c
        self.assertTrue(c.host_ok("https://clerk.house.gov/a.mp4") and c.host_ok("https://www.dvidshub.net/x"))
        self.assertFalse(c.host_ok("https://www.youtube.com/watch?v=1") or c.host_ok("https://www.c-span.org/v"))
        self.assertFalse(c.host_ok("https://example.com/a.mp4"))

class WhoCount(unittest.TestCase):
    def test_who_must_match_the_page(self):
        import check_production as cp
        from test_headlines import mini, JUST
        prod, _ = mini(); prod["date"] = "2026-12-18"
        self.assertEqual(cp.facts_beat(prod, JUST), [])
        prod["beats"][1]["who"] = 3
        self.assertTrue(any('"who" is 3' in e for e in cp.facts_beat(prod, JUST)))


class ColdOpenQuote(unittest.TestCase):
    def test_quote_is_wrapped_for_the_card(self):
        import cold_open as c
        w = c.wrap_quote("Nobody has sued us yet, and we will fight this law in court")
        self.assertTrue(all(len(l) <= c.QUOTE_CHARS for l in w.split("\n")), w)
        self.assertEqual(c.quote_problems({"still": "x.jpg", "quote": "Nobody has sued us yet."}), [])

    def test_quote_too_long_fails(self):
        import cold_open as c
        self.assertTrue(c.quote_problems({"still": "x.jpg", "quote": "word " * 40}))


class Autofill(unittest.TestCase):
    def test_who_and_people_come_from_the_page(self):
        import autofill
        prod = {"beats": [{"id": "b0"}, {"id": "facts"}]}
        dd = {"spine": {"people": ["Thomas Massie"]}, "justFacts": {"who": [{"name": "Thomas Massie"}, {"name": "Donald Trump"}]}}
        out = autofill.fill(prod, dd, [{"name": "Thomas Massie", "photo": "massie.jpg"}])
        self.assertEqual(out["beats"][1]["who"], 2)
        self.assertEqual(out["people"], [{"name": "Thomas Massie", "photo": "massie.jpg", "name_card": True}])
        out = autofill.fill(prod, dd, [{"name": "Thomas Massie", "photo": "massie.jpg"}], base="/runs/r1")   # portraits.py's bare name
        self.assertEqual(out["people"][0]["photo"], "/runs/r1/massie.jpg")
        out = autofill.fill(prod, dd)   # no portrait found: the gate refuses it later
        self.assertEqual(out["people"][0]["photo"], "")


if __name__ == "__main__":
    unittest.main()


class SpineEarly(unittest.TestCase):
    """Max 2026-12-18 on the Massie video: question by ~40 s (cold open counted), before the headline cards, cards short."""
    def prod(self, order=("facts", "q", "cards")):
        lines = {"facts": "First, who is who.", "q": "How many reports told you that?", "cards": "Jezebel: shove it."}
        show = {"cards": [{"g": "a", "in": "start"}, {"g": "b", "in": "start"}]}
        return {"date": "2026-12-19", "cold_open": {"secs": 14.6},
                "graphics": {"a": {"card": {"outlet": "A", "heat": 5}}, "b": {"card": {"outlet": "B", "heat": 4}}},
                "beats": [{"id": "b0", "line": "Hook."}] + [{"id": i, "line": lines[i], "show": show.get(i, [])} for i in order]}

    def test_massie_v2_passes(self):
        self.assertEqual(polish.spine_problems(self.prod(), {"segs": {"q": {"vs": 23.4, "secs": 6}, "cards": {"vs": 45.2, "secs": 15}}}), [])

    def test_late_question_fails(self):
        p = polish.spine_problems(self.prod(), {"segs": {"q": {"vs": 30, "secs": 6}, "cards": {"vs": 45, "secs": 12}}})
        self.assertTrue(any("after 40 s" in x for x in p), p)

    def test_cards_before_question_and_long_cards_fail(self):
        p = polish.spine_problems(self.prod(("facts", "cards", "q")), {"segs": {"q": {"vs": 20, "secs": 6}, "cards": {"vs": 10, "secs": 25}}})
        self.assertTrue(any("come before the spine question" in x for x in p), p)
        self.assertTrue(any("limit 16 s" in x for x in p), p)

    def test_no_question_fails_and_old_dates_pass(self):
        pr = self.prod(); pr["beats"][2]["line"] = "No question here."
        self.assertTrue(polish.spine_problems(pr, {"segs": {}}))
        pr["date"] = "2026-12-18"
        self.assertEqual(polish.spine_problems(pr, {"segs": {}}), [])


    def test_dd30_title_is_the_spine(self):
        """The 30-second cut (deep-dive-30s.md): the voiced title is the question; no facts beat, no later question needed."""
        pr = {"date": "2026-12-21", "format": "dd30", "beats": [{"id": "b0", "line": "Who dropped Easter in Minnesota?"}, {"id": "b1", "line": "Litmus read 25 reports."}]}
        self.assertEqual(polish.spine_problems(pr, {"segs": {}}), [])
        pr["beats"][0]["line"] = "Easter in Minnesota."
        self.assertTrue(any("dd30" in x for x in polish.spine_problems(pr, {"segs": {}})))
        pr["format"] = ""  # a full video with the same beats still fails the spine rule
        self.assertTrue(polish.spine_problems(pr, {"segs": {}}))

class TallGraphic(unittest.TestCase):
    """Massie 12-18: a fact-row capture drew 2000+ px tall; plan.py now fails it before any render."""
    def test_tall_capture_fails_at_plan(self):
        t = tl(beats=[{"id": "b3", "items": [{"kind": "img", "name": "f", "w": 800, "h": 2100, "tin": 1, "tout": 9}]}])
        self.assertTrue(any("taller than the safe box" in f for f in rubric.lint_timeline(t)))
