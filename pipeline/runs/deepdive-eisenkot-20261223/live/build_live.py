#!/usr/bin/env python3
"""Put the real footage into today's Deep Dive video (Max 2026-12-23: "What can we do to make this more lively?").
Usage: build_live.py <work> <out.mp4>. Reads work/silent.mp4, timeline.json, vo/ and the source clips; draws nothing twice.
  inserts: footage between beats, whole 0.661 s beats long, so every later cut stays on the theme's grid
  covers:  footage over a beat while the anchor talks, with its own captions
  band:    the two men, moving, above the facts and the count
Sound: the theme runs once, unedited, from the end of the cold open; it is ducked less and lets go faster than story_mix."""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RUN = os.path.dirname(HERE); ROOT = os.path.abspath(os.path.join(RUN, "..", "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "pipeline", "headlines"), os.path.join(ROOT, "pipeline", "tools")]
import checks, voice  # noqa: E402
W, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
SRC = os.environ.get("LIVE_SRC", "/tmp/dd/ft"); T = os.path.join(W, "live"); os.makedirs(T, exist_ok=True)
BT, FPS, SR = 0.661, 30, 48000
AL, CBS, NBC, FOX, AID = (os.path.join(SRC, f) for f in ("alm.mp4", "cbs.mp4", "nbc.mp4", "rr126.mp4", "aid.mp4"))
FULL = "scale=1080:1920,setsar=1"
crop = lambda w, h, x, y: f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1"
fit = lambda w, h, x, y: (f"crop={w}:{h}:{x}:{y},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30[bg];"
                          f"[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:300,setsar=1")
tl = json.load(open(os.path.join(W, "timeline.json"))); S = tl["segs"]
vj = {s["seg"]: s for s in json.load(open(os.path.join(W, "vo", "voice.json")))["segs"]}
iv = lambda seg: [(S[seg]["vs"] + a, S[seg]["vs"] + b, t) for a, b, t in vj[seg]["iv"]]
CO = 3.1

# shots: (source, start, seconds, filter); a list is a run of cuts
Q = 5 * BT; C = 9 * BT; E = 3 * BT
INS = [  # after which body time, length, shots, voice (file or clip sound), labels [(from, to, label)]
    {"at": S["b0"]["end"], "secs": Q, "vo": os.path.join(HERE, "q.wav"), "vo_at": 0.2,
     "shots": [(AL, 9.0, 2 * BT, FULL), (AL, 12.0, 3 * BT, crop(540, 960, 150, 560))],
     "labels": [(0, Q, {"cap": "So what did the prime minister beside him say?", "name": "Gadi Eisenkot", "source": "Israel's prime minister  |  Video: Al-Monitor", "top": 1170})]},
    {"at": S["b0"]["end"], "secs": C, "clip": (CBS, 0.0),
     "shots": [(CBS, 0.0, 6 * BT, crop(456, 810, 30, 10)), (CBS, 6 * BT, 3 * BT, crop(456, 810, 1390, 10))],
     "labels": [(0, C, {"cap": "It is a true honor to be here with President Trump.", "said": 1, "name": "Gadi Eisenkot, Dec. 22", "source": "Video: CBS News", "top": 1170})]},
    {"at": S["facts"]["end"], "secs": E, "clip": (AL, 29.8), "ends": 1.70,
     "shots": [(AL, 29.8, E, crop(810, 1440, 270, 330))],
     "labels": [(0, E, {"cap": "He actually suggested it should end.", "said": 1, "name": "Donald Trump, on Netanyahu", "source": "Dec. 22  |  Video: Al-Monitor", "top": 1170})]},
]
b1 = iv("b1"); b3 = iv("b3"); b5 = iv("b5")
def said(rows, a, b): return [(max(a, x) - a, min(b, y + 0.25) - a, t) for x, y, t in rows if x < b - 0.05 and y > a]
b0 = iv("b0")
COV = [
    {"a": tl["opening"]["hook_in"] + 1.72, "b": S["b0"]["end"], "shots": [(NBC, 16.0, 9, fit(990, 1080, 400, 0))], "rows": b0, "source": "Video: NBC News"},
    {"a": S["b2"]["start"], "b": S["b2"]["end"], "photo": os.path.join(RUN, "Benjamin-Netanyahu.jpg"), "rows": iv("b2"), "name": "Benjamin Netanyahu", "source": "Photo: Avi Ohayon, Israel GPO, CC BY-SA 3.0"},
    {"a": b1[1][0] - 0.05, "b": b1[2][0] - 0.05, "shots": [(NBC, 12.0, 1.2, fit(990, 1080, 400, 0)), (NBC, 25.0, 9, crop(495, 880, 560, 120))], "rows": b1, "source": "Video: NBC News", "name": "The handshake"},
    {"a": S["b3"]["start"], "b": b3[2][0] - 0.3, "shots": [(CBS, 47.0, 2 * BT, crop(456, 810, 30, 10)), (AL, 20.0, 9, crop(540, 960, 170, 560))], "rows": b3, "name": "Gadi Eisenkot", "source": "Video: CBS News, Al-Monitor"},
    {"a": S["b5"]["start"], "b": b5[1][0] + 0.62, "shots": [(AID, 17.0, 9, fit(500, 560, 350, 0))], "rows": b5, "name": "Donald Trump, Dec. 22", "source": "White House video, Fox News feed"},
]
BAND = [(S["facts"]["start"], S["facts"]["end"], 0.3), (S["b4"]["start"], S["b4"]["end"], 72.0)]

def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, stdin=subprocess.DEVNULL)
f = lambda t: int(round(t * FPS))
labels = []
def lab(d):
    d = {"id": f"l{len(labels)}", **d}; labels.append(d); return os.path.join(T, d["id"] + ".png")

def shoot(name, frames, shots, labs, photo=None):
    """One silent 1080x1920 piece, exactly `frames` long: its cuts, then its labels."""
    ins, fc, n, left = [], [], 0, frames
    if photo:
        ins += ["-loop", "1", "-framerate", "30", "-t", f"{frames/FPS+0.2:.3f}", "-i", photo]
        fc.append(f"[0:v]scale=-2:2400,crop=1350:2400,zoompan=z='1.0+0.12*on/{frames}':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*0.25':d=1:s=1080x1920:fps=30,setsar=1,trim=end_frame={frames},setpts=PTS-STARTPTS[v0]"); n = 1
    else:
        for i, (src, st, secs, vf) in enumerate(shots):
            k = left if i == len(shots) - 1 else f(secs); left -= k
            ins += ["-ss", f"{st:.3f}", "-t", f"{k/FPS+0.3:.3f}", "-i", src]
            tagd = vf.replace("[a]", f"[a{i}]").replace("[b]", f"[b{i}]").replace("[bg]", f"[bg{i}]").replace("[fg]", f"[fg{i}]")
            fc.append(f"[{i}:v]fps=30,{tagd},trim=end_frame={k},setpts=PTS-STARTPTS,format=yuv420p[v{i}]"); n += 1
    fc.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[x0]")
    for j, (a, b, png) in enumerate(labs):
        ins += ["-i", png]; fc.append(f"[x{j}][{n+j}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[x{j+1}]")
    p = os.path.join(T, name + ".mp4")
    ff(*ins, "-filter_complex", ";".join(fc), "-map", f"[x{len(labs)}]", "-frames:v", str(frames), "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", p)
    return p

jobs = []
for i, x in enumerate(INS): jobs.append((f"ins{i}", x["secs"], x, [(a, b, lab(d)) for a, b, d in x["labels"]]))
for i, c in enumerate(COV):
    rows = said(c["rows"], c["a"], c["b"])
    ls = [(a, rows[k + 1][0] if k + 1 < len(rows) else c["b"] - c["a"], lab({"cap": t, "name": c.get("name"), "source": c.get("source"), "top": 1170})) for k, (a, b, t) in enumerate(rows)]
    if ls and ls[0][0] > 0: ls[0] = (0, ls[0][1], ls[0][2])
    jobs.append((f"cov{i}", c["b"] - c["a"], c, ls))
credit = lab({"source": "White House video, Fox News feed", "top": 8})
json.dump(labels, open(os.path.join(T, "labels.json"), "w"))
subprocess.run(["node", os.path.join(HERE, "labels.mjs"), os.path.join(W, "stage-r.html"), os.path.join(T, "labels.json"), T], check=True)
from concurrent.futures import ThreadPoolExecutor
# frame-exact spans on the body
def span(c): return f(c["a"]), f(c["b"])
P = {}
def go(j):
    name, secs, x, ls = j
    n = (span(x)[1] - span(x)[0]) if name.startswith("cov") else f(secs)
    P[name] = (shoot(name, n, x.get("shots"), ls, x.get("photo")), n)
with ThreadPoolExecutor(2) as ex: list(ex.map(go, jobs))

# body with its covers and the moving band
ins = ["-i", os.path.join(W, "silent.mp4")]; fc = ["[0:v]setsar=1,format=yuv420p[y0]"]; k = 0; n = 1
for i, (a, b, st) in enumerate(BAND):
    ins += ["-ss", str(st), "-t", f"{b-a+0.2:.3f}", "-i", FOX]
    fc.append(f"[{n}:v]fps=30,crop=1280:320:0:66,scale=1080:270:flags=lanczos,setsar=1,setpts=PTS-STARTPTS,tpad=start={f(a)}[d{i}];[y{k}][d{i}]overlay=0:0:eof_action=pass:enable='between(n,{f(a)},{f(b)-1})'[y{k+1}]"); k += 1; n += 1
body = os.path.join(T, "body.mp4")
ff(*ins, "-filter_complex", ";".join(fc), "-map", f"[y{k}]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", body)

# cold open picture, then body pieces and inserts in order
pre = os.path.join(W, "cold_open_tmp", "prefix.mp4")
total_body = f(tl["total"]); pieces, cur = [(pre, 0, f(CO))], 0
shift = []  # (body time, seconds added before it)
def upto(c):
    """The body from `cur` to frame c, with each cover in its place."""
    global cur
    for i, v in enumerate(COV):
        a, b = span(v)
        if cur <= a and b <= c:
            if a > cur: pieces.append((body, cur, a))
            pieces.append((P[f"cov{i}"][0], 0, b - a)); cur = b
    if c > cur: pieces.append((body, cur, c)); cur = c
for i, x in enumerate(INS):
    upto(f(x["at"]))
    pieces.append((P[f"ins{i}"][0], 0, P[f"ins{i}"][1])); shift.append((x["at"], P[f"ins{i}"][1] / FPS))
upto(total_body)
ins, fc = [], []
for i, (p, a, b) in enumerate(pieces):
    ins += ["-i", p]; fc.append(f"[{i}:v]fps=30,trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[p{i}]")
fc.append("".join(f"[p{i}]" for i in range(len(pieces))) + f"concat=n={len(pieces)}:v=1:a=0[v]")
N = sum(b - a for _, a, b in pieces); D = N / FPS

# sound: the voices and the clips on one bus, the theme under it
def pcm(src, *a): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-i", src, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def rms(x):
    h = x[:len(x) // 2400 * 2400].reshape(-1, 2400); e = np.sqrt((h ** 2).mean(1)); return float(np.sqrt((e[e > e.max() * 0.2] ** 2).mean()))
bus = np.zeros(int(D * SR) + SR, np.float32); marks = []
ref = rms(pcm(os.path.join(W, "vo", "facts.wav")))
def put(x, t, what, gain=1.0):
    i = int(t * SR); bus[i:i + len(x)] += x * gain; marks.append({"what": what, "at": round(t, 3), "end": round(t + len(x) / SR, 3)})
def at(body_t): return CO + body_t + sum(s for b, s in shift if body_t >= b - 1e-6)
for s in vj.values():
    x = pcm(os.path.join(W, "vo", s["seg"] + ".wav")); put(x, at(S[s["seg"]]["vs"]), s["seg"])
def clip(src, st, secs, clean=False):
    x = pcm(src, "-ss", f"{st:.3f}", "-t", f"{secs:.3f}")
    if clean:
        raw = os.path.join(T, "raw.wav"); ff("-ss", f"{max(0,st-3):.3f}", "-t", f"{secs+3:.3f}", "-i", src, "-vn", "-ac", "1", "-ar", str(SR), "-af", "highpass=f=110,afftdn=nr=14:nf=-32:tn=1,lowpass=f=7500", raw)
        x = pcm(raw)[-int(secs * SR):]
    n1, n2 = int(0.03 * SR), int(0.12 * SR); x[:n1] *= np.linspace(0, 1, n1); x[-n2:] *= np.linspace(1, 0, n2); return x
x = clip(os.path.join(RUN, "cut30", "src", "wh-aid-720.mp4"), 11.36, CO + 0.3); put(x, 0, "cold open", ref / rms(x))
t = CO + S["b0"]["end"]
for i, x in enumerate(INS):
    if i == 2: t = CO + S["facts"]["end"] + (P["ins0"][1] + P["ins1"][1]) / FPS
    if x.get("vo"): put(pcm(x["vo"]), t + x["vo_at"], f"insert {i}")
    else:
        y = clip(*x["clip"], x["secs"], clean=x["clip"][0] == AL)
        if x.get("ends"): e, k = int(x["ends"] * SR), int(0.08 * SR); y[e:e + k] *= np.linspace(1, 0, k); y[e + k:] = 0  # ends on the whole sentence, not the next word
        put(y, t, f"insert {i} clip", ref / rms(y))
    t += P[f"ins{i}"][1] / FPS
bus = bus[:int(D * SR)]
busp = os.path.join(T, "bus.f32"); (bus * 0.9 / max(1.0, float(np.abs(bus).max()))).astype(np.float32).tofile(busp)
BEDDB, RATIO, REL = float(os.environ.get("BEDDB", -4)), os.environ.get("RATIO", "3.5"), os.environ.get("REL", "140")
ms = int(round(CO * 1000)); m = len(pieces); limit, gain = 0.75, 0.0
for _ in range(6):
    a = [f"[{m}:a]adelay={ms}|{ms},atrim=0:{D:.3f},aresample=48000,aformat=channel_layouts=stereo,volume={BEDDB}dB[bed]",
         f"[{m+1}:a]aformat=channel_layouts=stereo,apad=whole_dur={D:.3f},asplit=2[k][s]",
         f"[bed][k]sidechaincompress=threshold=0.035:ratio={RATIO}:attack=15:release={REL}[bd]",
         f"[bd][s]amix=inputs=2:normalize=0:weights='1 1.6',afade=t=out:st={D-0.8:.3f}:d=0.8,loudnorm=I=-14.6:TP=-2:LRA=11,volume={gain:.2f}dB,aresample=48000,alimiter=limit={limit:.3f}:attack=3:release=50:level=disabled[a]"]
    vid = os.path.join(T, "video.mp4")
    if _ == 0: ff(*ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", vid)
    a = [q.replace(f"[{m}:a]", "[1:a]").replace(f"[{m+1}:a]", "[2:a]") for q in a]
    ff("-i", vid, "-i", checks.BED, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", busp, "-filter_complex", ";".join(a), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{D:.3f}", OUT)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", OUT, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; r = r[r.rfind("Summary:"):]
    lufs = float(r.split("I:")[1].split("LUFS")[0]); peak = float(r.split("Peak:")[1].split("dBFS")[0])
    if peak <= -1.5 and -15 <= lufs <= -14: break
    if peak > -1.5: limit *= 10 ** (-(peak + 2) / 20)
    if not -15 <= lufs <= -14: gain = round(gain - 14.5 - lufs, 2)
res = {"secs": round(D, 3), "lufs": lufs, "true_peak": peak, "sound": sorted(marks, key=lambda q: q["at"])}
json.dump(res, open(os.path.join(W, "live.json"), "w"), indent=1); print(json.dumps(res))
