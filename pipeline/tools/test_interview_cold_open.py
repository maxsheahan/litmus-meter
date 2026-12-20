"""cold_open.py (Max 12-19 5:31 PM, Massie lesson 27). Run: python3 -m pytest pipeline/tools/test_cold_open.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import interview_cold_open as C

SPEC = {"lines": [{"text": "Why did you take the money? Nobody asked him anything."}]}
OK = {"start": 0, "secs": 4.0, "plain": True, "label": "Why did you take the money?"}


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


def _db(quiet):
    """5 ms windows, 0-10 s: loud everywhere except the (a, b) spans in `quiet`."""
    return [(i * 0.005, -60.0 if any(a <= i * 0.005 < b for a, b in quiet) else -20.0) for i in range(2000)]


def test_word_time_estimate_0_45_s_off_snaps_to_the_measured_gap():
    # Massie lesson 28: the turn really changes in the quiet at 5.10-5.25; word times said 4.65
    db = _db([(5.10, 5.25), (8.0, 8.2)])
    a = C.snap_to_gap(db, 4.65, 3.65, 5.65)
    assert abs(a - 5.175) < 0.01


def test_no_gap_is_refused_not_guessed():
    import pytest
    with pytest.raises(ValueError):
        C.snap_turn(_db([]), 4.65, 8.0)


def test_cut_points_land_on_whole_frames():
    a, b = C.snap_turn(_db([(5.10, 5.25), (8.0, 8.2)]), 4.65, 8.1)
    assert abs(a - round(a * 30) / 30) < 0.001 and abs(b - round(b * 30) / 30) < 0.001 and a < b


def test_plain_footage_and_105_s_cap():
    assert any("plain source footage" in p for p in C.problems(dict(OK, plain=False), SPEC))


def _vid(path, color, d, extra=()):
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={color}:s=216x384:r=30:d={d}", "-f", "lavfi", "-i", f"sine=f=300:d={d}",
                    *extra, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", path], check=True)


def test_join_check_passes_a_clean_join_and_fails_a_shifted_body(tmp_path):
    import subprocess
    gated = str(tmp_path / "g.mp4"); cold = str(tmp_path / "c.mp4"); good = str(tmp_path / "j.mp4"); bad = str(tmp_path / "b.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=216x384:r=30:d=10", "-f", "lavfi", "-i", "sine=f=300:d=10", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", gated], check=True)
    _vid(cold, "red", 3)
    cat = lambda out, body: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cold, "-i", body, "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", out], check=True)
    cat(good, gated)
    assert C.join_problems(good, gated, 3.0) == []
    shifted = str(tmp_path / "s.mp4")       # body started 1.5 s late (the cold open ate its head)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.5", "-i", gated, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", shifted], check=True)
    cat(bad, shifted)
    p = C.join_problems(bad, gated, 3.0)
    assert p and any("length" in x or "differs" in x for x in p)
