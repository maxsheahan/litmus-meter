#!/usr/bin/env python3
"""Producer-format gate: an interview Short is only what producer.md builds (Max 2026-12-19: "This was supposed to be an interview.").

Usage: format_gate.py <run-dir>
The 12-19 Massie vs Melania Short was built twice in the wrong format (v1 quote cards, v2 a bespoke captions renderer) because nothing refused it.
A final.mp4 is a Producer Short only if its run folder holds the artefacts the Producer steps write:
  calls-3run.json (step 4, three scored runs), dash-spec.json (step 5-dash2) or spec-v1.json (meter66 body), intro.mp4 and end.mp4 (step 7),
  check-spotlight.json with verdict PASS (step 10b).
Exit 0 PASS, 1 FAIL with the missing items. upload_youtube.py (and --preflight) calls problems(); formats with their own build
(headlines, deep-dive, countdown, long-form, ad) are exempt there by their declared "rubric"."""
import json, os, sys

NEED = ("calls-3run.json", "intro.mp4", "end.mp4", "check-spotlight.json")
BODY_ANY = ("dash-spec.json", "spec-v1.json")


def find(run, name):
    for base in (run, os.path.join(run, "run"), os.path.join(run, "out")):
        p = os.path.join(base, name)
        if os.path.isfile(p):
            return p
    return None


def problems(run):
    bad = ["%s is missing: not a Producer-workflow Short (producer.md; interview-bad.md X1-X5)" % n for n in NEED if not find(run, n)]
    if not any(find(run, n) for n in BODY_ANY):
        bad.append("neither dash-spec.json nor spec-v1.json is present: the body was not made by the Producer steps")
    p = find(run, "check-spotlight.json")
    if p:
        try:
            if json.load(open(p)).get("verdict") != "PASS":
                bad.append("check-spotlight.json is not PASS")
        except ValueError:
            bad.append("check-spotlight.json is not JSON")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    b = problems(sys.argv[1])
    for x in b:
        print("format_gate: " + x)
    print("format_gate: " + ("FAIL" if b else "PASS"))
    sys.exit(1 if b else 0)
