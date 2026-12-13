#!/usr/bin/env python3
"""mix_ktr.py (2026-12-13, Kiss the Ring long form) = last week's mix_lf5.py with no narration:
 speech stem = the leveled tape only (two-pass loudnorm -14, as the renderer's voice track), +3.5 dB, limiter;
 the swing bed loops on bar lines exactly as lf5 (music otherwise unedited); bed gain per region (opening, each card/verdict/ledger
 piece, each speaker span inside a tape part) 19.5 LU under that region's speech; card regions with no speech keep the start gain;
 the end card swells +6 dB (no sign-off take). Regions come from seg/tape.json instead of lf5_plan.
usage: mix_ktr.py <spec.json> <outdir/>"""
import sys, os, json, subprocess, numpy as np, scipy.io.wavfile as w
from scipy.signal import stft
REF = "/home/user/litmus-meter/pipeline/longform/ref-2026-12-07/build/tools"; sys.path.insert(0, os.path.join(REF, "checker-wide"))
import av as CK
SP, D = sys.argv[1], sys.argv[2].rstrip("/") + "/"; os.makedirs(D, exist_ok=True)
SR = 48000; spec = json.load(open(SP)); OPEN = spec["opening"]["secs"]; V = spec["voice"]; END = V["end"]
CLOSE = OPEN + END - 0.4; ENDC_T = CLOSE + spec["hold"]["secs"]; TOTAL = ENDC_T + spec["endcard"]["secs"]; N = int(round(TOTAL * SR))
BUILD = os.path.dirname(os.path.abspath(SP))
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
def rd(p):
    x = w.read(p)[1].astype(np.float32) / 32768; return x if x.ndim > 1 else np.stack([x, x], 1)
# ---- (a) speech stem ----
tape = os.path.join(BUILD, V["file"])
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(V["start"]), "-to", str(END), "-i", tape, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rfind("{"):m.rfind("}") + 1]); FO = V.get("fade_out", 0.15)
ff("-ss", str(V["start"]), "-to", str(END), "-i", tape, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,afade=t=in:d=0.08,afade=t=out:st=%.3f:d=%s"
   % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"], END - V["start"] - FO, FO), "-ar", str(SR), "-ac", "2", D + "voice-render.wav")
voice = rd(D + "voice-render.wav"); S = np.zeros((N, 2), np.float32); i0 = int(round(OPEN * SR)); S[i0:i0 + len(voice)] = voice[:N - i0]
takes = []
w.write(D + "speech-raw.wav", SR, (np.clip(S, -1, 1) * 32767).astype(np.int16))
ff("-i", D + "speech-raw.wav", "-af", "volume=3.5dB,aresample=192000,alimiter=limit=0.66:level=0:attack=1:release=50,aresample=48000", "-c:a", "pcm_s16le", D + "speech.wav")
SPW = rd(D + "speech.wav")[:N]
# ---- (b) bed ----
ff("-i", "/home/user/litmus-meter/pipeline/music/litmus-reading-swing-2m05.m4a", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", D + "swing.wav")
X0 = rd(D + "swing.wav"); L = len(X0) / SR
f_, tt, Z = stft(X0.mean(1), SR, nperseg=2048, noverlap=2048 - 512); A = np.abs(Z); FR = SR / 512
on = np.maximum(0, np.diff(np.log1p(A * 100), axis=1)).sum(0); on -= np.convolve(on, np.ones(16) / 16, "same"); on = np.maximum(on, 0)
ac = np.correlate(on, on, "full")[len(on) - 1:]; lo, hi = int(FR * 60 / 200), int(FR * 60 / 60); lag = lo + int(np.argmax(ac[lo:hi])); beat = lag / FR
best = (0, beat, 0)
for b in np.arange(beat * 0.98, beat * 1.02, 0.0005):
    for ph in np.arange(0, b, 0.01):
        idx = ((ph + np.arange(0, L - 1, b)) * FR).astype(int); idx = idx[idx < len(on)]; sc = on[idx].mean()
        if sc > best[0]: best = (sc, b, ph)
_, beat, ph = best
bars = [(ph + q * beat) for q in range(4)]
q = int(np.argmax([on[((p + np.arange(0, L - 1, 4 * beat)) * FR).astype(int).clip(0, len(on) - 1)].mean() for p in bars]))
bar = 4 * beat; b0 = bars[q]; BL = [b0 + i * bar for i in range(int((L - b0) / bar) + 1)]
TAILCUT = 0.40; need = TOTAL - (L - TAILCUT)
def sim(i, j):
    a0, c0 = int(BL[i] * FR), int(BL[j] * FR); n = int(2 * bar * FR); u, v = on[a0:a0 + n], on[c0:c0 + n]
    return float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-9)) if len(u) == len(v) == n else -1
