#!/usr/bin/env python3
"""The status line for a review post: grade and judge result with the timestamps of the files they come from (Massie lesson 23).

On 12-19 a thread told Max the blind judge had been re-run when it had not. Rule: no status line without the output file's timestamp, and
a grade or judge older than final.mp4 is stale and is reported as such, never as current.

Usage: review_status.py <run-dir>      prints one line; exit 1 if the rubric or the judge is missing or older than final.mp4
  e.g. "final.mp4 12-19 21:04 | rubric B 35/40 (rubric.json 12-19 21:10) | judge ran (judged.json 12-19 21:08)"
"""
import json, os, sys, time


def stamp(p):
    return time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(p)))


def status(d):
    fv = os.path.join(d, "final.mp4")
    if not os.path.exists(fv):
        return "NO final.mp4 in the run folder", False
    parts, ok = ["final.mp4 " + stamp(fv)], True
    for name, label in (("rubric.json", "rubric"), ("judged.json", "judge")):
        p = os.path.join(d, name)
        if not os.path.exists(p):
            parts.append(f"{label}: NOT RUN (no {name})"); ok = False; continue
        stale = os.path.getmtime(p) < os.path.getmtime(fv) - 1
        what = ""
        if name == "rubric.json":
            r = json.load(open(p)); what = f" {r.get('grade')} {r.get('total')}/40"
        parts.append(f"{label}{what} ({name} {stamp(p)})" + (" STALE: older than final.mp4, re-run it" if stale else ""))
        ok = ok and not stale
    return " | ".join(parts), ok


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    line, ok = status(sys.argv[1])
    print(line)
    sys.exit(0 if ok else 1)
