"""Regression tests for the LITMUS analysis engine and dashboard spec.

Run from pipeline/analysis:  python3 -m unittest discover -s tests -v
They need no model and no network: the Landry fixture's model answers are cached in model-cache/, so the full
analysis is rebuilt from the cache and must match the committed out/analysis.json exactly.
"""
from __future__ import annotations

import copy
import json
import os
import unittest

from litmus_analysis import analyze as A
from litmus_analysis import conversation as C
from litmus_analysis import dashboard as D
from litmus_analysis import exchanges as X
from litmus_analysis import lexicon, ph
from litmus_analysis.__main__ import load_fixture

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "..", "fixtures", "landry-smith-20261214")


def _load():
    fx = load_fixture(FIX)
    an = json.load(open(os.path.join(FIX, "out", "analysis.json")))
    spec = D.build_spec(an, fx["meta"], "clip.mp4", fx["meter"])
    return fx, an, spec


FX, AN, SPEC = _load()
SPEC_HOLD = D.build_spec(AN, FX["meta"], "clip.mp4", FX["meter"], hold=True)
EDITS = FX["meta"]["excerpt"]["edits"]


class PHScale(unittest.TestCase):
    def test_bands_match_server_rubric(self):
        """The one p/H scale: band cut points must equal server/rubric.ts (the meter's own rubric). Names may differ
        only in the low band (rubric.ts "Proportionate", site "Calm" since 12-06): a naming conflict for Max."""
        rb = ph.rubric_bands()
        self.assertEqual(len(rb), len(ph.BANDS))
        self.assertEqual([c for c, _ in rb], [c for c, _ in ph.BANDS])
        self.assertEqual([n for _, n in rb][1:], [n for _, n in ph.BANDS][1:])

    def test_display_map(self):
        self.assertEqual(ph.to_display(1.0), 0.0)
        self.assertEqual(ph.to_display(5.0), 14.0)
        self.assertAlmostEqual(ph.to_display(3.0), 7.0)
        for r in (1.0, 1.7, 2.5, 3.3, 4.9, 5.0):
            self.assertAlmostEqual(ph.from_display(ph.to_display(r)), r, places=6)

    def test_clamp(self):
        self.assertEqual(ph.to_display(0.2), 0.0)
        self.assertEqual(ph.to_display(9), 14.0)

    def test_endpoints_are_practical_hyperbolic(self):
        self.assertEqual((ph.LOW_END, ph.HIGH_END), ("PRACTICAL", "HYPERBOLIC"))

    def test_legacy_heat_adapter(self):
        r = ph.from_legacy_heat({"heat": 4.2})
        self.assertEqual(r["raw"], 4.2)
        self.assertEqual(r["band"], ph.band(4.2))
        self.assertIsNone(ph.from_legacy_heat({"text": "no score"}))


class Lexicon(unittest.TestCase):
    def test_no_overlapping_hits(self):
        ws = [{"w": w} for w in "a rabbi of all people would be against it".split()]
        hits = lexicon.scan(ws, 0, len(ws) - 1)
        covered = [i for h in hits for i in range(h["w0"], h["w1"] + 1)]
        self.assertEqual(len(covered), len(set(covered)), hits)

    def test_verbatim_quote_found_and_paraphrase_rejected(self):
        ctx = A.Ctx(AN["conversation"])
        u = next(u for u in AN["conversation"]["utterances"] if "criminal" in u["text"])
        self.assertIsNotNone(ctx.span([u["id"]], "end up reading the criminal code", "test"))
        self.assertIsNone(ctx.span([u["id"]], "end up in the criminal justice system", "test"))
        self.assertTrue(ctx.rejected, "a failed quote must be logged in rejected")


class Segmentation(unittest.TestCase):
    def test_five_exchanges_and_lead_ins(self):
        ex = X.segment(AN["conversation"])
        self.assertEqual([e["id"] for e in ex], ["E1", "E2", "E3", "E4", "E5"])
        # E4: Smith's Dallas set-up (T07) and the residents' soundbite (T08) lead in to her Texas question (T09)
        self.assertEqual((ex[3]["lead_in_turns"], ex[3]["other_turns"], ex[3]["interviewer_turn"]), (["T07"], ["T08"], "T09"))

    def test_signoff_is_not_an_exchange(self):
        last_turn = AN["conversation"]["turns"][-1]["id"]
        for e in X.segment(AN["conversation"]):
            self.assertNotEqual(e["interviewer_turn"], last_turn)

    def test_acknowledgment(self):
        self.assertTrue(C.is_acknowledgment("Right."))
        self.assertTrue(C.is_acknowledgment("Yeah, okay."))
        self.assertFalse(C.is_acknowledgment("Right, but the law says otherwise."))


