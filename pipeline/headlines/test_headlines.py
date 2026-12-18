#!/usr/bin/env python3
"""Tests for the headlines video's scripted steps (check_production, voice timing, plan). No network, no browser.
Run: python3 -B -m unittest test_headlines   (from pipeline/headlines)"""
import copy, json, os, unittest

import check_production as cp
import plan
import voice
import rubric

HERE = os.path.dirname(os.path.abspath(__file__))
G20 = json.load(open(os.path.join(HERE, "examples", "g20-2026-12-16.json")))


JUST = {"who": [{"name": "Chuck Grassley", "line": "Chuck Grassley is the senator from Iowa who chairs the Senate Judiciary Committee.", "source": "https://www.grassley.senate.gov/about"}],
        "facts": [{"text": "The Senate voted 60 to 39 on Thursday to pass the bill.", "source": "https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00001.htm"},
                  {"text": "The bill funds the government through January 30.", "source": "https://www.congress.gov/bill/119th-congress/house-bill/1"},
                  {"text": "The House passed the same bill on Wednesday, 225 to 201.", "source": "https://clerk.house.gov/Votes"}],
        "tests": [{"claim": "The bill funds the government", "fact": 1}]}


def page(members, mx, facts):
    dd = {"MX": mx, "facts": facts, "cards": [], "playedDown": {"n": 1, "of": 2}, "justFacts": JUST}
    st = {"members": members}
    return f"<script>window.__DD={json.dumps(dd)};window.__STORY={json.dumps(st)};</script>"


def mini():
    """A small valid production and the page it was written from."""
    prod = {
        "id": "t", "date": "2026-12-17", "title": {"noun": "Vote", "count": "Two"},
        "graphics": {"a": {"section": "belief", "card": {"outlet": "Fox News", "heat": 2.0, "headline": "Senate *passes* the bill"}},
                     "f": {"section": "missed", "factrow": {"label": "both", "rows": ["Passed", "Signed"]}}},
        "beats": [{"id": "b0", "line": "One vote. Two headlines."},
                  {"id": "facts", "line": "First, who is who and what happened.",
                   "show": [{"quote": t, "in": "start", "out": "end"} for t in cp.facts_block.card_lines(JUST)]},
                  {"id": "b1", "line": "Fox: the Senate passes the bill. One of two reports said so. One of two played it down.",
                   "show": [{"g": "a", "in": "fox", "hl": [{"p": "passes", "on": "passes", "kind": "u"}]},
                            {"g": "f", "in": "one", "fill": "one"}, {"strip": "1 of 2 played it down", "in": "one"}]}],
        "played_down": {"n": 1, "of": 2},
        "closing": {"beat": "b1", "payoff": {"lines": ["It passed."], "in": "one"}},
        "signoff": {"line": "The full story is at litmus report dot com."},
        "thumbnail": {"cards": [{"outlet": "Fox News", "heat": 2.0, "headline": "Senate *passes* the bill"}]},
        "tiktok_caption": {"text": "Why did the Senate pass the bill? One report says it passed. Full story: litmusreport.com", "hashtags": ["#news", "#Senate", "#LITMUS"]},
    }
    html = page([{"outletName": "Fox News — Politics", "title": "Senate passes the bill", "composite": 2.0},
                 {"outletName": "CNN", "title": "Bill clears Senate", "composite": 1.0}],
                [{"name": "Fox News", "facts": {"p": True, "s": True}}, {"name": "CNN", "facts": {"p": True, "s": False}}],
                [{"id": "p", "label": "Passed"}, {"id": "s", "label": "Signed"}])
    return prod, html


