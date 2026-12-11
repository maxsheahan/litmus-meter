#!/usr/bin/env python3
"""Tests for pick_focus.py. Fixtures are today's real built specs, trimmed. Run: python3 -B -m unittest test_pick_focus"""
import copy, json, os, unittest
from pick_focus import pick, read

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "focus")


def spec(name):
    with open(os.path.join(HERE, name + ".json")) as f:
        return json.load(f)


def hot(s, heat=3.3, line=3.6):
    """the same spec with the answer run hot, for a lineup that has real heat spread"""
    s = copy.deepcopy(s)
    s["report"]["heat"] = heat
    for l in s["lines"]:
        if l.get("call") and l["speaker"] == s["speaker"]:
            l["heat"] = line
    return s


class RealShorts(unittest.TestCase):
    def test_warsh_did_they_answer_leads_with_the_duck_and_spotlights_played_down(self):
        f = pick("did-they-answer", [read(spec("warsh"))])
        self.assertEqual(f["lead"], "ducked")
        self.assertIn("down", f["also"])
        self.assertEqual(f["why"], "ducked 6 of 11")

    def test_rubio_leads_with_played_it_down(self):
        f = pick("did-they-answer", [read(spec("rubio"))])
        self.assertEqual(f["lead"], "down")
        self.assertIn("target", f["also"])

    def test_carter_has_only_the_duck(self):
        f = pick("did-they-answer", [read(spec("carter"))])
        self.assertEqual((f["lead"], f["also"]), ("ducked", []))

    def test_leverette_ducked_leads_and_one_line_down_is_not_spotlighted(self):
        f = pick("did-they-answer", [read(spec("leverette"))])
        self.assertEqual(f["lead"], "ducked")
        self.assertNotIn("down", f["also"])

    def test_pivot_leads_with_what_got_smaller(self):
        f = pick("pivot", [read(spec("warsh"))])
        self.assertEqual(f["lead"], "target")


class Heat(unittest.TestCase):
    def test_cool_answers_never_get_heat(self):
        for n in ("warsh", "rubio", "leverette", "carter"):
            f = pick("countdown", [read(spec(n))])
            self.assertEqual(f["scores"]["heat"], 0, n)

    def test_flat_heat_lineup_never_leads_with_heat(self):
        vs = [read(spec(n)) for n in ("warsh", "rubio", "leverette", "carter")]
        f = pick("same-question", vs)
        self.assertNotEqual(f["lead"], "heat")
        self.assertNotIn("heat", f["also"])
        self.assertEqual(f["scores"]["heat"], 0)

    def test_a_full_band_of_spread_makes_heat_lead_a_lineup(self):
        vs = [read(spec("warsh")), read(hot(spec("rubio"))), read(spec("leverette")), read(spec("carter"))]
        self.assertEqual(pick("same-question", vs)["lead"], "heat")

    def test_a_hot_single_answer_lets_heat_lead_an_echo(self):
        f = pick("echo", [read(hot(spec("carter"), heat=3.8, line=4.2))])
        self.assertEqual(f["lead"], "heat")


class Calm(unittest.TestCase):
    def test_cool_duckers_get_the_calm_pairing(self):
        self.assertEqual(pick("did-they-answer", [read(spec("warsh"))])["calm"], {"heat": 1.3, "hottest": 1.7})
        self.assertEqual(pick("did-they-answer", [read(spec("carter"))])["calm"]["heat"], 1.1)

    def test_a_cool_played_it_down_lead_gets_it_too(self):
        f = pick("did-they-answer", [read(spec("rubio"))])
        self.assertEqual((f["lead"], f["calm"]["heat"]), ("down", 1.4))

    def test_a_hot_answer_gets_no_calm_pairing(self):
        s = hot(spec("warsh"), heat=2.2, line=2.4)
        self.assertIsNone(pick("did-they-answer", [read(s)])["calm"])

    def test_a_lineup_gets_no_calm_pairing(self):
        vs = [read(spec(n)) for n in ("warsh", "rubio", "leverette")]
        self.assertIsNone(pick("same-question", vs)["calm"])


class Rules(unittest.TestCase):
    def test_a_speaker_with_no_duck_reading_does_not_count_as_answered(self):
        # Rubio's spec has no duck reading (asked 0); beside Carter's 6 of 6 that is not a 100-point duck spread
        f = pick("head-to-head", [read(spec("carter")), read(spec("rubio"))])
        self.assertEqual(f["scores"]["ducked"], 0)
        self.assertEqual(f["lead"], "down")

    def test_at_most_two_secondaries(self):
        f = pick("did-they-answer", [read(spec("warsh"))])
        self.assertLessEqual(len(f["also"]), 2)

    def test_unknown_format_is_refused(self):
        with self.assertRaises(ValueError):
            pick("five-framings", [read(spec("warsh"))])

    def test_a_spec_with_no_answer_lines_is_refused(self):
        s = spec("warsh"); s["lines"] = []
        with self.assertRaises(ValueError):
            read(s)

    def test_nothing_clears_its_floor_falls_back_to_the_call(self):
        s = spec("carter"); s["card"]["columns"][0]["answers"] = {"ducked": 0, "asked": 6}
        f = pick("did-they-answer", [read(s)])
        self.assertEqual((f["lead"], f["also"]), ("down", []))


if __name__ == "__main__":
    unittest.main()
