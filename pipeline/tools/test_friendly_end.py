"""Tests for friendly_end.py. Run: python3 -m pytest pipeline/tools/test_friendly_end.py"""
import os, sys, pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from friendly_end import build, host_call

Q = "Your team estimated 220 tons of meth, which is astronomical."
SPEC = {"speaker": "Pat Guest", "lines": [{"speaker": "Hal Host", "text": Q},
        {"speaker": "Pat Guest", "id": "g-c1", "call": "overplaying", "text": "Because of the leadership."},
        {"speaker": "Pat Guest", "id": "g-c2", "call": "straight", "text": "Down 30%."}], "endcard": {}}
ST = [{"claims": 2, "left_standing": 2, "lines": [{"left_standing": True, "words": "Down 30%"}, {"left_standing": True, "words": "Because of the leadership"}]}]
RUN = {"lines": {"h-1": {"status": "scored", "dial": "overplaying", "score": 2.5, "text": Q}}}
STR = {"lines": {"h-1": {"status": "scored", "dial": "straight", "score": 1.2, "text": Q}}}


def test_builds_with_majority():
    d = build(SPEC, ST, [RUN, RUN, STR], Q, "astronomical", "Next guest.", (0.0, 0.33), pronoun="she")
    assert d["host_call"] == "Played it up" and d["host_runs"] == "2 of 3 runs"
    assert d["standing"] == 2 and len(d["rows"]) == 2 and "1 of 2" in d["guest_line"]


def test_no_majority_fails():
    assert host_call([RUN, STR], Q)[0] is None
    with pytest.raises(SystemExit):
        build(SPEC, ST, [RUN, STR], Q, "", "", (0.0, 0.33))


def test_quote_and_hot_word_checked():
    with pytest.raises(SystemExit):
        build(SPEC, ST, [RUN] * 3, "A quote nobody said.", "", "", (0.0, 0.33))
    with pytest.raises(SystemExit):
        build(SPEC, ST, [RUN] * 3, Q, "enormous", "", (0.0, 0.33))


def test_nothing_left_standing_is_not_this_format():
    with pytest.raises(SystemExit):
        build(SPEC, [{"claims": 2, "left_standing": 0, "lines": []}], [RUN] * 3, Q, "", "", (0.0, 0.33))


def test_host_pronoun_and_sub():
    d = build(SPEC, ST, [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="she")
    assert d["host_pronoun"] == "she" and d["standing_sub"] == "Hal Host asked nothing about this one"
    d = build(SPEC, ST, [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="he", standing_sub="Hal Host did not follow up")
    assert d["host_pronoun"] == "he" and d["standing_sub"] == "Hal Host did not follow up"
    with pytest.raises(SystemExit):
        build(SPEC, ST, [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="they")


def test_pronoun_is_required_no_default():
    with pytest.raises(SystemExit, match="required"):
        build(SPEC, ST, [RUN] * 3, Q, "", "", (0.0, 0.33))


def test_foot_follows_claim_type():
    d = build(SPEC, ST, [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="he")
    assert "numbers" in d["foot"]                      # "Down 30%" carries a number
    words = [{"left_standing": True, "words": "Because of the leadership"}]
    st = [{"claims": 1, "left_standing": 1, "lines": words}]
    d = build(SPEC, st, [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="he")
    assert "claims are true" in d["foot"] and "numbers" not in d["foot"]


def test_merged_standing_groups_are_summed():
    a = {"claims": 1, "left_standing": 1, "lines": [{"left_standing": True, "words": "Down 30%"}]}
    b = {"claims": 2, "left_standing": 1, "lines": [{"left_standing": True, "words": "Because of the leadership"}, {"left_standing": False, "words": "x"}]}
    d = build(SPEC, [a, b], [RUN] * 3, Q, "", "", (0.0, 0.33), pronoun="he")
    assert d["claims"] == 3 and d["standing"] == 2 and len(d["rows"]) == 2