class CheckProduction(unittest.TestCase):
    def test_minimal_passes(self):
        prod, html = mini()
        errs, _ = cp.check(prod, html)
        self.assertEqual(errs, [])

    def test_signoff_required(self):
        prod, _ = mini()
        prod["signoff"]["line"] = ""
        self.assertTrue(any("sign-off" in e for e in cp.check(prod)[0]))
        prod["signoff"]["line"] = "See litmusreport.com"
        self.assertTrue(any("litmus report dot com" in e for e in cp.check(prod)[0]))

    def test_title_count_is_outlets(self):
        prod, html = mini()
        prod["title"]["count"] = "Seven"; prod["beats"][0]["line"] = "One vote. Seven headlines."
        self.assertTrue(any("2 outlets" in e for e in cp.check(prod, html)[0]))

    def hooked(self):
        prod, html = mini()
        prod["date"] = "2026-12-18"; prod["title"] = {"lines": ["Grassley held.", "The bill", "passed anyway."]}
        prod["beats"][0]["line"] = "Grassley held. The bill passed anyway."
        return prod, html

    def test_hook_title_replaces_the_fixed_form(self):
        prod, html = self.hooked()
        prod["people"] = [{"name": "Chuck Grassley", "photo": "grassley.jpg", "name_card": True}]  # polish: a person named on screen has a face and a name card
        self.assertEqual(cp.check(prod, html)[0], [])  # no outlet-count check on a hook title

    def test_fixed_title_form_is_retired_from_1218(self):
        prod, html = mini()
        prod["date"] = "2026-12-18"
        self.assertTrue(any("title.lines" in e for e in cp.check(prod, html)[0]))

    def test_hook_must_name_a_person_of_the_page(self):
        prod, html = self.hooked()
        prod["title"]["lines"] = ["One vote.", "Two reports."]; prod["beats"][0]["line"] = "One vote. Two reports."
        self.assertTrue(any("names none of the page" in e for e in cp.check(prod, html)[0]))

    def test_hook_then_facts(self):
        prod, html = self.hooked()
        prod["beats"][1], prod["beats"][2] = prod["beats"][2], prod["beats"][1]
        self.assertTrue(any("Just the facts" in e for e in cp.check(prod, html)[0]))

    def test_hook_lines_too_long_fail(self):
        prod, html = self.hooked()
        prod["title"]["lines"] = ["Grassley held the bill.", "It passed."]; prod["beats"][0]["line"] = "Grassley held the bill. It passed."
        self.assertTrue(any("title.lines" in e for e in cp.check(prod, html)[0]))

    def test_first_beat_is_the_title(self):
        prod, _ = mini()
        prod["beats"][0]["line"] = "One vote. Many headlines."
        self.assertTrue(any("first beat" in e for e in cp.check(prod)[0]))

    def test_headline_heat_and_phrase_word_for_word(self):
        prod, html = mini()
        prod["graphics"]["a"]["card"]["heat"] = 3.0
        prod["beats"][2]["show"][0]["hl"][0]["p"] = "rams through"
        errs = cp.check(prod, html)[0]
        self.assertTrue(any("scores 2.0" in e for e in errs))
        self.assertTrue(any("rams through" in e for e in errs))

    def test_fact_count_must_be_said(self):
        prod, html = mini()
        prod["beats"][2]["line"] = "Fox: the Senate passes the bill. Hardly anyone said so."
        prod["beats"][2]["show"][1]["fill"] = "hardly"; prod["closing"]["payoff"]["in"] = "hardly"
        errs = cp.check(prod, html)[0]
        self.assertTrue(any('"one"' in e for e in errs))  # "anyone" does not count as saying "one"
        self.assertTrue(any('"two"' in e for e in errs))

    def test_rulings(self):
        prod, _ = mini()
        prod["beats"][2]["line"] += " More at litmustimes.com"
        self.assertTrue(any("litmustimes.com" in e for e in cp.check(prod)[0]))

    def test_closing_must_be_last_beat(self):
        prod, _ = mini()
        prod["beats"].append({"id": "b2", "line": "Later."})
        self.assertTrue(any("last beat" in e for e in cp.check(prod)[0]))

    def test_g20_example_shape(self):
        g = copy.deepcopy(G20)
        # the example names a file on the build machine; CI has only the repo copy
        g["rulings"] = os.path.join(HERE, "examples", "rulings-g20.json")
        errs, _ = cp.check(g, None, HERE)
        self.assertEqual([e for e in errs if not e.startswith("ruling")], [])

    def test_num_word(self):
        self.assertEqual(cp.num_word(26), "twenty-six")
        self.assertEqual(cp.num_word(13), "thirteen")


class Voice(unittest.TestCase):
    def test_pauses_go_to_punctuation(self):
        iv = [(0, 1.6), (2.0, 2.4), (2.8, 4.3)]
        out = voice.split_text("What did he say? Fox: he declares it.", iv)
        self.assertEqual([x[2] for x in out], ["What did he say?", "Fox:", "he declares it."])

    def test_fewer_pauses_than_punctuation(self):
        out = voice.split_text("One person could end it now, and that is Putin.", [(0, 3)])
        self.assertEqual(len(out), 1)

    def test_pause_without_punctuation_uses_a_word_break(self):
        out = voice.split_text("The full story is at litmus report dot com.", [(0, 2.2), (2.4, 3.2)])
        self.assertEqual(out[1][2], "dot com.")

    def test_cache_key_is_the_text(self):
        self.assertEqual(voice.key("A line."), voice.key(" A line. "))
        self.assertNotEqual(voice.key("A line."), voice.key("A line!"))


