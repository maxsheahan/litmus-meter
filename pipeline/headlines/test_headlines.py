#!/usr/bin/env python3
"""Tests for the headlines video's scripted steps (check_production, voice timing, plan). No network, no browser.
Run: python3 -B -m unittest test_headlines   (from pipeline/headlines)"""
import copy, json, os, sys, tempfile, unittest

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

    def test_title_read_with_a_comma_is_the_title(self):
        prod, _ = mini()
        prod["beats"][0]["line"] = "One vote. Two, headlines."
        self.assertFalse(any("says the title" in e for e in cp.check(prod)[0]))
        prod["beats"][0]["line"] += " Extra words."
        self.assertTrue(any("says the title" in e for e in cp.check(prod)[0]))

    def test_dd30_signoff_may_end_on_the_question(self):
        """12-21 hard 30 s cap: the 30-second cut voices only its question; the card still prints the site. Full videos
        still have to say "litmus report dot com"."""
        prod, _ = mini()
        prod["signoff"]["line"] = "Democrats, or Niska too?"
        self.assertTrue(any("litmus report dot com" in e for e in cp.check(prod)[0]))
        prod["format"] = "dd30"
        self.assertFalse(any("litmus report dot com" in e for e in cp.check(prod)[0]))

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
        face = os.path.join(tempfile.mkdtemp(), "grassley.jpg"); open(face, "wb").write(b"jpg")
        prod["people"] = [{"name": "Chuck Grassley", "photo": face, "name_card": True}]  # polish: a person named on screen has a face and a name card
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

    # 2026-12-27: these are the pauses and heard word times of that day's real takes. The captions ran up to 2.5 s ahead of
    # the voice because pauses were given to punctuation, and the anchor had paused inside a sentence.
    def heard(self, text, starts):
        return [{"w": w, "t0": t, "t1": t + 0.2} for w, t in zip(text.split(), starts)]

    def test_a_pause_inside_a_sentence_is_heard(self):
        text = "Lawmakers of both parties say a strike needs approval from Congress. Democrats promise a war powers vote. Cuba's president says there will be no surrender."
        iv = [(17.901, 19.405), (19.667, 21.998), (22.418, 24.634), (25.235, 28.043)]
        h = self.heard(text, [17.88, 18.59, 18.75, 19.12, 19.64, 19.88, 19.95, 20.4, 20.75, 21.32, 21.64, 22.4, 23.16, 23.75, 23.83, 24.15,
                              24.58, 25.2, 25.61, 26.22, 26.49, 26.83, 27.1, 27.23, 27.36])
        want = ["Lawmakers of both parties", "say a strike needs approval from Congress.", "Democrats promise a war powers vote.",
                "Cuba's president says there will be no surrender."]
        out, share = voice.split_heard(text, iv, h)
        self.assertEqual([x[2] for x in out], want)
        self.assertEqual(share, 1)

    def test_a_misheard_number_still_splits_at_its_pause(self):
        iv = [(0.0, 2.573), (3.001, 3.876), (4.305, 4.545), (5.008, 5.806)]
        h = self.heard("10 of 39 played something down. Making weapons? Trump. We don't know.", [0.02, 0.54, 0.65, 1.13, 1.65, 2.36, 2.96, 3.5, 4.26, 4.96, 5.08, 5.5])
        out, _ = voice.split_heard("Ten of 39 played something down. Making weapons? Trump: we don't know.", iv, h)
        self.assertEqual([x[2] for x in out], ["Ten of 39 played something down.", "Making weapons?", "Trump:", "we don't know."])

    def test_the_site_name_heard_as_one_word(self):
        h = [{"w": "litmusreport.com.", "t0": 0.02, "t1": 1.8}] + self.heard("Follow for the facts.", [2.1, 2.5, 2.7, 2.9])
        out, share = voice.split_heard("litmus report dot com. Follow for the facts.", [(0.0, 1.771), (2.116, 3.6)], h)
        self.assertEqual([x[2] for x in out], ["litmus report dot com.", "Follow for the facts."])
        self.assertGreaterEqual(share, voice.HEARD_MIN)

    def test_a_take_that_does_not_say_its_line_stops_the_run(self):
        from unittest import mock
        with mock.patch.object(voice, "speech", return_value=[(0, 1), (2, 3)]), \
             mock.patch.object(voice, "hear_words", return_value=self.heard("something else entirely", [0.1, 0.5, 2.1])):
            with self.assertRaises(SystemExit):
                voice.timed({"seg": "facts", "text": "Lawmakers of both parties want a vote."}, "x.wav")

    def test_no_whisper_means_no_timed_captions(self):
        from unittest import mock
        with mock.patch.dict(os.environ, {"WHISPER": "", "WHISPER_MODEL": ""}), self.assertRaises(RuntimeError):
            voice.hear_words("x.wav")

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


    def test_signoff_question_only_cues_after_last_word(self):
        segs = {"signoff": {"start": 10.0, "vs": 10.3, "iv": [[0, 2.0, "Democrats, or Niska too?"]]}}
        s = plan.signoff_cues(segs)
        self.assertEqual(s["tag"], 10.3)
        self.assertGreater(s["url"], s["lead_end"]); self.assertGreater(s["dot"], s["url"])
        self.assertEqual(len(plan.captions_signoff_lead(segs, s)[0]["w"]), 4)

    def test_captions_are_whole_lines_with_word_times(self):
        """Max 12-19: the better subtitles: each voiced line is one run with every word timed (the stage pages it into
        two filling lines and shows a word when it is spoken), punctuation kept, nothing after the payoff's cut."""
        segs = {"b0": {"vs": 0, "iv": [[0, 1, "Title."]]},
                "b1": {"vs": 2.0, "iv": [[0, 3, "First, who is who and what happened."]]},
                "b2": {"vs": 6.0, "iv": [[0, 2, "Only one of ten."], [2, 4, "After the cut."]]},
                "signoff": {"vs": 12.0, "iv": [[0, 1, "litmusreport.com"]]}}
        caps = plan.captions(segs, ["b0", "b1", "b2", "signoff"], payoff_t=8.05)
        self.assertEqual([c["t"] for c in caps], ["First, who is who and what happened.", "Only one of ten."])
        w = caps[0]["w"]
        self.assertEqual([x[0] for x in w][-1], "happened.")
        self.assertTrue(all(a[1] < b[1] for a, b in zip(w, w[1:])))
        self.assertAlmostEqual(w[0][1], 2.0); self.assertAlmostEqual(caps[0]["b"], 5.0)


