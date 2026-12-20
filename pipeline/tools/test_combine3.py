"""combine3.py: video-dial.json follows the 3-run majority, never run 1 (Massie lesson 10: melania-8 took run 1's call).
Run: python3 -m pytest pipeline/tools/test_combine3.py"""
import json, os, subprocess, sys, tempfile
TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "combine3.py")
T = ["He said it plainly.", "Everyone knew it."]


def dial(d1, d2):
    return {"lines": {"g-1": dict(status="scored", score=2.0, dial=d1, text=T[0], reason="r"),
                      "g-2": dict(status="scored", score=3.0, dial=d2, text=T[1], reason="r")}}


def read(s1, s2):
    return {"lines": {"g-1": {"shrinks": s1}, "g-2": {"shrinks": s2}}}


def run(dials, reads):
    d = tempfile.mkdtemp()
    json.dump([{"group": "g", "brief": "b", "lines": T}], open(d + "/plan.json", "w"))
    args = []
    for i, x in enumerate(dials):
        json.dump(x, open(f"{d}/d{i}.json", "w")); args.append(f"{d}/d{i}.json")
    for i, x in enumerate(reads):
        json.dump(x, open(f"{d}/r{i}.json", "w")); args.append(f"{d}/r{i}.json")
    r = subprocess.run([sys.executable, TOOL, d + "/plan.json", *args, d], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.load(open(d + "/video-dial.json")), json.load(open(d + "/calls-3run.json"))["g"]["lines"]


def test_video_dial_uses_majority_when_run1_disagrees():
    # run 1 says overplaying on line 2; runs 2 and 3 say straight: the video dial must say straight
    vd, calls = run([dial("straight", "overplaying"), dial("straight", "straight"), dial("straight", "straight")],
                    [read(False, False)] * 3)
    assert calls[1]["call"] == "straight" and vd["lines"]["g-2"]["dial"] == "straight"


def test_video_dial_downplay_needs_both_dial_and_shrink_majority():
    vd, calls = run([dial("downplaying", "straight"), dial("downplaying", "straight"), dial("straight", "straight")],
                    [read(True, False), read(True, False), read(False, False)])
    assert calls[0]["call"] == "smaller" and vd["lines"]["g-1"]["dial"] == "downplaying"
    vd, calls = run([dial("straight", "straight"), dial("straight", "straight"), dial("downplaying", "straight")],
                    [read(True, False), read(False, False), read(False, False)])
    assert vd["lines"]["g-1"]["dial"] == "straight"