def fake_voice(secs):
    return {"segs": [{"seg": s, "secs": d, "iv": [[0, d, t]]} for s, d, t in secs]}


class Plan(unittest.TestCase):
    def test_g20_grid_is_v4(self):
        """The v4 cut Max approved: segment starts at beats 0, 8, 39, 65, 74, 86, 98 and 106 beats (70.066 s)."""
        secs = [("b0", 3.014), ("b1", 19.118), ("b2", 15.757), ("b3", 4.726), ("b4", 7.026), ("b5", 6.676), ("signoff", 3.268)]
        segs, order, total, beats = plan.grid(fake_voice([(s, d, "x") for s, d in secs]))
        self.assertEqual([segs[s]["beats_at"] for s in order], [0, 8, 39, 65, 74, 86, 98])
        self.assertEqual(beats, 106)
        self.assertAlmostEqual(total, 70.066, places=3)

    def test_first_word_after_two_beats(self):
        segs, *_ = plan.grid(fake_voice([("b0", 2.0, "x"), ("signoff", 2.0, "y")]))
        self.assertAlmostEqual(segs["b0"]["vs"], 1.322, places=3)

    def test_tail(self):
        segs, order, total, _ = plan.grid(fake_voice([("b0", 2.0, "x"), ("b1", 5.3, "y"), ("signoff", 3.1, "z")]))
        end = segs["signoff"]["vs"] + 3.1
        self.assertTrue(1.0 <= total - end <= 2.5)

    def test_cues(self):
        segs = {"b1": {"start": 10.0, "vs": 10.3, "end": 20.0, "iv": [[0, 2, "Fox: he declares it."], [2.5, 4, "Fox again."]]}}
        self.assertAlmostEqual(plan.resolve("fox", "b1", segs), 10.3)
        self.assertGreater(plan.resolve("fox#1", "b1", segs), 12.7)
        self.assertAlmostEqual(plan.resolve("start-0.1", "b1", segs), 9.9)
        self.assertAlmostEqual(plan.resolve("end", "b1", segs), 20.0)
        with self.assertRaises(plan.PlanError):
            plan.resolve("europe", "b1", segs)


def tl(**kw):
    base = {"x0": 60, "total": 70.0, "opening": {"end": 1.32}, "payoff": {"lines": ["a", "b"]}, "signoff": {"start": 64.8},
            "echo": {"html": "If the price is me, I'm ready yesterday.", "tin": 50.0, "tout": 54.0}, "beats": []}
    base.update(kw); return base


def beat(kind, html, tin, tout):
    return {"id": "b9", "items": [{"kind": kind, "html": html, "tin": tin, "tout": tout}]}


class PlayedDown(unittest.TestCase):
    def test_required(self):
        p, _ = mini(); del p["played_down"]; self.assertTrue(any("played_down" in e for e in cp.check(p)[0]))

    def test_voiced_and_shown(self):
        p, _ = mini(); self.assertEqual(cp.check(p)[0], [])
        p["beats"][2]["show"].pop(); self.assertTrue(any("must also show" in e for e in cp.check(p)[0]))
        p, _ = mini(); p["beats"][2]["line"] = p["beats"][2]["line"].replace("One of two played it down.", "")
        self.assertTrue(any("no beat voices" in e for e in cp.check(p)[0]))

    def test_page_must_carry_it(self):
        p, html = mini()
        bare = html.replace('"playedDown": {"n": 1, "of": 2}', '"x": 0')
        self.assertTrue(any("no played-down count" in e for e in cp.check(p, bare)[0]))
        p["played_down"] = {"n": 2, "of": 2}
        self.assertTrue(any("but the page says 1 of 2" in e for e in cp.check(p, html)[0]))

    def test_body_fallback_and_waiver(self):
        self.assertEqual(cp.page_played_down({"bodyHtml": "<p>14 of 31 reports played it down</p>"}), (14, 31))
        p, html = mini(); p["played_down"] = {"waived": "old"}
        self.assertTrue(any("waived" in e for e in cp.check(p, html)[0]))


class Approval(unittest.TestCase):
    def test_page_from_the_skill_needs_max_yes(self):
        p, html = mini()
        dated = html.replace('"cards": []', '"cards": [], "date": "2026-12-18"')
        self.assertTrue(any("no recorded approval" in e for e in cp.check(p, dated)[0]))
        ok = dated.replace('"date": "2026-12-18"', '"date": "2026-12-18", "approval": {"by": "Max", "at": "2026-12-18T15:10:00Z", "words": "publish it"}')
        self.assertFalse(any("approval" in e for e in cp.check(p, ok)[0]))
        self.assertEqual(cp.page_approval({"date": "2026-12-17"}), [])