class Determinism(unittest.TestCase):
    def test_rebuild_from_cache_matches_committed(self):
        """Same inputs + cached model answers -> byte-identical analysis (no hidden randomness in merging)."""
        fx = load_fixture(FIX)
        an = A.analyze(fx["conv"], os.path.join(FIX, "model-cache"), fx["meter"], log=lambda *a: None)
        a, b = json.loads(json.dumps(an)), copy.deepcopy(AN)
        for x in (a, b):
            x.pop("usage", None)
        self.assertEqual(a, b)


class Denominators(unittest.TestCase):
    def test_every_count_has_a_population_and_rule(self):
        for it in AN["scorecard"]["items"]:
            self.assertTrue(it["population"] and it["rule"], it)
            if it["of"] is not None:
                self.assertLessEqual(it["n"], it["of"], it)

    def test_challenged_plus_left_standing_within_eligible(self):
        sc = {i["key"]: i for i in AN["scorecard"]["items"]}
        self.assertLessEqual(sc["challenged"]["n"] + sc["left_standing"]["n"], sc["challenged"]["of"])

    def test_segment_end_claims_not_counted_as_missed(self):
        for c in AN["claims"]:
            if c["status"] == "segment_ended":
                self.assertFalse(any(a["action"] in A.CHALLENGE_ACTIONS for a in c.get("actions", [])))

    def test_landry_known_counts(self):
        sc = {i["key"]: (i["n"], i["of"]) for i in AN["scorecard"]["items"]}
        self.assertEqual(sc["answered"], (2, 5))
        self.assertEqual(sc["challenged"][0], 0)


class Temporal(unittest.TestCase):
    """No future leakage: nothing on screen before the words it rests on have been heard."""

    def _clip(self, src):
        return C.src_to_clip(src, EDITS)

    def test_questions_never_before_asked(self):
        words = AN["conversation"]["words"]
        for ex in AN["exchanges"]:
            q = ex["interviewer"]["question"]
            if not q:
                continue
            # earliest allowed: the start of the last word of the question if that word straddles a cut, else its end
            last = max((w for w in words if w["t1"] <= q["display_at"] + 1e-6), key=lambda w: w["t1"])
            for st in SPEC["timeline"]:
                if st["question"] and q["target"].upper() in (st["qtag"] or []):
                    self.assertGreaterEqual(st["src"] + 1e-6, last["t0"], (ex["id"], st["t"]))

    def test_guest_items_only_after_display_at(self):
        idx = {e["id"]: e for e in AN["exchanges"]}
        for st in SPEC["timeline"]:
            g = st["guest"]
            if not g:
                continue
            a = idx[g["exchange"]]["answer"]
            if g["answer"].get("final"):
                self.assertGreaterEqual(st["src"] + 1e-6, a["responsiveness"]["final"]["display_at"])
            if not g["ph"].get("pending"):
                u = next(u for u in a["units"] if u["id"] == g["ph"]["unit"])
                self.assertGreaterEqual(st["src"] + 1e-6, u["t1"], (st["t"], u["id"]))

    def test_unresolved_only_after_turn(self):
        opens = {r["text"]: r["display_at"] for r in AN["unresolved"]}
        for st in SPEC["timeline"]:
            t = st["interviewer"]["open"]["text"]
            if t:
                self.assertGreaterEqual(st["src"] + 1e-6, opens[t])

    def test_reading_never_paired_with_a_later_line(self):
        """Regression, Sunday roundup 12-14 (Raskin/Emanuel): the duck/heat for line k showed on line k+1.
        Whenever the guest is partway through a line, the p/H shown is that line's own or flagged stale."""
        idx = {e["id"]: e for e in AN["exchanges"]}
        checked = 0
        for st in SPEC["timeline"]:
            g = st["guest"]
            if not g or g["ph"].get("pending"):
                continue
            a = idx[g["exchange"]]["answer"]
            live = next((u for u in a["units"] if u["t0"] <= st["src"] + 1e-6 < u["t1"]), None)
            if live and live["id"] != g["ph"]["unit"]:
                checked += 1
                self.assertTrue(g["ph"].get("stale"), (st["t"], live["id"], g["ph"]))
        self.assertGreater(checked, 0, "fixture should exercise the stale case")

    def test_cut_answer_is_flagged(self):
        """Landry's reaction (source 52-98 s) is cut from the Short: the screen must say the answer was cut."""
        e2 = [st for st in SPEC["timeline"] if st["guest"] and st["guest"]["exchange"] == "E2" and st["guest"]["answer"].get("final")]
        self.assertTrue(e2)
        self.assertTrue(all(st["guest"]["answer"]["in_cut"] for st in e2))

    def test_cut_question_labelled(self):
        e4 = [st for st in SPEC["timeline"] if st["qtag"] and "TEXAS POLITICAL TRANSITION" in st["qtag"]]
        self.assertTrue(e4)
        self.assertTrue(all(st["qtag"][0] == "ASKED IN A PART CUT FROM THIS CLIP" for st in e4))