cands = []
for k in range(int(np.ceil(0.5 * L / bar)), len(BL)):   # the loop is at least half the song, so it repeats about four times, not dozens (lf1a: a 9-bar loop ran 37 times)
    reps = int(np.ceil(need / (k * bar))); trim = reps * k * bar - need
    if trim >= 8 * bar: continue   # the start trim (the song's first bars, under the 0.6 s fade-in) stays under 8 bars
    for i in range(len(BL)):
        if BL[i] > L * 0.5 and BL[i] < L * 0.95 and i - k >= 1: cands.append((sim(i, i - k) + 0.004 * k - 0.02 * trim / bar, sim(i, i - k), k, i, reps, trim))
_, sc_, k, xi, reps, trim = max(cands); Xt, Yt = BL[xi], BL[xi - k]
XF = 0.25; nX, nY, nF = int(Xt * SR), int(Yt * SR), int(XF * SR); th = np.linspace(0, np.pi / 2, nF)[:, None]
xf = X0[nX - nF // 2:nX - nF // 2 + nF] * np.cos(th) + X0[nY - nF // 2:nY - nF // 2 + nF] * np.sin(th)
loopseg = np.concatenate([xf, X0[nY - nF // 2 + nF:nX - nF // 2]])   # from the crossfade at X (into Y) up to just before X again
# after the last repeat the song plays on from X to its end: the last loopseg ends just before X, so append X0 from X - nF/2 on
bed0 = np.concatenate([X0[:nX - nF // 2]] + [loopseg] * reps + [X0[nX - nF // 2:]])
s0 = int(round(trim * SR)); bed0 = bed0[s0:]
bed0 = bed0[:N] if len(bed0) >= N else np.concatenate([bed0, np.zeros((N - len(bed0), 2), np.float32)])
jumps = [round(Xt - trim + r * k * bar, 3) for r in range(reps)]
loop = dict(bpm=round(60 / beat, 2), bar_s=round(bar, 4), k_bars=k, repeats=reps, jump_from_song=round(Xt, 3), jump_to_song=round(Yt, 3), loop_sim=round(sc_, 3),
            start_trim_s=round(trim, 3), jumps_at_video=jumps, song_end_at_video=round(L - trim + reps * k * bar, 3), video_end=round(TOTAL, 3))
print("loop", json.dumps(loop))
# ---- (c) regions ----
TP_ = json.load(open(os.path.join(BUILD, "seg/tape.json"))); C = sorted(spec["clips"], key=lambda c: c["at"]); REG = [("opening", 0.0, OPEN)]
for p in TP_["pieces"]:
    a, b = OPEN + p["at"], min(OPEN + p["at"] + p["secs"], CLOSE)
    if p["kind"] != "part": REG.append(("%s %s" % (p["kind"], p["num"]), a, b)); continue
    cs = [c for c in C if p["at"] - 1e-3 <= c["at"] < p["at"] + p["secs"] - 1e-3]
    starts = [p["at"]] + [c["at"] for c in cs if c["at"] > p["at"] + 0.05]
    for i, s_ in enumerate(starts):
        e_ = starts[i + 1] if i + 1 < len(starts) else p["at"] + p["secs"]
        who = ([c for c in C if c["at"] <= s_ + 1e-3] or [C[0]])[-1]
        REG.append(("%s %s" % ("Q" if who.get("question") else "A", who["speaker"].split()[-1]), OPEN + s_, min(OPEN + e_, CLOSE)))
REG.append(("report card", CLOSE, ENDC_T)); T13 = None
NOSPEECH = ("opening", "card", "verdict", "ledger"); CARD_LUFS = float(os.environ.get("CARD_LUFS", "-24"))
gain = {r[1]: -16.0 for r in REG}
if os.environ.get("GAIN_INIT"):   # lf1e: start from an earlier mix's converged gains (nearest region start within 0.02 s), so the loop converges
    g0 = {float(k_): v_ for k_, v_ in json.load(open(os.environ["GAIN_INIT"]))["gains_db"].items()}
    for a_ in gain:
        n_ = min(g0, key=lambda k_: abs(k_ - a_))
        if abs(n_ - a_) < 0.02 and not any(r_[1] == a_ and r_[0].split()[0] in NOSPEECH for r_ in REG): gain[a_] = g0[n_]
ADJ = json.load(open(os.environ["GATE_D_ADJ"])) if os.environ.get("GATE_D_ADJ") else {}
def bps():
    pts = [(0.0, gain[REG[0][1]])]
    for n, a, b in REG: e = min(0.3, (b - a) / 4); pts += [(a + e, gain[a] + ADJ.get("%.2f" % a, 0.0)), (b - e, gain[a] + ADJ.get("%.2f" % a, 0.0))]
    last = gain[REG[-1][1]] + ADJ.get("%.2f" % REG[-1][1], 0.0); ENDUP = 6.0 if not any(n == "end slate" for n, a, b in REG) else 0.0   # lf3: no swell under the sign-off take
    return pts + [(ENDC_T + 0.4, last), (ENDC_T + 1.2, last + ENDUP), (TOTAL, last + ENDUP)]
def render_bed(p):
    gt = np.array([x[0] for x in p]); gd = np.array([x[1] for x in p]); G = 10 ** (np.interp(np.arange(N) / SR, gt, gd) / 20)
    out = bed0 * G[:, None]; fi = int(0.6 * SR); out[:fi] *= np.linspace(0, 1, fi)[:, None]; fo = int(0.3 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]; return out
CAP = float(os.environ.get("BED_CAP_DB", "-31")); ENDCAP = float(os.environ.get("END_CAP_DB", "-22"))
def capped(BW):
    # (d) caps, applied INSIDE the gain loop (lf1b's cap ran after the loop and pulled the bed 2-18 dB under its target: gates check-lf1b
    # items 20/31/37 measured 22-37 LU under); the loop now measures the bed that ships
    win = int(0.3 * SR); pw = np.convolve((BW ** 2).mean(1), np.ones(win) / win, "same"); envdb = 10 * np.log10(pw + 1e-12)
    gcap = np.minimum(1.0, 10 ** ((CAP - envdb) / 20)); t_ = np.arange(len(BW)) / SR; e_ = t_ > ENDC_T + 0.3
    gcap[e_] = np.minimum(1.0, 10 ** ((ENDCAP - envdb[e_]) / 20))
    for n_, a_, b_ in REG:
        if n_.split()[0] in NOSPEECH and n_ != "report": gcap[int(a_ * SR):int(b_ * SR)] = 1.0   # ktr: no body cap on the music-only cards
    sm = int(0.06 * SR); gcap = np.convolve(gcap, np.ones(sm) / sm, "same")
    return BW * gcap[:len(BW), None], float(20 * np.log10(gcap.min() + 1e-9))
def duck():
    w.write(D + "bed-raw.wav", SR, (np.clip(render_bed(bps()), -1, 1) * 32767).astype(np.int16))
    ff("-i", D + "bed-raw.wav", "-i", D + "speech.wav", "-filter_complex", "[0:a][1:a]sidechaincompress=threshold=0.015:ratio=10:attack=30:release=500:makeup=1,aresample=192000,alimiter=limit=0.45:level=0:attack=1:release=80,aresample=48000[b]", "-map", "[b]", "-c:a", "pcm_s16le", D + "bed-ducked.wav")
    BW, mg = capped(rd(D + "bed-ducked.wav")[:N])
    w.write(D + "bed.wav", SR, (np.clip(BW, -1, 1) * 32767).astype(np.int16)); return BW, mg
for it in range(16):
    BW, mg = duck(); res = []
    for n, a, b in REG:
        i0, i1 = int(a * SR), int(b * SR); sp, bd = CK.lufs(SPW[i0:i1].mean(1)), CK.lufs(BW[i0:i1].mean(1))
        if n.split()[0] in NOSPEECH:   # ktr: cards have no speech; the bed comes up to CARD_LUFS there (checked before the speech test, which skips them)
            bd_ = bd if np.isfinite(bd) else -70.0; res.append((n, round(a, 2), round(b, 2), None, round(bd_, 1), None)); gain[a] += min(12.0, CARD_LUFS - bd_); continue
        if not np.isfinite(sp) or not np.isfinite(bd): res.append((n, round(a, 2), round(b, 2), None, None, None)); continue
        res.append((n, round(a, 2), round(b, 2), round(sp, 1), round(bd, 1), round(sp - bd, 1))); gain[a] += (sp - bd) - 19.5
    bad = [r for r in res if (r[5] is not None and not 19.0 <= r[5] <= 20.0) or (r[5] is None and r[4] is not None and abs(r[4] - CARD_LUFS) > 0.6)]
    print("pass", it + 1, "regions", len(res), "cap min gain dB", round(mg, 1), "outside 19-20:", json.dumps(bad[:8]))
    if not bad: break
BW, mg = duck(); print("cap", CAP, "min gain dB", round(mg, 1))
def out(vol):
    ff("-i", D + "speech.wav", "-i", D + "bed.wav", "-filter_complex", f"[0:a][1:a]amix=inputs=2:normalize=0:duration=first,volume={vol}dB[a]", "-map", "[a]", "-c:a", "pcm_s16le", D + "mix.wav")
    ff("-i", D + "mix.wav", "-c:a", "aac", "-b:a", "160k", D + "mix.m4a")
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", D + "mix.m4a", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    t = r[r.rfind("Summary"):]; return float(t.split("I:")[1].split("LUFS")[0]), float(t.split("Peak:")[1].split("dBFS")[0])
vol = 0.0; I, TP = out(vol); vol = round(-14.5 - I, 2); I, TP = out(vol)
for _ in range(3):
    if TP <= -2.2: break
    vol -= TP + 2.3; I, TP = out(vol)
print("final", dict(vol_db=round(vol, 2), I=I, TP=TP, total=TOTAL))
json.dump(dict(loop=loop, takes=takes, regions=res, gains_db={"%.2f" % k_: v_ for k_, v_ in gain.items()}, adj=ADJ, final=dict(vol_db=vol, I=I, TP=TP), total=TOTAL, close=CLOSE, endcard=ENDC_T),
          open(D + "mix-lf1-report.json", "w"), indent=1)
print("wrote", D + "mix.wav", D + "mix.m4a")