class Caption(unittest.TestCase):
    def test_caption_required(self):
        p, _ = mini(); del p["tiktok_caption"]
        self.assertTrue(any("tiktok_caption" in e for e in cp.check(p)[0]))
        p, _ = mini(); p["tiktok_caption"]["text"] = "No link here, just words about the story."
        self.assertTrue(any("litmusreport.com" in e for e in cp.check(p)[0]))
        p, _ = mini(); p["tiktok_caption"]["hashtags"] = ["#one"]
        self.assertTrue(any("hashtags" in e for e in cp.check(p)[0]))
        p, _ = mini(); p["tiktok_caption"]["hashtags"] = ["#a", "#b", "#c", "#d", "#e", "#f"]
        self.assertTrue(any("hashtags" in e for e in cp.check(p)[0]))


class LengthWaiver(unittest.TestCase):
    def tl(self, total, waiver=None):
        return {"total": total, "beats": [], "length_waiver": waiver, "x0": 60, "w": 800}

    def test_over_90_fails_without_waiver(self):
        self.assertTrue(any("over the 90 s" in f for f in rubric.length_problems(self.tl(95))))

    def test_waiver_needs_max_words_and_a_ceiling_over_the_length(self):
        ok = {"by": "Max", "words": "it's fine", "max_secs": 100}
        self.assertFalse(any("over the 90 s" in f for f in rubric.length_problems(self.tl(95, ok))))
        self.assertTrue(any("over the 90 s" in f for f in rubric.length_problems(self.tl(105, ok))))
        self.assertTrue(any("over the 90 s" in f for f in rubric.length_problems(self.tl(95, {"by": "Claude", "words": "x", "max_secs": 100}))))


class Rubric(unittest.TestCase):
    def test_quote_dwell_scales_with_words(self):
        q = "I don't believe that Zelensky wants to make a deal."  # 10 words: needs 3.2 s
        self.assertEqual(rubric.dwell_need(10), 3.2)
        self.assertTrue(any("needs 3.2" in f for f in rubric.lint_timeline(tl(beats=[beat("pull", q, 10.0, 11.5)]))))
        self.assertEqual(rubric.lint_timeline(tl(beats=[beat("pull", q, 10.0, 13.3)])), [])

    def test_opening_hook_flash_fails(self):
        op = {"end": 5.3, "hook_text": "Not one of them mentions survivors", "hook_in": 4.99}
        self.assertTrue(any("opening hook" in f for f in rubric.lint_timeline(tl(opening=op))))
        op["hook_in"] = 3.0
        self.assertEqual(rubric.lint_timeline(tl(opening=op)), [])

    def test_small_capture_text_fails(self):
        img = {"id": "b9", "items": [{"kind": "img", "name": "g", "w": 800, "minfont": 15.0, "tin": 1.0, "tout": 5.0}]}
        self.assertTrue(any("rebuild it as a stat or quote chip" in f for f in rubric.lint_timeline(tl(beats=[img]))))
        img["items"][0]["minfont"] = 40.0
        self.assertEqual(rubric.lint_timeline(tl(beats=[img])), [])

    def test_stat_chip_dwell(self):
        self.assertTrue(any("stat" in f for f in rubric.lint_timeline(tl(beats=[beat("stat", "419 to 4", 1.0, 1.2)]))))

    def test_flashed_echo_fails(self):
        self.assertTrue(rubric.lint_timeline(tl(echo={"html": "It's false.", "tin": 50.0, "tout": 50.8})))

    def test_intro_and_outro_required(self):
        self.assertTrue(any("intro" in f for f in rubric.lint_timeline(tl(opening={"end": 0.4}))))
        self.assertTrue(any("payoff" in f for f in rubric.lint_timeline(tl(payoff={"lines": ["one"]}))))
        self.assertTrue(any("outro" in f for f in rubric.lint_timeline(tl(signoff={"start": 68.0}))))

    def test_over_a_minute_and_a_bit_fails(self):
        self.assertTrue(any("limit" in f for f in rubric.lint_timeline(tl(total=95.0, signoff={"start": 85.0}))))

    def test_graphic_outside_safe_box(self):
        b = {"id": "b1", "items": [{"kind": "img", "name": "x", "w": 960}]}
        self.assertTrue(any("safe box" in f for f in rubric.lint_timeline(tl(beats=[b]))))

    def test_g20_example_heat_spread_ok(self):
        self.assertEqual(rubric.lint_production(G20)[0], [])

    def test_unpunctuated_or_wrong_voiced_lines_fail(self):
        p = copy.deepcopy(G20); p["beats"][0]["line"] = p["beats"][0]["line"].rstrip(".?!")
        self.assertTrue(any("does not end" in f for f in rubric.lint_production(p)[0]))
        p = copy.deepcopy(G20); p["beats"][0]["line"] = "Why did the headlines split."
        self.assertTrue(any("reads as a question" in f for f in rubric.lint_production(p)[0]))

    def test_heat_spread_and_card_count(self):
        p = copy.deepcopy(G20)
        for n in ("post", "raw"): p["graphics"][n]["card"]["heat"] = 1.5
        self.assertTrue(rubric.lint_production(p)[0])
        p = copy.deepcopy(G20); p["beats"][1]["show"] = [i for i in p["beats"][1]["show"] if i.get("g") not in ("post", "raw")]
        self.assertTrue(any("cards" in f for f in rubric.lint_production(p)[0]))


