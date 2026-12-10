#!/usr/bin/env python3
"""Tests for compile_spec.py (the pure spec compile; no ffmpeg). Run: python3 -B -m unittest test_compile_spec"""
import copy, unittest
from compile_spec import compile_spec


def seg_spec(speaker, calls, start=1.0, ducks=(), template="template-meter65.html"):
    """a small kind A spec: a 4 s question, then one 5 s answer line per call, on a clip that starts at `start`"""
    lines = [{"speaker": "Asker", "text": "What is your answer?", "at": start + 0.2, "until": start + 3.8}]
    t = start + 4.0
    for i, c in enumerate(calls):
        l = {"speaker": speaker, "text": "Line %d says it is fine and getting better." % i, "at": t + 0.1, "until": t + 4.9, "id": "a%d" % i,
             "call": c, "claim": True, "heat": 1.5, "chips": [{"kind": "move", "label": "Selective answer", "at": t + 1.0}],
             "marks": [{"words": "getting better", "at0": t + 3.0, "at1": t + 4.0}]}
        if i in ducks: l["chips"].append({"kind": "duck", "label": "Ducked the question"})
        lines.append(l); t += 5.0
    return {"template": template, "speaker": speaker, "voice": {"file": "clip.mp4", "video": "clip.mp4", "start": start, "end": t},
            "lines": lines, "endcard": {"lead": "Read the full story", "url": "litmustimes.com"},
            "clips": [{"speaker": "Asker", "at": start, "question": True, "label": "Asker", "who": "<b>Asker</b> Network", "answerer": speaker, "asked": "Own wording?"},
                      {"speaker": speaker, "at": start + 4.0, "label": "Asker", "who": "<b>%s</b> Senator" % speaker, "asked": "Own wording?"}],
            "card": {"columns": [{"speaker": speaker, "name": speaker, "role": "Senator"}]}}


def manifest(n=3, **kw):
    m = {"format": "same-question", "question": "Will you vote for it?", "scored_on": "December 10",
         "segments": [{"spec": "s%d/spec-v1.json" % i, "credit": "Network %d" % i} for i in range(n)]}
    m.update(kw); return m


SPECS = lambda: [seg_spec("Ann Alpha", ["downplaying", "downplaying", "straight"]), seg_spec("Bo Beta", ["overplaying", "straight"], start=10.0),
                 seg_spec("Cy Gamma", ["straight", "straight"], start=3.0, ducks=(1,))]


