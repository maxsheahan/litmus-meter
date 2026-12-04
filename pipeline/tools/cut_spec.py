#!/usr/bin/env python3
"""Cut a built meter-Short spec's footage early (2026-12-03, Huang v10, Max "cut both"): drop every line that starts at or
after the cut, end voice.end at the cut and set the render19 fade-out. Refuses if a dropped line is scored, tagged or read.
Usage: cut_spec.py <in-spec.json> <out-spec.json> <cut_s> <fade_out_s> [drop_from_s]
drop_from (default cut): lines starting at or after it are dropped; Deepgram may start the next word before the audible cut."""
import json, sys, os
src, out, cut, fo = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
drop_from = float(sys.argv[5]) if len(sys.argv) > 5 else cut
if os.path.exists(out): sys.exit(f"refusing to overwrite {out}")
s = json.load(open(src))
keep = [l for l in s["lines"] if l["at"] < drop_from]; drop = [l for l in s["lines"] if l["at"] >= drop_from]
bad = [l["text"] for l in drop if l.get("call") or l.get("tag") or l.get("shrank") or l.get("grew") or l.get("claim")]
if bad: sys.exit(f"dropped lines carry a score, tag or reading: {bad}")
late = [l["text"] for l in keep if l["until"] > max(cut, drop_from)]
if late: sys.exit(f"kept lines run past the cut: {late}")
s["lines"] = keep; s["voice"]["end"] = cut; s["voice"]["fade_out"] = fo
s["voice"]["cut_note"] = f"footage ends {cut} s (clip time), audio fade-out {fo} s; dropped: " + " | ".join(f'{l["speaker"]}: {l["text"]}' for l in drop)
json.dump(s, open(out, "w"), indent=1)
print(f"kept {len(keep)} lines, dropped {len(drop)}: " + "; ".join(l["text"] for l in drop))