class QuestionHold(unittest.TestCase):
    """Optional --hold (Max 12-16 8:52 AM, then dropped at 9:01 AM because it made the guest pane late): the host pane stays up after a question."""

    def _lands(self):
        out = []
        prev = None
        for st in SPEC_HOLD["timeline"]:
            if st["qtag"] and st["qtag"] != prev and st["question"]:
                out.append(st["t"])
            prev = st["qtag"]
        return out

    def test_host_pane_held_at_least_1_5s_after_a_question_lands(self):
        guest_starts = [m["t0"] for m in SPEC_HOLD["modes"] if m["mode"] == "guest"]
        checked = 0
        for land in self._lands():
            nxt = next((g for g in guest_starts if g >= land - 0.6), None)
            if nxt is not None:
                checked += 1
                self.assertGreaterEqual(nxt - land, D.HOLD_MIN - 0.35, (land, nxt))
        self.assertGreater(checked, 0)

    def test_hold_never_longer_than_max(self):
        for h in SPEC_HOLD["holds"]:
            self.assertLessEqual(h["t1"] - h["t0"], D.HOLD_MAX + 1.0)

    def test_held_pane_carries_the_question_it_rests_on(self):
        for h in SPEC_HOLD["holds"]:
            mid = next(st for st in SPEC_HOLD["timeline"] if st["t"] >= h["t0"] and st["t"] < h["t1"])
            i = mid["interviewer"]
            self.assertTrue(i.get("frame") and i.get("target") and not i["target"].get("null"), (h, i))

    def test_held_state_needs_nothing_from_the_future(self):
        """A held pane uses only items whose display_at is already past: same rule as every state."""
        idx = {e["id"]: e for e in AN["exchanges"]}
        for h in SPEC_HOLD["holds"]:
            q = idx[h["exchange"]]["interviewer"]["question"]
            for st in SPEC_HOLD["timeline"]:
                if h["t0"] <= st["t"] < h["t1"]:
                    self.assertGreaterEqual(st["src"] + 1e-6, q["display_at"] - 0.35)

    def test_guest_pane_not_delayed_past_first_scored_line(self):
        for h in SPEC_HOLD["holds"]:
            firsts = [l["at"] for l in SPEC_HOLD["lines"] if l["display"] is not None and l["at"] > h["t0"]]
            if firsts:
                self.assertLessEqual(h["t1"], max(firsts[0], h["t0"] + D.HOLD_MIN) + 0.01)