def tl(**kw):
    base = {"x0": 60, "total": 70.0, "opening": {"end": 1.32}, "payoff": {"lines": ["a", "b"]}, "signoff": {"start": 64.8},
            "echo": {"html": "If the price is me, I'm ready yesterday.", "tin": 50.0, "tout": 54.0}, "beats": []}
    base.update(kw); return base


def beat(kind, html, tin, tout):
    return {"id": "b9", "items": [{"kind": kind, "html": html, "tin": tin, "tout": tout}]}


class SignoffCues(unittest.TestCase):
    def test_follow_ask_gets_its_own_cues(self):
        """Max 12-19: the sign-off asks viewers to follow; the card shows the ask as it is voiced and slams "facts", so the
        outro is never still past 3 s (the survivor cut sat still 4.4 s on a card that only moved on "dot com")."""
        segs = {"signoff": {"vs": 10.0, "start": 10.0, "iv": [[0, 6, "The full story is at litmus report dot com. Follow Litmus for the facts."]]}}
        c = plan.signoff_cues(segs)
        self.assertLess(c["dot"], c["follow"])
        self.assertLess(c["follow"], c["facts"])

    def test_tagline_before_the_url(self):
        """12-20 (the sign-off Max approved): "Some headlines are facts ... Litmus shows you which is which. litmus report dot
        com. Follow Litmus for the facts." The URL slams on "litmus report", not the tagline's "Litmus"; "facts" is the one
        after "follow"; the tagline is captioned until the URL."""
        line = "Some headlines are facts. Some are opinions. Litmus shows you which is which. litmus report dot com. Follow Litmus for the facts."
        segs = {"signoff": {"vs": 10.0, "start": 10.0, "iv": [[0, 10, line]]}}
        c = plan.signoff_cues(segs)
        W = plan.words(segs["signoff"])
        at = lambda i: W[i]["t"]
        self.assertAlmostEqual(c["url"], round(at(13) - 0.05, 3))   # "litmus" of "litmus report"
        self.assertLess(c["url"], c["dot"]); self.assertLess(c["dot"], c["follow"]); self.assertLess(c["follow"], c["facts"])
        self.assertAlmostEqual(c["facts"], round(at(21), 3))
        cap = plan.captions_signoff_lead(segs, c)
        self.assertEqual(cap[0]["t"], "Some headlines are facts. Some are opinions. Litmus shows you which is which.")
        self.assertLessEqual(cap[0]["b"], c["url"] + 0.06)

    def test_plain_signoff_is_not_captioned(self):
        segs = {"signoff": {"vs": 10.0, "start": 10.0, "iv": [[0, 3, "The full story is at litmus report dot com."]]}}
        c = plan.signoff_cues(segs)
        self.assertEqual(plan.captions_signoff_lead(segs, c), [])
        self.assertAlmostEqual(c["url"], plan.resolve("litmus-0.05", "signoff", segs))

    def test_plain_signoff_has_no_follow_cue(self):
        segs = {"signoff": {"vs": 10.0, "start": 10.0, "iv": [[0, 3, "The full story is at litmus report dot com."]]}}
        c = plan.signoff_cues(segs)
        self.assertNotIn("follow", c)
        self.assertNotIn("facts", c)


