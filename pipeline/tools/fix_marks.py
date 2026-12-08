#!/usr/bin/env python3
"""Move each underline (and its note and chip) onto its words, measured by short-check, before any render.

dash_spec.py times underlines from whisper -ml 1 word offsets, which run up to ~1 s off on a hearing clip. short-check's
stills pass (--stills --source-audio clip) measures each underline's own words on the audio (whisper passes + RMS) and
reports "u '<words>' first visible A vs ... onset B: EARLY/after by X s". This shifts that mark by B - A (+ LAND_AFTER), so
it lands just after its first word begins. A mark the check cannot place inside its own line (or that has no spec time) is
removed with its note; the chip stays on the key row. Nothing is scored or reworded.

usage: fix_marks.py <spec.json> <check-json from check_short.py --stills> <out-spec.json>
Exit 0 with a JSON summary; run the stills check again on the output (one pass is the countdown's gate_b method).
"""
import json, re, sys

LAND_AFTER = 0.05     # land 50 ms after the measured onset: short-check item 5 fails anything before its words
TOLERANCE = 0.08      # leave a mark alone when it already lands within this of its words
U = re.compile(r"u '(?P<w>[^']+)' first visible (?P<a>[\d.]+) vs '[^']*' \((?P<how>its own words.*?)\) onset (?P<b>[\d.]+)")


def main():
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr); sys.exit(2)
    spec = json.load(open(sys.argv[1])); chk = json.load(open(sys.argv[2]))
    ev = [e for r in chk["rows"] if r["item"] in (5, 6) for e in r["evidence"]]
    v0 = spec["voice"]["start"]
    moved, removed, kept = [], [], []
    for e in ev:
        m = U.search(e)
        if not m:
            continue
        w, a, b = m["w"], float(m["a"]), float(m["b"])
        for l in spec["lines"]:
            for mk in list(l.get("marks") or []):
                if not mk["words"].startswith(w):
                    continue
                line_a, line_b = l["at"] - v0, l["until"] - v0   # the line's span on the body clock (template LEAD 0)
                if mk.get("at0") is None or not (line_a - 0.5 <= b <= line_b + 0.5):
                    l["marks"].remove(mk); l.pop("note", None)
                    removed.append({"words": mk["words"], "why": "no spec time" if mk.get("at0") is None else f"measured onset {b} outside its line"})
                    continue
                d = b - a + LAND_AFTER
                if abs(d) <= TOLERANCE:
                    kept.append(mk["words"]); continue
                old = mk["at0"]
                mk["at0"] = round(mk["at0"] + d, 3); mk["at1"] = round(mk["at1"] + d, 3)
                mk["source"] = mk.get("source", "") + f"; moved {d:+.3f} s onto short-check's measured onset ({b})"
                for c in (x for ln in spec["lines"] for x in ln.get("chips", [])):
                    if c.get("at") is not None and abs(c["at"] - old) < 1e-6:
                        c["at"] = mk["at0"]
                moved.append({"words": mk["words"], "by": round(d, 3)})
            if l.get("marks") == []:
                l.pop("marks")
    spec.setdefault("build_notes", {})["fix_marks"] = {"moved": moved, "removed": removed, "kept": kept}
    json.dump(spec, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"out": sys.argv[3], "moved": moved, "removed": removed, "kept": kept}))


if __name__ == "__main__":
    main()
