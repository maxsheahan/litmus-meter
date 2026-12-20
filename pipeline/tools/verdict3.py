#!/usr/bin/env python3
"""Run the meter's whole-answer verdict three times and keep the median run (the long-form's method, 2026-12-03).

Usage: verdict3.py <video-plan.json> <video-scored.json> <outdir> [base=http://127.0.0.1:8797]
Writes <outdir>/verdict3-1..3.json and <outdir>/verdict.json (the median-score run, with verdict_runs and style_runs added).
Needs the local meter (tools/local-meter.mjs) running at <base>. $0: the meter's model call goes to `claude -p`.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

if len(sys.argv) < 4:
    sys.exit(__doc__)
plan, scored, outdir = sys.argv[1:4]
base = sys.argv[4] if len(sys.argv) > 4 else "http://127.0.0.1:8797"
repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
brief = json.load(open(plan))[0]["brief"]
os.makedirs(outdir, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter_up
if not meter_up.is_up(base):   # Massie lesson 10: check the meter is up BEFORE the three runs, not after they fail
    sys.exit("verdict3: meter not answering at %s; start it first (producer step 4)" % base)


def run(n):
    p = subprocess.run(["node", "scripts/shorts/verdict-clip.mjs", os.path.abspath(scored), "0", base], cwd=repo,
                       env=dict(os.environ, BRIEF=brief), capture_output=True, text=True, timeout=900)
    try:
        v = json.loads(p.stdout)
    except ValueError:
        v = dict(error=(p.stdout + p.stderr)[:500])
    json.dump(v, open(os.path.join(outdir, f"verdict3-{n}.json"), "w"), indent=1)
    return v


with ThreadPoolExecutor(3) as ex:
    runs = list(ex.map(run, (1, 2, 3)))
ok = [v for v in runs if v.get("verdict")]
if len(ok) < 2:
    sys.exit(f"only {len(ok)} of 3 verdict runs returned a verdict; see {outdir}/verdict3-*.json")
ok.sort(key=lambda v: v["verdict"]["score"])
m = dict(ok[len(ok) // 2])
m["verdict_runs"] = [v["verdict"]["score"] for v in ok]
m["style_runs"] = [v.get("style_name") for v in ok]
json.dump(m, open(os.path.join(outdir, "verdict.json"), "w"), indent=1)
print(json.dumps(dict(score=m["verdict"]["score"], band=m["verdict"].get("band"), style=m.get("style_name"),
                      verdict_runs=m["verdict_runs"], style_runs=m["style_runs"])))
