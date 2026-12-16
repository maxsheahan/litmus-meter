#!/usr/bin/env python3
"""Data for the spotlight end screen (pipeline/cards/focus-end.html) from one built kind A spec.

Usage: focus_end.py <format> <spec.json> <music.mp3> <out.json> [--bg <last-frame.jpg>] [--hold <s>]

Max, 2026-12-10: the end shows only the readings that matter ("the full dashboard... sounds like overkill"), picked by
pick_focus.py, and every hit lands on the music's beat (take B), with the score itself never edited ("don't want to mess
up score"). It never scores anything: the numbers come from the spec, the spotlight from pick_focus.py, the beat grid from
the music file that plays under the end.

music.mp3 is the bed that plays under the end screen: the call's variant (mix-throughout.sh starts it 0.2 s before the
close, so end-screen time t is music time t + 0.2). The grid is fitted on the end screen's own window: over a long window the
half-beat drifts by up to 0.1 s (measured on the Straight take 2026-12-10)."""
import base64, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pick_focus import pick, read

LEAD_IN = 0.2            # the variant starts this long before the close (mix-throughout.sh VDELAY)
SR, HOP, WIN = 22050, 256, 1024
H_RANGE = (0.300, 0.360) # half-beat, s: the LITMUS takes run ~89-92 bpm (0.325-0.337)
WINDOW = 20.0            # seconds of music after the close the end screen can span


def onset_env(pcm):
    """spectral flux: summed positive change of the log magnitude spectrum, one value per HOP samples"""
    n = 1 + max(0, (len(pcm) - WIN) // HOP)
    w = np.hanning(WIN)
    frames = np.stack([pcm[i * HOP:i * HOP + WIN] * w for i in range(n)]) if n > 1 else np.zeros((1, WIN))
    mag = np.log1p(np.abs(np.fft.rfft(frames, axis=1)))
    flux = np.maximum(0, np.diff(mag, axis=0)).sum(axis=1)
    return np.concatenate([[0.0], flux]), HOP / SR


def fit_grid(env, dt, length):
    """(t0, h): the half-beat h and the beat t0 whose grid collects the most onset strength over [0, length)"""
    t = np.arange(len(env)) * dt + WIN / (2 * SR)   # a flux value belongs to its window's centre
    best = (-1.0, 0.0, 0.0)
    for h in np.arange(H_RANGE[0], H_RANGE[1], 0.0005):
        for ph in np.arange(0, h, 0.0025):
            sc = np.interp(np.arange(ph, length, h), t, env).mean()   # mean, not sum: a sum favours the smaller step
            if sc > best[0]:
                best = (sc, ph, h)
    _, ph, h = best
    on = np.interp(np.arange(ph, length, 2 * h), t, env).sum()
    off = np.interp(np.arange(ph + h, length, 2 * h), t, env).sum()
    t0 = ph if on >= off else ph + h
    t0 = (t0 + 0.15) % (2 * h) - 0.15   # the first beat at or just before the close, so the end screen opens on it
    return (round(float(t0), 4), round(float(h), 5))


def music_grid(path, length=WINDOW):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(LEAD_IN), "-t", str(length), "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    env, dt = onset_env(np.frombuffer(raw, dtype=np.float32))
    return fit_grid(env, dt, length)


def build(fmt, spec, grid, bg=None):
    spk = spec["speaker"]
    r = spec.get("report") or {}
    r = (r.get("speakers") or {}).get(spk, r)
    col = next(c for c in spec["card"]["columns"] if c["speaker"] == spk)
    q = next((c for c in spec.get("clips", []) if c.get("question")), {})
    heads = [l for l in spec["lines"] if l.get("call") and not l.get("cont") and l["speaker"] == spk]
    u, a = r.get("use") or {}, r.get("appeals") or {}
    ducked, asked = col["answers"]["ducked"], col["answers"]["asked"]
    parts = []
    if u.get("bigger"): parts.append("%d claim%s inflated." % (u["bigger"], "s" if u["bigger"] > 1 else ""))
    if u.get("narrower"): parts.append("%d shrunk." % u["narrower"])
    if ducked: parts.append("Ducked %d of %d." % (ducked, asked))
    return dict(name=col.get("name", spk), last=spk.split()[-1], role=col.get("role", ""), outlet=q.get("label", ""),
                asked=q.get("asked") or spec.get("asked", ""), heads=[dict(call=h["call"], heat=h["heat"], text=h["text"]) for h in heads],
                heat=r.get("heat", 1.0), band=r.get("band", ""), style=r.get("style", ""), use=u,
                appeals=dict(facts=a.get("facts", 0), trust=a.get("trust", 0), emotion=a.get("emotion", 0)),
                ducked=ducked, questions=asked, target=(spec.get("target") or {}).get("smaller"),
                end=dict(lead=(spec.get("endcard") or {}).get("lead", "Read the full story"), url=(spec.get("endcard") or {}).get("url", "litmusreport.com")),
                source=spec.get("source_line", ""), payoff=" ".join(parts) or "Stated plainly. Nothing inflated, nothing shrunk.",
                focus=spec.get("focus") or pick(fmt, [read(spec)]), beat={"t0": grid[0], "h": grid[1]}, bg=bg)


def main(argv):
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1] in ("--bg", "--hold"))]
    if len(args) < 4:
        print(__doc__.split("\n\n")[1]); return 1
    fmt, spec_path, music, out = args[:4]
    bg = None
    if "--bg" in argv:
        p = argv[argv.index("--bg") + 1]
        bg = "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()
    d = build(fmt, json.load(open(spec_path)), music_grid(music), bg)
    if "--hold" in argv:   # extra end-card seconds, so the sign-off line keeps its music tail (end_tail.py, 1.0 to 2.5 s)
        d["hold"] = float(argv[argv.index("--hold") + 1])
    json.dump(d, open(out, "w"), indent=1, ensure_ascii=False)
    f = d["focus"]
    print("focus_end: lead %s, also %s, calm %s, beat t0 %.3f h %.4f" % (f["lead"], f["also"], bool(f.get("calm")), d["beat"]["t0"], d["beat"]["h"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
