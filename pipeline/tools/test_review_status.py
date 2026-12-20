"""review_status.py (Massie lesson 23). Run: python3 -m pytest pipeline/tools/test_review_status.py"""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_status as S


def mk(rubric_age, judged_age):
    d = tempfile.mkdtemp()
    for n, body, age in (("final.mp4", "x", 0), ("rubric.json", json.dumps({"grade": "B", "total": 35}), rubric_age), ("judged.json", "{}", judged_age)):
        if age is None:
            continue
        p = os.path.join(d, n); open(p, "w").write(body); os.utime(p, (1_800_000_000 + age, 1_800_000_000 + age))
    return d


def test_fresh_files_report_with_timestamps():
    line, ok = S.status(mk(60, 30))
    assert ok and "rubric B 35/40" in line and "judge (judged.json" in line


def test_judge_older_than_the_video_is_stale_not_current():
    line, ok = S.status(mk(60, -600))
    assert not ok and "STALE" in line


def test_missing_judge_is_not_run():
    line, ok = S.status(mk(60, None))
    assert not ok and "judge: NOT RUN" in line
