#!/usr/bin/env python3
"""Cold open for interview Shorts (Max 2026-12-19 5:31 PM: "It's good. It needs a cold open, though."; Massie lesson 27).

Every interview Short (did-they-answer, friendly, pivot) opens on 3 to 5 s of the SOURCE footage before the theme: the hottest whole line
of the exchange, the host's question by default. Same idea as the Deep Dive's cold open (deep-dive-video.md step 2).

Usage: interview_cold_open.py check <cold-open.json> <dash-spec.json|spec-v1.json> [--secs-file cold.mp4]
cold-open.json = {"start": <seconds into the cut>, "secs": 3..5, "label": "<the line, word for word>"}.
GATE (exit 1): secs outside 3-5; label not word for word in the spec's caption text; the label is not a whole sentence (must end . ? or !);
start+secs beyond the cut. check_spotlight.py S10 then measures the finished file (item() below)."""
import json, os, re, subprocess, sys

INTERVIEW = ("did-they-answer", "friendly", "pivot")
MIN_S, MAX_S = 3.0, 5.0
nm = lambda x: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9%' ]", " ", (x or "").lower().replace("\u2019", "'"))).strip()


def spec_text(spec):
    if "pages" in spec:   # dash-spec
        return " ".join(w["w"] for p in spec["pages"] for w in p["words"])
    return " ".join(l.get("text", "") for l in spec.get("lines", []))


def problems(cold, spec, cut_secs=None):
    bad = []
    if not cold:
        return ["no cold open: an interview Short opens on 3-5 s of the source footage before the theme (producer.md step 7b0)"]
    secs = float(cold.get("secs", 0))
    if not MIN_S <= secs <= MAX_S:
        bad.append("cold open is %.1f s: 3 to 5 s" % secs)
    label = (cold.get("label") or "").strip()
    if not label or nm(label) not in nm(spec_text(spec)):
        bad.append("cold-open label is not word for word in the spec's captions: %r" % label)
    if label and not re.search(r"[.?!][\"'\u201d)]*$", label):
        bad.append("cold-open label must be a whole sentence (ends . ? or !), not a fragment: %r" % label)
    if cut_secs is not None and float(cold.get("start", 0)) + secs > cut_secs + 0.05:
        bad.append("cold open runs past the end of the cut")
    return bad


def item(fmt, run, final, cold, total, same):
    """(ok, note) for check_spotlight S10, or (None, '') when the format is not an interview format."""
    if fmt not in INTERVIEW:
        return None, ""
    try:
        spec = json.load(open(os.path.join(run, "spec-v1.json")))
    except Exception:
        spec = {}
    bad = problems(cold, spec) if cold else problems(None, spec)
    if cold and not bad:
        cm = os.path.join(run, "cold.mp4")
        if not os.path.exists(cm):
            bad.append("cold.mp4 is not in the run folder")
        else:
            a, b = same(final, 0.5, cm, 0.5), same(final, float(cold["secs"]) - 0.1, cm, float(cold["secs"]) - 0.1)
            if a is None or b is None or a >= 12 or b >= 12:
                bad.append("the finished file does not open on cold.mp4 (luma diff %s / %s)" % (a, b))
    return (not bad), ("cold open %.1f s: %r" % (float(cold["secs"]), cold.get("label")) if not bad else "; ".join(bad))


def main(argv):
    if len(argv) < 3 or argv[0] != "check":
        print(__doc__); return 2
    cold, spec = json.load(open(argv[1])), json.load(open(argv[2]))
    bad = problems(cold, spec)
    for b in bad:
        print("cold_open: " + b)
    print("cold_open: %s" % ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
