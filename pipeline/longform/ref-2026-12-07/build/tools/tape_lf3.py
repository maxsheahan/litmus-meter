# tape_lf3.py (2026-12-07, render-2 fix pass): seg-lf3/joined-lf3L.mov on lf3_plan's timeline (narration v2 card lengths + the ending).
# Parts: the same first-generation part files tape_lf1.py cut (seg-lf1/NN-*.mov, video stream-copied into the piece), with their audio
# taken sample-exact from the LEVELED lf1 tape (seg-lf1/joined-lf1L.wav at the part's lf1 tape time), so level_lf1's span gains carry over
# unchanged (cards are silent and leveling measures speech only). Gaps: gap color #F1EFF0 + silence at lf3 lengths, as tape_lf1.py.
# Then one concat encode as tape_lf1.py. Every piece's frame count and audio length is checked, and the joined frame count.
import subprocess, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf3_plan as P, lf1_plan as L1
S1 = os.path.join(P.BUILD, "seg-lf1"); OUT = os.path.join(P.BUILD, "seg-lf3"); os.makedirs(OUT, exist_ok=True)
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
def probe(f, what):
    if what == "frames": return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
t1 = json.load(open(os.path.join(S1, "tape-lf1.json")))["pieces"]; tl, END = P.timeline(); files = []
for i, q in enumerate(tl):
    f = os.path.join(OUT, "%02d-%s-%s.mov" % (i, q["seg"], q.get("role", "p%d" % q.get("j", 0)))); files.append(f)
    if q["kind"] == "gap":
        ff("-f", "lavfi", "-i", "color=c=0xF1EFF0:s=1920x1080:r=30:d=%.4f" % q["d"], "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
           "-frames:v", str(round(q["d"] * 30)), "-vf", "format=yuv420p", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (q["d"], q["d"]), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", f)
    else:
        p1 = t1[i]; assert p1["kind"] == "part" and p1["seg"] == q["seg"] and p1["frames"] == q["frames"], (p1, q)
        ff("-i", os.path.join(S1, p1["file"]), "-ss", "%.6f" % p1["t0"], "-t", "%.6f" % p1["d"], "-i", os.path.join(S1, "joined-lf1L.wav"),
           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (p1["d"], p1["d"]), "-c:a", "pcm_s16le", f)
    nf, ad = probe(f, "frames"), probe(f, "audio")
    assert nf == round(q["d"] * 30) and abs(ad - q["d"]) < 0.002, (f, nf, round(q["d"] * 30), ad, q["d"])
    print(os.path.basename(f), q["d"], flush=True)
lst = os.path.join(OUT, "concat.txt"); open(lst, "w").write("".join("file '%s'\n" % f for f in files))
J = os.path.join(OUT, "joined-lf3L.mov")
ff("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", J)
nf = probe(J, "frames"); assert nf == round(END * 30), (nf, END)
json.dump(dict(pieces=[dict(q, file=os.path.basename(f)) for q, f in zip(tl, files)], end=END, frames=nf, audio="parts from seg-lf1/joined-lf1L.wav (leveled)"), open(os.path.join(OUT, "tape-lf3.json"), "w"), indent=1)
print("joined", J, "frames", nf, "expected", round(END * 30))
