"""align_words.py (Massie lessons 6-7). Run: python3 -m pytest pipeline/tools/test_align_words.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_words as A

FW = [{"w": w, "t0": t, "t1": t + 0.3} for w, t in [("Did", 0.0), ("you", 0.4), ("take", 0.8), ("the", 1.2), ("monee", 1.6), ("or", 2.0), ("not", 2.4)]]


def test_misheard_word_is_fixed_and_times_come_from_faster_whisper():
    w = A.align("Did you take the money or not?".split(), FW)
    assert w[4]["w"] == "money" and w[4]["t0"] == 1.6 and not w[4]["matched"]
    assert w[0]["t0"] == 0.0 and w[-1]["t0"] == 2.4 and w[-1]["w"] == "not?"
    assert A.drift(w, FW) == []


def test_times_are_monotonic_with_extra_checked_words():
    w = A.align("Did you really take the money or not?".split(), FW)
    ts = [x["t0"] for x in w]
    assert ts == sorted(ts) and len(w) == 8


def test_drift_gate_catches_a_word_pulled_off_its_time():
    w = A.align("Did you take the money or not?".split(), FW)
    w[2]["t0"] += 1.0          # the whisper.cpp -ml 1 failure: a word 1 s off
    assert A.drift(w, FW)[0]["w"] == "take"


def test_output_is_whisper_cpp_format_and_marked_aligned(tmp_path):
    out = A.to_whisper_json(A.align("Did you take".split(), FW[:3]))
    assert out["aligned"] is True and out["transcription"][1]["offsets"] == {"from": 400, "to": 700}
