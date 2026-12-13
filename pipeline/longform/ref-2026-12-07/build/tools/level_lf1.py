#!/usr/bin/env python3
"""level_lf1.py (2026-12-07, weekly long-form v1) = the Short's level_spans.py (funniest-week build/tools, Max 2026-12-06 "some ends
that are a little loud") for the long tape, with one change: consecutive clip entries of the same speaker in the same segment are one
span (the long-form splits an answer into several clip entries only so the notes box holds at most 4; leveling them apart would step
the gain inside a sentence). Each span is measured (integrated LUFS) and given one gain so every span lands on the median of the answer
spans; gains ramp over 40 ms at the boundaries. Card gaps are silent, so a span that runs across one is measured on its speech only.
Video is copied. usage: level_lf1.py <joined.mov> <spec.json> <out.mov> <report.json>"""
import sys, json, subprocess, os, numpy as np, scipy.io.wavfile as w
J, SP, OUT, REP = sys.argv[1:5]; tmp = OUT + ".wav"
s = json.load(open(SP)); END = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", J], capture_output=True, text=True).stdout)
def lufs(a, b, f=J):
    r = subprocess.run(["ffmpeg", "-nostdin", "-ss", str(a), "-t", str(b - a), "-i", f, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r[r.rfind("Summary"):].split("I:")[1].split("LUFS")[0])
C = []
for c in s["clips"]:
    if C and C[-1]["speaker"] == c["speaker"] and C[-1]["seg"] == c["seg"] and bool(C[-1].get("question")) == bool(c.get("question")): continue
    C.append(c)
spans = [(c.get("question", False), c["speaker"], c["at"], C[i + 1]["at"] if i + 1 < len(C) else END) for i, c in enumerate(C)]
before = [lufs(a, b) for q, sp, a, b in spans]
target = float(np.median([L for (q, *_), L in zip(spans, before) if not q]))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", J, "-vn", "-c:a", "pcm_s16le", tmp], check=True)
sr, x = w.read(tmp); x = x.astype(np.float64); n = len(x)
g = np.zeros(n); R = 0.04
for (q, sp, a, b), L in zip(spans, before):
    i0, i1 = int(a * sr), min(n, int(b * sr)); g[i0:i1] = target - L
gs = g.copy(); k = int(R * sr)
for q, sp, a, b in spans[1:]:
    i = int(a * sr); lo, hi = max(0, i - k // 2), min(n, i + k // 2); gs[lo:hi] = np.linspace(g[lo - 1] if lo > 0 else g[lo], g[hi] if hi < n else g[hi - 1], hi - lo)
y = x * (10 ** (gs / 20))[:, None]
w.write(tmp, sr, np.clip(y, -32768, 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", J, "-i", tmp, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", OUT], check=True)
after = [lufs(a, b, OUT) for q, sp, a, b in spans]
rep = dict(target=target, spans=[dict(kind="Q" if q else "A", speaker=sp, at=round(a, 3), to=round(b, 3), before=L0, gain=round(target - L0, 1), after=L1) for (q, sp, a, b), L0, L1 in zip(spans, before, after)])
json.dump(rep, open(REP, "w"), indent=0); os.replace(tmp, OUT[:-4] + ".wav")
for r in rep["spans"]: print(r)
print("target", target)
