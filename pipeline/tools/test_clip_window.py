"""clip_window.py (Massie lessons 4-5). Run: python3 -m pytest pipeline/tools/test_clip_window.py"""
import os, sys, pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clip_window as C

WS = [("Massie", 1.0), ("said", 1.4), ("it.", 1.8), ("Why", 62.0), ("did", 62.3), ("you", 62.5), ("take", 62.8), ("it?", 63.0)]


def test_window_is_padded_60_each_side_and_never_negative():
    assert C.window(3627, 3700) == (3567, 3760)
    assert C.window(20, 90) == (0.0, 150)


def test_inpoint_is_the_host_question_start_not_the_planned_time():
    assert C.inpoint(WS, "Why did you take it?") == 61.75


def test_missing_question_is_refused():
    with pytest.raises(ValueError):
        C.inpoint(WS, "Where is the money")
