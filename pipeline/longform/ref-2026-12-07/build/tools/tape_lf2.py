# tape_lf2.py (2026-12-07, render-2 fix pass): seg-lf1/joined-lf2L.mov = the leveled lf1 tape (joined-lf1L.mov, unchanged) plus the lf2
# ending gaps (lf2_plan: ledger, bonus card, bonus placeholder) as one piece of gap-color frames (#F1EFF0, template --gap) with silence,
# made the way tape_lf1.py makes card gaps. Gaps are silent, so leveling the joined file again would change nothing. Frame count checked.
import subprocess, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf2_plan as P
OUT = os.path.join(P.BUILD, "seg-lf1")
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
tl, END = P.timeline(); g = [p for p in tl if p["seg"] in ("ledger", "bonus", "bonusP")]
t0 = g[0]["t0"]; d = round((END - t0) * 30) / 30
src = os.path.join(OUT, "joined-lf1L.mov")
nf0 = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
assert nf0 == round(t0 * 30), (nf0, t0)
gap = os.path.join(OUT, "lf2-ending-gap.mov")
ff("-f", "lavfi", "-i", "color=c=0xF1EFF0:s=1920x1080:r=30:d=%.4f" % d, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-frames:v", str(round(d * 30)),
   "-vf", "format=yuv420p", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (d, d), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", gap)
J = os.path.join(OUT, "joined-lf2L.mov")
assert not os.path.exists(J), "exists: " + J
ff("-i", src, "-i", gap, "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
   "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", J)
nf = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", J], capture_output=True, text=True).stdout)
assert nf == round(END * 30), (nf, END)
json.dump(dict(base="joined-lf1L.mov", base_frames=nf0, gap_s=d, frames=nf, end=END, pieces=g), open(os.path.join(OUT, "tape-lf2.json"), "w"), indent=1)
print("joined", J, "frames", nf, "end", END)