class Acronyms(unittest.TestCase):
    def test_voiced_acronym_fails_with_the_name(self):
        """Max 12-19: "the robot pronounced AP oddly. So can we just say Associated Press?" Confusing acronyms are said as names."""
        prod = {"date": "2026-12-19", "beats": [{"id": "b4", "line": "AP's opening never says survivors had sued."}], "signoff": {"line": "x"}}
        p = cp.acronym_problems(prod)
        self.assertEqual(len(p), 1)
        self.assertIn("Associated Press", p[0])

    def test_names_and_known_acronyms_pass(self):
        prod = {"date": "2026-12-19", "beats": [{"id": "b1", "line": "CBS and the BBC: Blanche's DOJ. The Associated Press's opening."}],
                "signoff": {"line": "Follow Litmus for the facts."}}
        self.assertEqual(cp.acronym_problems(prod), [])
        self.assertEqual(cp.acronym_problems({**prod, "date": "2026-12-18", "beats": [{"id": "b", "line": "AP"}]}), [])

    def test_glossary_jargon_fails_with_its_spoken_name(self):
        """Max 12-19: Washington jargon ("CR") is said as its name; plurals and fiscal-year numbers are caught too."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "glossary"))
            json.dump({"version": "1.0.0", "terms": [
                {"id": "continuing-resolution", "term": "continuing resolution", "acronyms": ["CR", "CRs"], "spoken": "continuing resolution"},
                {"id": "fiscal-year", "term": "fiscal year", "acronyms": ["FY"], "spoken": "fiscal year"}]},
                open(os.path.join(d, "glossary", "washington.json"), "w"))
            prod = {"date": "2026-12-19", "beats": [{"id": "b2", "line": "Congress passed two CRs for FY2027."}], "signoff": {"line": "x"}}
            p = cp.acronym_problems(prod, d)
            self.assertEqual(len(p), 2)
            self.assertIn('"CR": say the name ("continuing resolution")', p[0])
            self.assertIn('"FY": say the name ("fiscal year")', p[1])
            ok = {**prod, "beats": [{"id": "b2", "line": "Congress passed a continuing resolution for fiscal year twenty twenty-seven."}]}
            self.assertEqual(cp.acronym_problems(ok, d), [])


class QuotedQuote(unittest.TestCase):
    def test_quote_with_inner_quotes_matches(self):
        # 12-20: a justFacts line carrying Massie's words in quotation marks never matched the JSON-escaped page
        p, html = mini()
        line = 'Massie said: "maybe she worked for some of these people."'
        html = html.replace('"title": "Senate passes the bill"', '"title": "Senate passes the bill", "note": ' + json.dumps(line))
        p["beats"][2]["show"].append({"quote": line, "in": "start", "out": "end"})
        self.assertFalse(any("maybe she worked" in e for e in cp.check(p, html)[0]))
        p["beats"][2]["show"][-1]["quote"] = 'Massie said: "she worked for some of these people."'
        self.assertTrue(any("not on the page word for word" in e for e in cp.check(p, html)[0]))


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

    def test_zero_is_a_count(self):
        p, html = mini()
        p["played_down"] = {"n": 0, "of": 2}
        p["beats"][2]["line"] = p["beats"][2]["line"].replace("One of two played it down.", "Zero of two played it down.")
        for it in p["beats"][2]["show"]:
            for k in ("strip", "quote"):
                if k in it: it[k] = it[k].replace("1 of 2", "0 of 2")
        self.assertEqual([e for e in cp.check(p)[0] if "played" in e], [])
        self.assertTrue(any("but the page says 1 of 2" in e for e in cp.check(p, html)[0]))
        self.assertEqual(cp.page_played_down({"bodyHtml": "<p>0 of 25 reports played something down</p>"}), (0, 25))
        # 12-22: the left-out chart's last bars sit right before the count; the gap may not hold another "N of M"
        self.assertEqual(cp.page_played_down({"bodyHtml": "<li>Red Cross can stay 11 of 18</li><li>No other bidders 12 of 18</li><p>7 of 18 reports played something down</p>"}), (7, 18))
        p["played_down"] = {"n": 0, "of": 0}
        self.assertTrue(any("of > 0" in e for e in cp.check(p)[0]))

    def test_say_changes_only_the_spoken_words(self):
        import voice
        self.assertEqual(voice.spoken("Her email to Ghislaine Maxwell.", {"Ghislaine": "Jih-lane"}), "Her email to Jih-lane Maxwell.")
        self.assertEqual(voice.spoken("Ghislaines", {"Ghislaine": "Jih-lane"}), "Ghislaines")
        self.assertEqual(voice.spoken("No names.", {}), "No names.")

    def test_rendered_count_is_page_text(self):
        # 12-20 spine A: "5 of 25 say what the files ..." is printed by the page's script ({{count:files}} of {{N}}),
        # so it is in the rendered text only; a stat chip quoting it must still match the page word for word
        dd = {"bodyHtml": "<p><b>{{count:files}} of {{N}}</b> say what the files already released hold about her</p>"}
        self.assertNotIn(cp.norm("5 of 25 say what"), cp.page_blob(dd, {}))
        self.assertIn(cp.norm("5 of 25 say what"), cp.page_blob(dd, {}, "5 of 25 say what the files already released hold about her"))
        self.assertIn(cp.norm('Massie said: "maybe'), cp.page_blob({"x": 'Massie said: "maybe she"'}, {}))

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
        os.environ["LITMUS_SCHEDULED_HELD"] = "1"
        try: self.assertEqual(cp.page_approval({"date": "2026-12-20"}), [])   # the held scheduled build (Max 12-19)
        finally: del os.environ["LITMUS_SCHEDULED_HELD"]
        self.assertTrue(cp.page_approval({"date": "2026-12-20"}))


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


class PlainEvent(unittest.TestCase):
    """Max 2026-12-18 (Massie video): name what happened plainly; no "his bill" over and over."""
    def prod(self, **kw):
        p = {"date": "2026-12-19", "event": {"terms": ["veto override", "Epstein files"], "why": "takes two thirds of both the House and the Senate"},
             "beats": [{"id": "b0", "line": "Massie lost. His Epstein files bill won the veto override."},
                       {"id": "facts", "line": "Trump vetoed the Epstein files bill. A veto override takes two thirds of both the House and the Senate."},
                       {"id": "b1", "line": "Only twenty-one of 127 reports say Massie led it."}],
             "signoff": {"line": "The full story is at litmus report dot com."}}
        p.update(kw); return p

    def test_plain_passes(self):
        self.assertEqual(cp.plain_event_problems(self.prod()), [])

    def test_missing_block_fails(self):
        p = self.prod(); p.pop("event")
        self.assertTrue(any('no "event" block' in e for e in cp.plain_event_problems(p)))

    def test_term_not_said_early_fails(self):
        p = self.prod(); p["beats"][0]["line"] = "Massie lost. His bill beat Trump."; p["beats"][1]["line"] = "The House voted. It takes two thirds of both the House and the Senate."
        errs = cp.plain_event_problems(p)
        self.assertTrue(any('"veto override"' in e for e in errs) and any('"Epstein files"' in e for e in errs))

    def test_why_not_said_fails(self):
        p = self.prod(); p["beats"][1]["line"] = "Trump vetoed the Epstein files bill. The veto override passed."
        self.assertTrue(any("why it matters" in e for e in cp.plain_event_problems(p)))

    def test_vague_bill_repetition_fails(self):
        p = self.prod(); p["beats"][2]["line"] = "The bill passed. His bill won. The bill is law."
        self.assertTrue(any("3 times" in e for e in cp.plain_event_problems(p)))

    def test_older_pieces_exempt(self):
        p = self.prod(date="2026-12-18"); p.pop("event")
        self.assertEqual(cp.plain_event_problems(p), [])

def test_a_clipped_take_is_caught():
    """Max 2026-12-23: the anchor was clipped. Levels are from the two real takes of the Eisenkot Deep Dive video."""
    import voice
    quiet, talk = [-61] * 40, [-20] * 100
    assert voice.clipped([-24] + talk + quiet)[0]                       # "Litmus" began inside its first sound
    assert not voice.clipped([-42] + talk + quiet)[0]
    cut, end = voice.clipped([-42] + talk + quiet + [-38, -29, -27, -25, -21])   # half a sound after "agreed"
    assert not cut and 1.01 < end < 1.41
    assert voice.clipped([-42] + talk + [-61] * 10 + [-30] * 20)[1] is None      # a real last word stays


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


class TestPieceKeys(unittest.TestCase):
    """A piece's key covers only what it shows (2026-12-18: a re-run after a one-beat fix reused 0 of 21 pieces, because
    every key held the whole stage DOM, hidden beats included, and every byte of assets/ and layers/)."""
    JS = """import { renderPieces, shownHtml, keyWithFiles, fileHasher } from %s;
import { writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const [dir, d, btext] = JSON.parse(process.env.ARGS);
const u = (n) => pathToFileURL(d + '/' + n).href;
// the stage: every beat's element is always in the DOM; frame() sets opacity 0 on the ones not on screen
const beats = [[0, 5, `<div class="it img"><img src="${u('a.png')}"></div>`], [5, 10, `<div class="it strip">${btext}</div>`],
               [10, 15, `<div class="it img" style="background-image: url(&quot;${u('b.png')}&quot;)"></div>`]];
let t = 0;
globalThis.document = { getElementById: () => ({ children: beats.map(([a, b, h]) => ({ style: { opacity: t >= a && t < b ? '1' : '0' }, outerHTML: h })) }) };
const hashOf = fileHasher();
const r = await renderPieces({ N: 450, FPS: 30, CHUNK: 5, baseKey: 'k', dir,
  frameKey: async (f) => { t = f / 30; return keyWithFiles(shownHtml('root'), hashOf); },
  draw: async (a, b, tmp) => writeFileSync(tmp, 'x') });
console.log(JSON.stringify(r.drawn));"""

    def drawn(self, dir_, d, btext="Two of three played it down"):
        import subprocess
        js = self.JS % json.dumps("file://" + os.path.join(HERE, "chunks.mjs"))
        out = subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True,
                             env={**os.environ, "ARGS": json.dumps([dir_, d, btext])}).stdout
        return json.loads(out)

    def test_only_the_changed_beats_pieces_redraw(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            d, cd = os.path.join(root, "assets"), os.path.join(root, "chunks")
            os.makedirs(d)
            for n in ("a.png", "b.png"): open(os.path.join(d, n), "wb").write(n.encode())
            self.assertEqual(self.drawn(cd, d), [0, 5, 10])
            self.assertEqual(self.drawn(cd, d), [])                                    # same inputs: every piece reused
            open(os.path.join(d, "stamp.json"), "w").write("{\"rendered_at\": \"now\"}")
            open(os.path.join(d, "unused.png"), "wb").write(b"new bytes")
            self.assertEqual(self.drawn(cd, d), [])                                    # files no frame shows: nothing redraws
            self.assertEqual(self.drawn(cd, d, "One of three played it down"), [5])   # one beat's text: only its piece
            open(os.path.join(d, "b.png"), "wb").write(b"recaptured")
            self.assertEqual(self.drawn(cd, d, "One of three played it down"), [10])  # one beat's graphic: only its piece

    def test_file_refs_from_markup(self):
        import subprocess
        js = ("import { fileRefs } from %s;\nconsole.log(JSON.stringify(fileRefs("
              "'<img src=\"file:///w/assets/x%%20y.png\"><i style=\"background-image: url(&quot;file:///w/assets/f.png&quot;)\"></i>"
              "<style>@font-face{src:url(file:///f/a.woff2)}</style><img src=\"file:///w/assets/x%%20y.png\">')));") % json.dumps("file://" + os.path.join(HERE, "chunks.mjs"))
        out = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, ["/f/a.woff2", "/w/assets/f.png", "/w/assets/x y.png"])


def _one_pass_scan(frames_, bg, fps=30):
    """checks.scan as it was before per-piece scans (one pass over the whole file): the reference the merge must match."""
    import numpy as np
    import checks as C
    x0, x1, y0, y1 = C.BOX
    plate = bg[y0:y1, x0:x1].astype(np.int16)
    blanks, prev, run, longest, at = [], None, 0, 0, 0
    thin, thin_run, thin_at, thin_worst = 0, 0, 0, 1.0
    for i, f in enumerate(frames_):
        frac = float((np.abs(f[y0:y1, x0:x1].astype(np.int16) - plate) > C.DIFF).mean())
        if frac < C.BLANK_MIN and i / fps >= C.PICKUP: blanks.append(round(i / fps, 2))
        if i / fps >= C.DENSITY_FROM:
            thin_run = thin_run + 1 if frac < C.DENSITY_MIN else 0
            if thin_run > thin: thin, thin_at = thin_run, i
            if frac < thin_worst: thin_worst = frac
        if prev is not None:
            moved = int((np.abs(f.astype(np.int16) - prev) > C.MOVED_PX).sum())
            run = run + 1 if moved < C.MOVED_MIN else 0
            if run > longest: longest, at = run, i
        prev = f.astype(np.int16)
    return blanks, longest / fps, round((at - longest) / fps, 2), thin / fps, round((thin_at - thin) / fps, 2), round(thin_worst, 3)


class TestPieceScans(unittest.TestCase):
    """checks.py scans only the pieces drawn this run and reuses stored scans for the rest; runs crossing a piece edge count whole."""
    def clip(self, rng, n):
        """Frames that are blank (the plate), sparse (a small patch drawn) or full, each held still or moving, in stretches."""
        import numpy as np
        import checks as C
        bg = np.full((C.H, C.W), 40, np.uint8)
        x0, x1, y0, y1 = C.BOX
        out, k = [], 0
        while len(out) < n:
            kind, hold, still = rng.choice(["blank", "sparse", "full"]), int(rng.integers(5, 90)), bool(rng.integers(0, 2))
            for j in range(hold):
                f = bg.copy()
                if kind != "blank":
                    w = (x1 - x0) // (8 if kind == "sparse" else 1)
                    f[y0:y1, x0:x0 + w] = 200
                if not still: f[0:20, (k * 7) % (C.W - 20):(k * 7) % (C.W - 20) + 20] = 255
                out.append(f); k += 1
        return bg, out[:n]

    def test_merged_pieces_match_one_pass(self):
        import numpy as np
        import checks as C
        rng = np.random.default_rng(7)
        for trial in range(25):
            bg, fr = self.clip(rng, int(rng.integers(200, 700)))
            per = int(rng.choice([30, 75, 150]))
            pieces = [C.scan_piece(iter(fr[a:a + per]), bg, a) for a in range(0, len(fr), per)]
            self.assertEqual(C.merge_pieces(pieces), _one_pass_scan(fr, bg), f"trial {trial}")

    def test_run_across_piece_edges(self):
        import numpy as np
        import checks as C
        bg = np.full((C.H, C.W), 40, np.uint8)
        x0, x1, y0, y1 = C.BOX
        sparse = bg.copy(); sparse[y0:y1, x0:x0 + 5] = 200
        full = bg.copy(); full[y0:y1, x0:x1] = 200
        fr = [full.copy() for _ in range(90)] + [sparse.copy() for _ in range(120)] + [full.copy() for _ in range(90)]
        for i in range(0, 300, 2): fr[i][0:10, 0:30] = 255   # something moves every frame except the still stretch below
        for i in range(140, 300): fr[i] = fr[139].copy() if i < 260 else fr[i]
        pieces = [C.scan_piece(iter(fr[a:a + 50]), bg, a) for a in range(0, 300, 50)]
        got = C.merge_pieces(pieces)
        self.assertEqual(got, _one_pass_scan(fr, bg))
        self.assertGreater(got[3], C.DENSITY_MAX_SECS)  # the 4 s sparse stretch spans three 50-frame pieces
        self.assertGreater(got[1], C.FROZEN_MAX)        # so does the 4 s frozen stretch

    def test_only_drawn_pieces_are_scanned(self):
        import subprocess, tempfile
        import numpy as np
        import checks as C
        with tempfile.TemporaryDirectory() as d:
            bg = np.full((C.H, C.W), 40, np.uint8)
            files = []
            for k, src in enumerate(["testsrc2=s=270x480:r=30:d=2", "color=c=gray:s=270x480:r=30:d=2", "testsrc=s=270x480:r=30:d=2"]):
                f = os.path.join(d, f"{k:06d}-{k}.mp4")
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", src, "-pix_fmt", "yuv420p", "-c:v", "libx264", f], check=True)
                files.append(f)
            lst = os.path.join(d, "list.txt"); open(lst, "w").write("\n".join(f"file '{f}'" for f in files))
            whole = os.path.join(d, "silent.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", whole], check=True)
            render = {"pieces": [{"c0": 60 * k, "c1": 60 * k + 60, "file": f, "drawn": True} for k, f in enumerate(files)]}
            ref = C.scan(whole, bg)
            got, n = C.scan_by_piece(render, bg)
            self.assertEqual((got, n), (ref, {"pieces_scanned": 3, "pieces_reused": 0}))
            for p in render["pieces"]: p["drawn"] = False
            self.assertEqual(C.scan_by_piece(render, bg), (ref, {"pieces_scanned": 0, "pieces_reused": 3}))
            render["pieces"][1]["drawn"] = True
            self.assertEqual(C.scan_by_piece(render, bg), (ref, {"pieces_scanned": 1, "pieces_reused": 2}))
            render["pieces"][2]["file"] = os.path.join(d, "gone.mp4")
            self.assertIsNone(C.scan_by_piece(render, bg))   # a missing piece: checks.py scans silent.mp4 whole


class BalanceAndThumb(unittest.TestCase):
    """Max 2026-12-18: hot cards balanced left/right (PR 262); thumbnail strip "One story. N reports." under the spine hook."""
    LEANS = {"jezebel": "left", "huffpost": "left", "dailywire": "right", "washingtonexaminer": "right", "cbsnews": "center-left"}
    STORY = {"members": [{"outletName": "Jezebel", "composite": 5.0}, {"outletName": "HuffPost", "composite": 4.0},
                         {"outletName": "The Daily Wire", "composite": 4.8}, {"outletName": "CBS News", "composite": 1.2}]}

    def prod(self, outlets):
        G = {f"c{i}": {"section": "belief", "card": {"outlet": o, "heat": h, "headline": "x"}} for i, (o, h) in enumerate(outlets)}
        return {"date": "2026-12-19", "graphics": G, "beats": [{"id": "b0"}, {"id": "b1", "show": [{"g": k} for k in G]}],
                "thumbnail": {"cards": [], "hook": "One story. 4 reports."}}

    def test_one_sided_hot_cards_fail(self):
        p = cp.balance_problems(self.prod([("Jezebel", 5.0), ("HuffPost", 4.0), ("CBS News", 1.2)]), self.STORY, self.LEANS)
        self.assertTrue(p and "no right-leaning" in p[0] and "The Daily Wire" in p[0], p)

    def test_balanced_passes_and_no_other_side_passes(self):
        self.assertEqual(cp.balance_problems(self.prod([("Jezebel", 5.0), ("The Daily Wire", 4.8)]), self.STORY, self.LEANS), [])
        story = {"members": [m for m in self.STORY["members"] if m["outletName"] != "The Daily Wire"]}
        self.assertEqual(cp.balance_problems(self.prod([("Jezebel", 5.0), ("HuffPost", 4.0)]), story, self.LEANS), [])

    def test_missing_leans_fail_closed(self):
        self.assertTrue(cp.balance_problems(self.prod([("Jezebel", 5.0)]), self.STORY, None))

    def test_thumbnail_strip(self):
        p = self.prod([])
        self.assertEqual(cp.thumb_franchise_problems(p, {"MX": [1, 2, 3, 4]}, self.STORY), [])
        self.assertTrue(cp.thumb_franchise_problems(p, {"MX": [1] * 9}, {"members": [1] * 8}))
        p["thumbnail"]["hook"] = "Massie lost."
        self.assertTrue(cp.thumb_franchise_problems(p))
        p["date"] = "2026-12-18"
        self.assertEqual(cp.thumb_franchise_problems(p), [])


class HotCalmPairs(unittest.TestCase):
    """Max 2026-12-23: The Blaze hot on "thwarted" beside a calm Axios "thwart Iran's chemical weapons program"."""
    BLAZE = ("The Blaze", 3.7, "Netanyahu claims he tried to jump-start Iran war during ouster — but was *thwarted* by successor")
    AXIOS = ("Axios", 1.0, "Eisenkot says he and Trump agreed to thwart Iran's chemical weapons program")
    EXAMINER = ("Washington Examiner", 1.0, "Trump on US aid to Israel: ‘They don’t need it anymore’")
    JPOST = ("The Jerusalem Post", 1.0, "Gadi Eisenkot, Donald Trump agree to prevent Iran from developing chemical weapons")

    def run_pairs(self, cards, page, date="2026-12-24", thumb=(), hl=None):
        card = lambda c: {"outlet": c[0], "heat": c[1], "headline": c[2]}
        G = {f"c{i}": {"card": card(c)} for i, c in enumerate(cards)}
        prod = {"date": date, "graphics": G, "thumbnail": {"cards": [card(c) for c in thumb]},
                "beats": [{"id": "b0"}, {"id": "b1", "show": [{"g": k, "hl": [{"p": hl}] if hl and k == "c0" else []} for k in G]}]}
        return cp.pair_problems(prod, {"members": [{"outletName": o, "composite": h, "title": t.replace("*", "")} for o, h, t in page]})

    def test_the_1223_cards_fail_twice_and_name_a_better_calm_card(self):
        p = self.run_pairs([self.BLAZE, self.AXIOS], [self.BLAZE, self.AXIOS, self.EXAMINER, self.JPOST])
        self.assertEqual(len(p), 2, p)
        self.assertIn("thwart", p[0]); self.assertIn("weapons", p[1])
        for x in p: self.assertIn("Washington Examiner", x); self.assertNotIn("Jerusalem Post", x)

    def test_a_calm_card_with_neither_passes(self):
        page = [self.BLAZE, self.AXIOS, self.EXAMINER]
        self.assertEqual(self.run_pairs([self.BLAZE, self.EXAMINER], page), [])
        self.assertEqual(self.run_pairs([self.BLAZE, self.AXIOS], page, date="2026-12-23"), [])

    def test_the_underline_counts_as_a_mark_and_the_thumbnail_is_checked(self):
        bare = (self.BLAZE[0], self.BLAZE[1], self.BLAZE[2].replace("*", ""))
        self.assertIn("thwart", self.run_pairs([bare, self.AXIOS], [self.BLAZE, self.AXIOS], hl="thwarted")[0])
        self.assertIn("thumbnail", self.run_pairs([], [self.BLAZE, self.AXIOS], thumb=[self.BLAZE, self.AXIOS])[0])

    def test_a_story_with_only_grim_calm_headlines_can_still_ship(self):
        self.assertEqual(self.run_pairs([("Raw Story", 4.0, "A *cartoonish* mess"), self.JPOST], [self.JPOST]), [])

    def test_the_topic_is_not_a_loaded_word(self):
        page = [("A", 4.0, "A *reckless Cuba gamble*")] + [("B", 1.0, f"Cuba talks, day {i}") for i in range(4)]
        self.assertEqual(self.run_pairs(page[:2], page), [])


class PayoffCue(unittest.TestCase):
    """Massie 12-18: a closing-beat cue that names a word after the payoff word now fails with a plain reason."""
    def build(self, item_in):
        prod = {"date": "2026-12-19", "graphics": {}, "thumbnail": {},
                "beats": [{"id": "b0", "line": "Hook."}, {"id": "b1", "line": "He lost his seat. His bill won anyway.",
                                                          "show": [{"quote": "He lost his seat.", "in": item_in}]}],
                "closing": {"beat": "b1", "payoff": {"lines": ["His bill", "won."], "in": "his#1"}}}
        v = {"segs": [{"seg": "b0", "secs": 2.0, "iv": [[0, 2.0, "Hook."]]},
                      {"seg": "b1", "secs": 6.0, "iv": [[0, 0.5, "He"], [0.6, 1.0, "lost"], [1.1, 1.5, "his"], [1.6, 2.0, "seat."],
                                                        [2.5, 3.0, "His"], [3.1, 3.6, "bill"], [3.7, 4.2, "won"], [4.3, 5.5, "anyway."]]},
                      {"seg": "signoff", "secs": 3.0, "iv": [[0, 0.5, "The"], [0.6, 1.2, "full"], [1.3, 2.0, "litmus"], [2.1, 2.5, "dot"], [2.6, 3.0, "com."]]}]}
        return plan.build(prod, v, {})

    def test_cue_after_payoff_fails_plainly(self):
        with self.assertRaises(plan.PlanError) as e:
            self.build("won")
        self.assertIn("before the payoff word", str(e.exception))

    def test_cue_before_payoff_passes(self):
        self.build("lost")


class Counts(unittest.TestCase):
    """Max 2026-12-18: what the video says and shows matches the page; a count the page never prints is a recount."""
    PROD = {"date": "2026-12-19", "beats": [{"id": "b0", "line": "Hook."},
            {"id": "b3", "line": "Only twenty-one of 127 reports say he led it.", "show": [{"strip": "21 of 127 say he led it"}]}]}

    def test_page_count_passes(self):
        self.assertEqual(cp.count_problems(self.PROD, "Only 21 of 127 reports say he led or sponsored it."), [])

    def test_recount_fails_in_strip_and_line(self):
        p = cp.count_problems(self.PROD, "Only 20 of 127 reports say he led it.")
        self.assertEqual(len(p), 2, p)

    def test_small_phrases_and_old_dates_ignored(self):
        q = {"date": "2026-12-19", "beats": [{"id": "b0"}, {"id": "b1", "line": "One of the two chambers voted.", "show": []}]}
        self.assertEqual(cp.count_problems(q, ""), [])
        self.assertEqual(cp.count_problems({**self.PROD, "date": "2026-12-18"}, ""), [])


class CoverAndPeakFix(unittest.TestCase):
    """2026-12-19 Deep Dive run: the ink cover was refused (too close to 12-16) and the mix failed true peak. Both now fix themselves."""
    def test_render_picks_a_free_cover_theme(self):
        src = open(os.path.join(os.path.dirname(__file__), "render.mjs")).read()
        self.assertIn("cover_gate.py", src); self.assertIn("thumbnail.theme", src)

    def test_free_look_skips_a_used_ink(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools")); import cover_gate
        free = cover_gate.free_looks("headlines", [{"day": "2026-12-16", "look": "headlines|ink|plain"}], "2026-12-19")
        self.assertNotIn("headlines|ink|plain", free); self.assertTrue(free)

    def test_mix_limits_true_peak(self):
        src = open(os.path.join(os.path.dirname(__file__), "..", "tools", "story_mix.py")).read()
        self.assertIn("alimiter", src.split("loudnorm")[1])

    def test_mix_nudges_gain_into_the_loudness_window(self):
        # 12-21 graveyard 30-second cut: one-pass loudnorm landed -15.1 LUFS and the mix failed its own -14..-15 check
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools")); import story_mix
        self.assertEqual(story_mix.next_gain(-15.1, 0.0), 0.6)
        self.assertEqual(story_mix.next_gain(-13.6, 0.6), -0.3)
        self.assertEqual(story_mix.next_gain(-14.5, 0.4), 0.4)

    def test_auto_theme_prefers_dark_and_mix_steps_limiter_down(self):
        here = os.path.dirname(__file__)
        self.assertIn('"blue", "teal"', open(os.path.join(here, "render.mjs")).read())
        self.assertIn("limit *=", open(os.path.join(here, "..", "tools", "story_mix.py")).read())
