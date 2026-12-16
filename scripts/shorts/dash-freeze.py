#!/usr/bin/env python3
"""Freeze beat for template-dash2 (Max 12-16: "pause for a second so they can hold the anchor's stuff on screen").

Where the host finishes a question and the guest pane is about to open, hold the last frame of the clip for BEAT seconds
(audio silent) and push every later clip-time in the spec back by BEAT. The host pane stays up during the hold, so her whole
rating can be read; nothing is shown early and nothing is invented.

usage: dash-freeze.py <dash-spec.json> <clip.mp4> <out-spec.json> <out-clip.mp4> [beat_seconds=1.0]
"""
import json, subprocess, sys

spec_p, clip_p, out_spec, out_clip = sys.argv[1:5]
BEAT = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
d = json.load(open(spec_p))

# a freeze sits at the start of a guest pane that directly follows an interviewer pane carrying a question
q_times = [t["t"] for t in d["timeline"] if t.get("question")]
F = []
TL = d["timeline"]
for i, m in enumerate(d["modes"]):
    if m["mode"] == "guest" and i and d["modes"][i - 1]["mode"] == "interviewer" and any(q <= m["t0"] for q in q_times):
        g = m["t0"]
        # hold where the host's rating stops being what the timeline shows (a cut can end it a moment before the guest pane)
        f = g
        for a, b in zip(TL, TL[1:]):
            ha = (a["interviewer"] or {}).get("frame") or {}
            if g - 1.5 <= b["t"] <= g and ha and not ha.get("provisional") and ha.get("head") != ((b["interviewer"] or {}).get("frame") or {}).get("head"):
                f = b["t"]
                break
        F.append(f)
F = sorted(set(F))

def M(t):
    return round(t + BEAT * sum(1 for f in F if t >= f - 1e-9), 3)

for l in d["lines"]:
    l["t0"], l["at"] = M(l["t0"]), M(l["at"])
for p in d["pages"]:
    p["t0"], p["t1"] = M(p["t0"]), M(p["t1"])
    for w in p["words"]:
        w["t0"], w["t1"] = M(w["t0"]), M(w["t1"])
for h in d["highlights"]:
    h["at"] = M(h["at"])
for m in d["modes"]:
    m["t0"] = M(m["t0"])
for t in d["timeline"]:
    t["t"] = M(t["t"])
d["cuts"] = [M(c) for c in d["cuts"]]
d["clip_seconds"] = round(d["clip_seconds"] + BEAT * len(F), 3)
d["voice"]["end"] = d["clip_seconds"]
fps = d["env"]["fps"]
v = d["env"]["v"]
for f in sorted(F, reverse=True):
    k = int(f * fps)
    v[k:k] = [0] * int(round(BEAT * fps))
d["freezes"] = [{"t0": M(f) - BEAT, "t1": M(f)} for f in F]
json.dump(d, open(out_spec, "w"), indent=1)

# retime the clip: hold the last frame at each freeze point, silent audio
src_total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clip_p]))
pts = [0.0] + F + [src_total]
vp, ap, n = [], [], 0
fc = []
for a, b in zip(pts, pts[1:]):
    last = b == src_total
    pad_v = "" if last else f",tpad=stop_mode=clone:stop_duration={BEAT}"
    pad_a = "" if last else f",apad=pad_dur={BEAT},atrim=end={b - a + BEAT}"
    fc.append(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS{pad_v}[v{n}]")
    fc.append(f"[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS{pad_a}[a{n}]")
    vp.append(f"[v{n}][a{n}]"); n += 1
fc.append("".join(vp) + f"concat=n={n}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip_p, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", out_clip], check=True)
print(json.dumps({"freezes": d["freezes"], "clip_seconds": d["clip_seconds"]}))