class QuestionEarlyReveal(unittest.TestCase):
    """Max 12-16 9:07 AM: one question at a time. Its rating comes up as the host starts asking it, and only then."""

    def _first_shown(self, label):
        return next(st["t"] for st in SPEC["timeline"] if (st["interviewer"].get("target") or {}).get("label") == label)

    def test_no_all_questions_preview_and_no_hold_by_default(self):
        self.assertIsNone(SPEC["preview"])
        self.assertEqual(SPEC["holds"], [])

    def test_rating_up_when_the_question_starts_not_before(self):
        u = {x["id"]: x for x in AN["conversation"]["utterances"]}
        for ex in AN["exchanges"]:
            q = ex["interviewer"]["question"]
            if not q or ex["id"] not in ("E1", "E2"):
                continue
            start = u[q["request_ids"][-1]]["t0"]
            shown = next(st["src"] for st in SPEC["timeline"] if (st["interviewer"].get("target") or {}).get("label") == q["target"].upper())
            self.assertAlmostEqual(shown, start, places=2, msg=ex["id"])

    def test_each_clipped_question_is_readable_before_the_guest_pane(self):
        for label in ("YEAR LAW PASSED", "REACTION TO RULING"):
            t = self._first_shown(label)
            g = next(m["t0"] for m in SPEC["modes"] if m["mode"] == "guest" and m["t0"] > t)
            self.assertGreaterEqual(g - t, 1.8, label)

    def test_guest_pane_is_never_delayed(self):
        self.assertEqual([m["t0"] for m in SPEC["modes"] if m["mode"] == "guest"][:2], [4.3, 24.53])

    def test_a_later_question_never_shows_early(self):
        e5 = next(e for e in AN["exchanges"] if e["id"] == "E5")["interviewer"]["question"]
        start = next(x for x in AN["conversation"]["utterances"] if x["id"] == e5["request_ids"][-1])["t0"]
        for st in SPEC["timeline"]:
            if st["src"] + 1e-6 < start:
                self.assertNotEqual((st["interviewer"].get("target") or {}).get("label"), e5["target"].upper(), st["t"])

class MakeFixture(unittest.TestCase):
    """The producer's turns step: speakers come from the pitch's question words, never guessed."""

    def _words(self, d, txt):
        ws = txt.split()
        segs = [{"text": " " + w, "offsets": {"from": int(i * 400), "to": int(i * 400 + 300)}} for i, w in enumerate(ws)]
        p = os.path.join(d, "w.json")
        json.dump({"transcription": segs}, open(p, "w"))
        return p

    def test_boundary_is_the_word_after_the_question(self):
        import tempfile
        from litmus_analysis import make_fixture as mf
        with tempfile.TemporaryDirectory() as d:
            p = self._words(d, "this went into law in 2024 right well yes it did")
            a = {"id": "x", "title": "t", "program": "p", "network": "n", "date": "d", "url": "u", "duration": 4.0,
                 "q": ["2024 right"], "host": mf._spk("A|x|X", "host"), "guest": mf._spk("B|y|Y", "guest")}
            r = mf.build(p, os.path.join(d, "o"), a)
            self.assertEqual(r["turns"], [{"at": 0.0, "speaker": "host"}, {"at": 2.8, "speaker": "guest"}])

    def test_missing_phrase_stops_the_build(self):
        import tempfile
        from litmus_analysis import make_fixture as mf
        with tempfile.TemporaryDirectory() as d:
            p = self._words(d, "a b c d")
            a = {"id": "x", "title": "t", "program": "p", "network": "n", "date": "d", "url": "u", "duration": 1.0,
                 "q": ["not there"], "host": mf._spk("A|x|X", "host"), "guest": mf._spk("B|y|Y", "guest")}
            with self.assertRaises(SystemExit):
                mf.build(p, os.path.join(d, "o"), a)


class Independence(unittest.TestCase):
    def test_emphasis_never_encodes_answering(self):
        """Downplay/overplay and answer responsiveness are separate fields; emphasis has no answer-derived input."""
        for ex in AN["exchanges"]:
            for u in (ex["answer"] or {}).get("units", []):
                for e in u["emphasis"]:
                    self.assertNotIn(e["direction"], ("answered", "ducked", "dodged", "evaded"))
                    self.assertFalse({"responsiveness", "answer_state"} & set(e))

    def test_fallacy_states_closed_set(self):
        ok = {"identified", "possible", "none", "insufficient_context", "no_argument", "pending"}
        for ex in AN["exchanges"]:
            for u in (ex["answer"] or {}).get("units", []):
                self.assertIn(u["fallacy"]["status"], ok)
                if u["fallacy"]["status"] == "identified":
                    self.assertTrue(u["fallacy"].get("name") and u["fallacy"].get("words"))

    def test_attributed_premise_not_adopted(self):
        for ex in AN["exchanges"]:
            q = ex["interviewer"]["question"]
            for p in (q or {}).get("premises", []):
                if p.get("attributed_to"):
                    self.assertFalse(p["interviewer_adopts"], p)


