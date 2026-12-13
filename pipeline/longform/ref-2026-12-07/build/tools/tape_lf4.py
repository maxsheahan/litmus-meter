# tape_lf4.py (2026-12-07, render 2): seg-lf4/joined-lf4L.mov on lf4_plan. As tape_lf3.py (lf1 part video copied, audio from the LEVELED
# lf1 tape, gaps #F1EFF0 + silence at lf4 lengths), plus the Mullin part: cut from the DHS window with tape_lf1.py's own filter (V, 40 ms
# fades), then leveled as level_lf1.py does: each span (reporter question, Mullin answer) one gain to lf1's target -23.55 LUFS
# (seg-lf1/level-lf1.json), 40 ms ramp at the boundary (file 189.50 s, between "immigrants / any of them" and "Yes", EXCHANGE.md +/- 0.3 s).
import subprocess, os, json, sys, numpy as np, scipy.io.wavfile as w
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf4_plan as P
S1 = os.path.join(P.BUILD, "seg-lf1"); OUT = os.path.join(P.BUILD, "seg-lf4"); os.makedirs(OUT, exist_ok=True)
V = "fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p"   # tape_lf1.py line 9
TARGET = json.load(open(os.path.join(S1, "level-lf1.json")))["target"]
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
def probe(f, what):
    if what == "frames": return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
def lufs(f, a, b):
    r = subprocess.run(["ffmpeg", "-nostdin", "-ss", str(a), "-t", str(b - a), "-i", f, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r[r.rfind("Summary"):].split("I:")[1].split("LUFS")[0])
t1 = json.load(open(os.path.join(S1, "tape-lf1.json")))["pieces"]; tl, END = P.timeline(); files = []; rep = {}
for i, q in enumerate(tl):
    f = os.path.join(OUT, "%02d-%s-%s.mov" % (i, q["seg"], q.get("role", "p%d" % q.get("j", 0)))); files.append(f)
    if os.path.exists(f) and "--reuse" in sys.argv and q["seg"] != "mullin":
        try:
            if probe(f, "frames") == round(q["d"] * 30) and abs(probe(f, "audio") - q["d"]) < 0.002: print("reuse", os.path.basename(f), flush=True); continue
        except Exception: pass
    if q["kind"] == "gap":
        ff("-f", "lavfi", "-i", "color=c=0xF1EFF0:s=1920x1080:r=30:d=%.4f" % q["d"], "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
           "-frames:v", str(round(q["d"] * 30)), "-vf", "format=yuv420p", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (q["d"], q["d"]), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-profile:v", "high", "-video_track_timescale", "15360", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", f)
    elif q["seg"] != "mullin":
        p1 = t1[i]; assert p1["kind"] == "part" and p1["seg"] == q["seg"] and p1["frames"] == q["frames"], (p1, q)
        ff("-i", os.path.join(S1, p1["file"]), "-ss", "%.6f" % p1["t0"], "-t", "%.6f" % p1["d"], "-i", os.path.join(S1, "joined-lf1L.wav"),
           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-video_track_timescale", "15360", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (p1["d"], p1["d"]), "-c:a", "pcm_s16le", f)
    else:
        D = q["frames"] / 30; a = q["file_in"]; fi, fo = q["fin_j"], q["fout"]; raw = f[:-4] + "-raw.mov"
        ff("-i", os.path.join(P.ROOT, q["src"]), "-filter_complex",
           f"[0:v]trim=start={a:.4f},setpts=PTS-STARTPTS,{V},trim=end_frame={q['frames']}[v];"
           f"[0:a]atrim=start={a:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,atrim=end={D:.6f},apad=whole_dur={D:.6f},"
           f"afade=t=in:d={fi},afade=t=out:st={D - fo:.6f}:d={fo}[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-profile:v", "high", "-video_track_timescale", "15360", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", raw)
        cut = 2469.50 - q["src_in"]; spans = [("Q", "Reporter", 0.0, cut), ("A", "Markwayne Mullin", cut, D)]
        before = [lufs(raw, x, y) for _, _, x, y in spans]
        tmp = f[:-4] + ".wav"; ff("-i", raw, "-vn", "-c:a", "pcm_s16le", tmp); sr, x = w.read(tmp); x = x.astype(np.float64); n = len(x)
        g = np.zeros(n)
        for (k, sp, s0, s1), L in zip(spans, before): g[int(s0 * sr):min(n, int(s1 * sr))] = TARGET - L
        i0 = int(cut * sr); k2 = int(0.02 * sr); g[i0 - k2:i0 + k2] = np.linspace(g[i0 - k2 - 1], g[i0 + k2], 2 * k2)
        w.write(tmp, sr, np.clip(x * (10 ** (g / 20))[:, None], -32768, 32767).astype(np.int16))
        ff("-i", raw, "-i", tmp, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-video_track_timescale", "15360", "-c:a", "pcm_s16le", f)
        after = [lufs(f, x_, y_) for _, _, x_, y_ in spans]
        rep = dict(target=TARGET, spans=[dict(kind=k, speaker=sp, at=round(s0, 3), to=round(s1, 3), before=b0, gain=round(TARGET - b0, 1), after=a0) for (k, sp, s0, s1), b0, a0 in zip(spans, before, after)])
        print(rep, flush=True)
    nf, ad = probe(f, "frames"), probe(f, "audio")
    assert nf == round(q["d"] * 30) and abs(ad - q["d"]) < 0.002, (f, nf, round(q["d"] * 30), ad, q["d"])
    print(os.path.basename(f), q["d"], flush=True)
lst = os.path.join(OUT, "concat.txt"); open(lst, "w").write("".join("file '%s'\n" % f for f in files))
J = os.path.join(OUT, "joined-lf4L.mov")
ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", J)   # lead 2026-12-07 18:2x: no whole-tape x264 pass; pieces share codec params, join by stream copy
nf = probe(J, "frames"); assert nf == round(END * 30), (nf, END)
json.dump(dict(pieces=[dict(q, file=os.path.basename(f)) for q, f in zip(tl, files)], end=END, frames=nf, mullin_level=rep, audio="parts from seg-lf1/joined-lf1L.wav (leveled); mullin leveled here"), open(os.path.join(OUT, "tape-lf4.json"), "w"), indent=1)
print("joined", J, "frames", nf, "expected", round(END * 30))
