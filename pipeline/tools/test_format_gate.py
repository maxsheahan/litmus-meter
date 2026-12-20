"""format_gate.py (Max 12-19, Massie lesson 1). Run: python3 -m pytest pipeline/tools/test_format_gate.py"""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import format_gate as G


def run_dir(files, verdict="PASS"):
    d = tempfile.mkdtemp()
    for f in files:
        open(os.path.join(d, f), "w").write(json.dumps({"verdict": verdict}) if f.endswith(".json") else "x")
    return d


FULL = ["calls-3run.json", "dash-spec.json", "intro.mp4", "end.mp4", "check-spotlight.json", "final.mp4"]


def test_producer_run_passes():
    assert G.problems(run_dir(FULL)) == []


def test_quote_card_short_is_refused():
    # v1/v2 of the Massie Short: a final.mp4 and a bespoke renderer, none of the Producer artefacts
    bad = G.problems(run_dir(["final.mp4", "render.mjs", "scenes.json"]))
    assert len(bad) >= 5 and any("calls-3run" in b for b in bad)


def test_failed_spotlight_check_is_refused():
    assert any("not PASS" in b for b in G.problems(run_dir(FULL, verdict="FAIL")))


def test_uploader_refuses_a_non_producer_folder():
    import upload_youtube as U
    d = run_dir(["final.mp4", "render.mjs"])
    pkg = {"title": "Massie asks Von", "description": "https://litmusreport.com/\nx", "tags": ["news"]}
    bad = U.package_problems(pkg, video=os.path.join(d, "final.mp4"))
    assert any("format_gate" in b for b in bad)