class Compile(unittest.TestCase):
    def test_offsets_put_each_segment_after_the_one_before_and_its_slate(self):
        spec, rep, problems = compile_spec(manifest(), SPECS())
        self.assertEqual(problems, [])
        # seg 1 runs 19 s (4 + 3 x 5), then a 3 s slate; seg 2's clip started at 10.0 on its own clock
        self.assertEqual([p["offset"] for p in rep["plan"]], [0.0, 22.0, 39.0])
        self.assertEqual([s["at"] for s in spec["slates"]], [19.0, 36.0, 53.0])
        bo = [l for l in spec["lines"] if l["speaker"] == "Bo Beta"][0]
        self.assertAlmostEqual(bo["at"], 22.0 + 4.1, places=3)
        self.assertAlmostEqual(bo["marks"][0]["at0"], 22.0 + 7.0, places=3)
        self.assertAlmostEqual(bo["chips"][0]["at"], 22.0 + 5.0, places=3)
        self.assertEqual(spec["voice"]["end"], 56.0)
        self.assertEqual(spec["kind"], "C"); self.assertEqual(spec["hold"], {"secs": 0}); self.assertNotIn("card", spec)

    def test_one_call_per_segment_from_the_segments_own_numbers(self):
        spec, rep, _ = compile_spec(manifest(), SPECS())
        self.assertEqual([r["call"] for r in rep["segments"]], ["played down", "played up", "ducked"])
        for sg in (1, 2, 3):
            heads = [l for l in spec["lines"] if l.get("call") and l["id"].startswith("s%d-" % sg)]
            self.assertEqual(sum(bool(h.get("key")) for h in heads), 1)
            for h in heads:
                if not h.get("key"): self.assertEqual(h["chips"], []); self.assertIs(h["badge"], False)
        duck_key = next(l for l in spec["lines"] if l.get("key") and l["speaker"] == "Cy Gamma")
        self.assertEqual([c["kind"] for c in duck_key["chips"]], ["duck"]); self.assertIs(duck_key["badge"], False)
        self.assertEqual(spec["count_segs"], [1, 2])   # the count shows only where a line went up or down
        self.assertEqual(spec["slates"][0]["rows"], [{"stamp": "Played it down", "c": "d", "k": "2 of 3 claims"}])
        self.assertEqual(spec["slates"][2]["rows"], [{"stamp": "Ducked", "c": ""}])

    def test_key_line_puts_the_answered_call_on_the_named_line(self):
        # popular-vote 2026-12-10, audit v1 item 1: "answered" sat on the first head, an aside the meter scored
        specs = SPECS(); specs[2] = seg_spec("Cy Gamma", ["straight", "straight"], start=3.0)
        m = manifest(); m["segments"][2]["call"] = "answered"
        spec, _, problems = compile_spec(m, copy.deepcopy(specs))
        self.assertEqual(problems, [])
        self.assertEqual(next(l for l in spec["lines"] if l.get("key") and l["speaker"] == "Cy Gamma")["id"], "s3-a0")
        m["segments"][2]["key_line"] = "a1"
        spec, _, problems = compile_spec(m, copy.deepcopy(specs))
        self.assertEqual(problems, [])
        key = next(l for l in spec["lines"] if l.get("key") and l["speaker"] == "Cy Gamma")
        self.assertEqual(key["id"], "s3-a1"); self.assertEqual([c["kind"] for c in key["chips"]], ["answered"])
        m["segments"][2]["key_line"] = "nope"
        self.assertTrue(any("key_line" in p for p in compile_spec(m, copy.deepcopy(specs))[2]))

    def test_a_call_the_readings_do_not_carry_is_refused(self):
        m = manifest(); m["segments"][0]["call"] = "ducked"   # Ann has no duck
        spec, _, problems = compile_spec(m, SPECS())
        self.assertIsNone(spec); self.assertTrue(any("not carried" in p for p in problems), problems)
        m = manifest(); m["segments"][2]["call"] = "answered"   # Cy ducked
        self.assertTrue(any("not carried" in p for p in compile_spec(m, SPECS())[2]))

    def test_shared_question_header_and_numbering(self):
        spec, _, _ = compile_spec(manifest(), SPECS())
        self.assertEqual({c["asked"] for c in spec["clips"]}, {"Will you vote for it?"})
        self.assertEqual([c["num"] for c in spec["clips"] if c.get("question")], ["1", "2", "3"])
        self.assertEqual([c["seg"] for c in spec["clips"]], [1, 1, 2, 2, 3, 3])
        down, _, _ = compile_spec(manifest(format="countdown"), SPECS())
        self.assertEqual([s["num"] for s in down["slates"]], ["3", "2", "1"])
        self.assertEqual(down["clips"][0]["asked"], "Own wording?")   # a countdown keeps each segment's own question

    def test_credits_every_segment_once_in_the_source_line(self):
        m = manifest(); m["segments"][2]["credit"] = "Network 0"
        spec, _, _ = compile_spec(m, SPECS())
        self.assertEqual(spec["source_line"], "Video: Network 0; Network 1. Scored by the LITMUS meter on December 10.")
        m["segments"][1]["credit"] = " "
        self.assertTrue(any("no credit" in p for p in compile_spec(m, SPECS())[2]))

    def test_window_keeps_only_the_answer_and_refuses_to_cut_a_caption(self):
        m = manifest(); m["segments"][0]["window"] = [5.0, 15.0]   # Ann's first two answer lines, no question
        spec, rep, problems = compile_spec(m, SPECS())
        self.assertEqual(problems, [])
        ann = [l for l in spec["lines"] if l["speaker"] == "Ann Alpha"]
        self.assertEqual(len(ann), 2); self.assertAlmostEqual(ann[0]["at"], 0.1, places=3)
        self.assertFalse(any(c.get("question") and c["seg"] == 1 for c in spec["clips"]))
        self.assertEqual(rep["segments"][0]["claims"], 2)   # the count respects the window
        m["segments"][0]["window"] = [5.0, 12.0]            # 12.0 is inside the second line
        self.assertTrue(any("cuts through the caption" in p for p in compile_spec(m, SPECS())[2]))

    def test_format_rules(self):
        self.assertTrue(any("3 to 6 segments" in p for p in compile_spec(manifest(2), SPECS()[:2])[2]))
        two = SPECS(); two[1] = seg_spec("Ann Alpha", ["straight"], start=10.0)
        self.assertTrue(any("different person" in p for p in compile_spec(manifest(), two)[2]))
        self.assertTrue(any("needs manifest.question" in p for p in compile_spec(manifest(question=""), SPECS())[2]))
        echo = manifest(format="echo", phrase="getting better")
        self.assertEqual(compile_spec(echo, SPECS())[2], [])
        self.assertEqual(compile_spec(echo, SPECS())[0]["clips"][0]["asked"], "“getting better”")
        echo["phrase"] = "radical agenda"
        self.assertEqual(sum("is not in" in p for p in compile_spec(echo, SPECS())[2]), 3)
        tvn = {"format": "then-vs-now", "question": "Should the filibuster go?", "segments": [{"spec": "a", "credit": "C-SPAN", "when": "2019"}, {"spec": "b", "credit": "NBC", "when": "2026"}]}
        pair = [seg_spec("Ann Alpha", ["straight"]), seg_spec("Ann Alpha", ["downplaying"])]
        spec, _, problems = compile_spec(tvn, pair)
        self.assertEqual(problems, []); self.assertEqual([c["label"] for c in spec["clips"]], ["2019", "2019", "2026", "2026"])
        tvn["segments"][1]["when"] = "2019"
        self.assertTrue(any("different `when`" in p for p in compile_spec(tvn, pair)[2]))

    def test_then_vs_now_is_not_numbered_by_default(self):
        # Max 2026-12-10: "We don't need to number the Trump then and now." The dates label the two halves.
        tvn = {"format": "then-vs-now", "question": "Should the filibuster go?", "segments": [{"spec": "a", "credit": "C-SPAN", "when": "2019"}, {"spec": "b", "credit": "NBC", "when": "2026"}]}
        pair = [seg_spec("Ann Alpha", ["straight"]), seg_spec("Ann Alpha", ["downplaying"])]
        spec, rep, problems = compile_spec(tvn, pair)
        self.assertEqual(problems, [])
        self.assertTrue(all("num" not in c for c in spec["clips"]))
        self.assertEqual([s["num"] for s in spec["slates"]], ["", ""])
        self.assertEqual(rep["numbering"], "none")
        tvn["numbering"] = "up"
        self.assertEqual([c["num"] for c in compile_spec(tvn, pair)[0]["clips"] if c.get("question")], ["1", "2"])
        self.assertEqual([c.get("num") for c in compile_spec(manifest(numbering="none"), SPECS())[0]["clips"]], [None] * 6)

    def test_refuses_over_the_shorts_cap_mixed_templates_and_two_answerers(self):
        long = [seg_spec(n, ["straight"] * 12) for n in ("Ann Alpha", "Bo Beta", "Cy Gamma")]
        self.assertTrue(any("Shorts cap" in p for p in compile_spec(manifest(), long)[2]))
        mixed = SPECS(); mixed[1]["template"] = "template-meter63.html"
        self.assertTrue(any("different templates" in p for p in compile_spec(manifest(), mixed)[2]))
        two = SPECS(); two[0]["clips"].append({"speaker": "Dee Delta", "at": 12.0})
        self.assertTrue(any("one answerer" in p for p in compile_spec(manifest(), two)[2]))

    def test_inputs_are_not_changed(self):
        specs = SPECS(); before = copy.deepcopy(specs)
        compile_spec(manifest(), specs)
        self.assertEqual(specs, before)


if __name__ == "__main__":
    unittest.main()