if __name__ == "__main__":
    unittest.main()


class JustTheFacts(unittest.TestCase):
    """Max 2026-12-17: every video leads with the facts block. Each funnel's build without it must FAIL."""
    def test_mini_with_the_card_passes(self):
        p, html = mini()
        self.assertEqual(cp.check(p, html)[0], [])

    def test_no_facts_beat_fails(self):
        p, html = mini()
        p["beats"] = [b for b in p["beats"] if b["id"] != "facts"]
        self.assertTrue(any('no "Just the facts" beat' in e for e in cp.check(p, html)[0]))

    def test_facts_beat_must_come_right_after_the_title(self):
        p, html = mini()
        p["beats"][1], p["beats"][2] = p["beats"][2], p["beats"][1]
        self.assertTrue(any('no "Just the facts" beat' in e for e in cp.check(p, html)[0]))

    def test_page_without_the_block_fails(self):
        p, html = mini()
        bare = html.replace('"justFacts"', '"x"')
        self.assertTrue(any("justFacts is missing" in e for e in cp.check(p, bare)[0]))

    def test_cards_must_be_the_pages_lines(self):
        p, html = mini()
        p["beats"][1]["show"][1]["quote"] = "The Senate crushed the bill."
        self.assertTrue(any("word for word" in e for e in cp.check(p, html)[0]))

    def test_card_must_stay_up(self):
        p, html = mini()
        del p["beats"][1]["show"][0]["out"]
        self.assertTrue(any("no out cue" in e for e in cp.check(p, html)[0]))

    def test_spin_and_no_source_fail_on_the_page(self):
        p, html = mini()
        spun = html.replace("The bill funds the government through January 30.", "The shocking bill funds the government through January 30!")
        self.assertTrue(any("spin words" in e for e in cp.check(p, spun)[0]))
        nosrc = html.replace("https://clerk.house.gov/Votes", "")
        self.assertTrue(any("no https source" in e for e in cp.check(p, nosrc)[0]))

    def test_exempt_and_older_pieces_are_untouched(self):
        p, html = mini()
        p["beats"] = [b for b in p["beats"] if b["id"] != "facts"]
        p["id"] = "veto-1217"
        self.assertFalse(any("Just the facts" in e for e in cp.check(p)[0]))
        p["id"], p["date"] = "t", "2026-12-16"
        self.assertFalse(any("Just the facts" in e for e in cp.check(p)[0]))


class TestPieceCache(unittest.TestCase):
    """render.mjs draws only the 5 s pieces whose picture changed (chunks.mjs); a full re-render after a gate fix is the bug."""
    def run_pieces(self, d, changed_at):
        js = f"""import {{ renderPieces }} from {json.dumps('file://' + os.path.join(HERE, 'chunks.mjs'))};
import {{ writeFileSync }} from 'node:fs';
const r = await renderPieces({{ N: 900, FPS: 30, CHUNK: 5, baseKey: 'k', dir: {json.dumps(d)},
  frameKey: async (f) => (f === {changed_at} ? 'changed' : 'same') + Math.floor(f / 150),
  draw: async (a, b, tmp) => writeFileSync(tmp, 'x') }});
console.log(JSON.stringify([r.drawn, r.reused.length]));"""
        import subprocess
        return json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)

    def test_second_run_redraws_only_the_changed_piece(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.run_pieces(d, -1), [[0, 5, 10, 15, 20, 25], 0])
            self.assertEqual(self.run_pieces(d, -1), [[], 6])
            self.assertEqual(self.run_pieces(d, 22 * 30), [[20], 5])  # a fix at 22 s redraws the 20-25 s piece only