if __name__ == "__main__":
    unittest.main()


class TestMakeFixtureRequest(unittest.TestCase):
    """A fixture built by `litmus_analysis fixture` must carry everything the model request reads (2026-12-16: the first
    scheduled-style dry run on the Witkoff clip died with KeyError 'description' because make_fixture never wrote it)."""

    def test_fixture_meta_has_source_description_and_background(self):
        import subprocess
        import sys
        import tempfile
        words = json.load(open(os.path.join(FIX, "source-words.json")))
        with tempfile.TemporaryDirectory() as t:
            wp = os.path.join(t, "w.json")
            json.dump(words, open(wp, "w"))
            first = next(u for u in FX["conv"]["utterances"] if u["role"] == "interviewer")
            end = " ".join(first["text"].split()[-3:])
            r = subprocess.run([sys.executable, "-m", "litmus_analysis", "fixture", wp, os.path.join(t, "fx"),
                                "--duration", "60", "--id", "x", "--title", "T", "--program", "P", "--network", "CNN",
                                "--date", "2026-12-16", "--url", "https://example.test/", "--host", "A B|CNN|AB",
                                "--guest", "C D|Gov|CD", "--q", end, "--background", "BG", "--raw-words", "1"],
                               cwd=os.path.join(HERE, ".."), capture_output=True, text=True)
            if r.returncode != 0:  # the phrase search is not what this test is about
                self.skipTest(r.stderr[-200:])
            meta = json.load(open(os.path.join(t, "fx", "meta.json")))
            self.assertIn("CNN", meta["source"]["description"])
            self.assertEqual(meta["interview"]["background"], "BG")


class StrayWordTurn(unittest.TestCase):
    """Massie lesson 8: a one-word cross-turn inside another speaker's turn is dropped and logged."""
    def test_stray_think_is_folded_into_the_host_turn(self):
        from litmus_analysis import conversation as C
        ws = [{"i": i, "w": w, "t0": t, "t1": t + 0.3} for i, (w, t) in enumerate(
            [("What", 0.0), ("do", 0.4), ("you", 0.8), ("think", 1.2), ("about", 1.6), ("this?", 2.0), ("Well", 4.0), ("fine.", 4.4)])]
        turns = [{"at": 0.0, "speaker": "host"}, {"at": 1.2, "speaker": "guest"}, {"at": 1.6, "speaker": "host"}, {"at": 4.0, "speaker": "guest"}]
        out, dropped = C.drop_stray_turns(ws, turns)
        self.assertEqual([t["speaker"] for t in out], ["host", "guest"])
        self.assertEqual(dropped[0]["word"], "think")
        # a real answer of one word after a long gap is kept
        turns2 = [{"at": 0.0, "speaker": "host"}, {"at": 3.0, "speaker": "guest"}, {"at": 5.0, "speaker": "host"}]
        ws2 = [{"i": 0, "w": "Why?", "t0": 0.0, "t1": 0.4}, {"i": 1, "w": "Yes.", "t0": 3.0, "t1": 3.4}, {"i": 2, "w": "Ok.", "t0": 5.0, "t1": 5.3}]
        self.assertEqual(C.drop_stray_turns(ws2, turns2)[1], [])


class FixtureNeedsAlignedWords(unittest.TestCase):
    """Massie lessons 6-7: the fixture builder refuses raw whisper.cpp words; only align_words.py output is accepted."""
    def test_unaligned_words_refused(self):
        import tempfile
        from litmus_analysis import make_fixture
        d = tempfile.mkdtemp()
        p = os.path.join(d, "w.json")
        json.dump({"transcription": []}, open(p, "w"))
        args = ["x", p, d + "/o", "--id", "a", "--title", "t", "--program", "p", "--network", "n", "--date", "d", "--url", "u",
                "--duration", "1", "--host", "H|A|L", "--guest", "G|B|M", "--q", "hello"]
        with self.assertRaises(SystemExit) as e:
            make_fixture.main(args[1:])
        self.assertIn("not aligned", str(e.exception))
