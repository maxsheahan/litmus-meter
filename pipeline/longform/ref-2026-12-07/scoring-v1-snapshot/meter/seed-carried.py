#!/usr/bin/env python3
"""Weekly long-form 2026-12-07: seed the Short's per-run meter results for CARRIED lines (carried.json) into dial-N.json and
readings-N.json BEFORE run-meter.sh asks the meter anything. score-key-par.mjs and readings-key.mjs skip keys already present
(both are resumable), so carried lines keep the Short's readings run for run (Short run N -> long run N) and are never re-asked,
while still standing in video-plan.json as context (the previous two lines) for the new lines after them and in each group's
whole-answer verdict. Refuses if a carried line's text in video-plan.json is not the Short's text, word for word.
Safe to run again: it only (re)writes the carried keys and leaves every other key as it is."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SHORT = os.path.expanduser("~/litmus-shorts-work/funniest-week-2026-12-07/build")
C = json.load(open("carried.json")); plan = {p["group"]: p for p in json.load(open("video-plan.json"))}
for n in (1, 2, 3):
    for kind in ("dial", "readings"):
        path = f"{kind}-{n}.json"
        out = json.load(open(path)) if os.path.exists(path) else {"lines": {}}
        for k, c in C.items():
            g, i = k.rsplit("-", 1); text = plan[g]["lines"][int(i) - 1]
            src = json.load(open(f"{SHORT}/{c['meter_dir']}/{kind}-{n}.json"))["lines"][c["meter_key"]]
            if src.get("dropped") or src.get("text") != text:
                sys.exit(f"REFUSED {k}: {c['meter_dir']}/{kind}-{n}.json {c['meter_key']} is dropped or its text differs from video-plan.json")
            out["lines"][k] = dict(src, carried_from=f"{c['meter_dir']}/{kind}-{n}.json#{c['meter_key']}")
        json.dump(out, open(path, "w"), indent=1)
print(f"seeded {len(C)} carried lines into dial-1..3.json and readings-1..3.json")
