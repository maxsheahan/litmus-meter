"""Tests for standing.py (F1 left-standing reading). Run: python3 -m pytest pipeline/tools/test_standing.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from standing import judge, combine

PLAN = [{"group": "g", "asked": "Explain the difference this bust will make.",
         "host_next": "So, Judge Pirro, I want to talk to you about the designation.",
         "lines": [{"id": "g-1", "text": "Overdoses are down 30% throughout America."},
                   {"id": "g-2", "text": "And that is what all of us are part of."}]}]


def rd(c, w=None, h=None, hw=None, i="g-1"):
    return {"id": i, "claim": c, "words": w, "host": h, "host_words": hw}


def test_words_must_be_in_line():
    assert judge(rd("number", "down 45%", "let it stand"), PLAN[0]["lines"][0]["text"], "")["voided"]


def test_host_words_must_be_in_host_next():
    j = judge(rd("number", "down 30%", "asked for more", "where does that number come from"), PLAN[0]["lines"][0]["text"], PLAN[0]["host_next"])
    assert j["voided"] == "host_words not found in host_next"


def test_let_it_stand_needs_no_host_words():
    j = judge(rd("number", "down 30%", "let it stand"), PLAN[0]["lines"][0]["text"], PLAN[0]["host_next"])
    assert not j["voided"] and j["host"] == "let it stand"


def test_bad_enum_voided():
    assert judge(rd("vibe", "down 30%"), "Overdoses are down 30%", "")["voided"]
    assert judge(rd("number", "down 30%", "nodded"), "Overdoses are down 30%", "")["voided"]


def test_majority_left_standing():
    runs = [[{"group": "g", "readings": [rd("number", "down 30%", "let it stand"), rd("none", i="g-2")]}]] * 2 + \
           [[{"group": "g", "readings": [rd("number", "down 30%", "pushed back", "Judge Pirro"), rd("none", i="g-2")]}]]
    g = combine(PLAN, runs)[0]
    assert g["claims"] == 1 and g["left_standing"] == 1 and g["checked"] == 0
    assert g["lines"][1]["claim"] is None


def test_voided_runs_do_not_count():
    runs = [[{"group": "g", "readings": [rd("number", "down 99%", "let it stand")]}]] * 2 + \
           [[{"group": "g", "readings": [rd("number", "down 30%", "let it stand")]}]]
    g = combine(PLAN, runs)[0]
    assert g["claims"] == 0 and g["left_standing"] == 0


def test_checked_when_most_runs_see_a_check():
    runs = [[{"group": "g", "readings": [rd("number", "down 30%", "asked for more", "talk to you about the designation")]}]] * 2 + \
           [[{"group": "g", "readings": [rd("number", "down 30%", "let it stand")]}]]
    g = combine(PLAN, runs)[0]
    assert g["claims"] == 1 and g["left_standing"] == 0 and g["checked"] == 1
