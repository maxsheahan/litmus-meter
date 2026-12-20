"""funnel_par analysis-meter start-skew gate (Massie lesson 21). Run: python3 -m pytest pipeline/tools/test_funnel_par_overlap.py"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import funnel_par as F


def rec(d, a, m):
    for n, (s, e) in (("analysis", a), ("meter", m)):
        F.record(d, "analysis-meter", n, start=s, end=e, rc=0)


def test_started_together_passes_and_back_to_back_fails():
    d = tempfile.mkdtemp(); rec(d, (0, 300), (5, 600))
    assert F.problems(d, ("analysis-meter",)) == []
    d = tempfile.mkdtemp(); rec(d, (590, 900), (0, 600))      # analysis started after the meter was nearly done: 10 s overlap
    bad = F.problems(d, ("analysis-meter",))
    assert bad and "background at step 4" in bad[0]


def test_late_start_with_real_overlap_is_still_refused():
    d = tempfile.mkdtemp(); rec(d, (200, 500), (0, 600))
    assert any("started 200 s after" in b for b in F.problems(d, ("analysis-meter",)))
