"""cold_open.py (Max 12-19 5:31 PM, Massie lesson 27). Run: python3 -m pytest pipeline/tools/test_cold_open.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import interview_cold_open as C

SPEC = {"lines": [{"text": "Why did you take the money? Nobody asked him anything."}]}
OK = {"start": 0, "secs": 4.0, "label": "Why did you take the money?"}


def test_good():
    assert C.problems(OK, SPEC, 60) == []


def test_missing_cold_open_fails():
    assert C.problems(None, SPEC)


def test_length_label_and_sentence():
    assert any("3 to 5" in p for p in C.problems(dict(OK, secs=7), SPEC))
    assert any("word for word" in p for p in C.problems(dict(OK, label="Where is the money?"), SPEC))
    assert any("whole sentence" in p for p in C.problems(dict(OK, label="Why did you take the"), SPEC))


def test_item_only_for_interview_formats():
    assert C.item("headlines", ".", "f", None, 60, None) == (None, "")
    ok, note = C.item("friendly", "/nonexistent", "f", None, 60, None)
    assert ok is False and "no cold open" in note
