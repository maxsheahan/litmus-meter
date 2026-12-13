# tape_lf1.py (2026-12-07, weekly long-form v1): the joined tape (spec.voice.file/video) from lf1_plan.timeline().
# Parts: frame-exact from the original sources at BRIEF-v1 item 4's source seconds, 1920x1080 30 fps CFR (720p scaled up, aspect kept;
# the 29.97 fps Vimeo resampled to 30 by fps=30 as the Short did), 48 kHz stereo, afade in/out (40 ms; No. 2's out 80 ms, BRIEF item 4).
# Cards: paper frames in the template's gap color (#F1EFF0, template --gap) with silence, one per number card and verdict slate.
# Writes build/seg-lf1/joined-lf1.mov (video + pcm audio, unleveled) and joined-lf1.wav. Leveling is a separate step (level_lf1.py).
import subprocess, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf1_plan as P
OUT = os.path.join(P.BUILD, "seg-lf1"); os.makedirs(OUT, exist_ok=True)
V = "fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p"
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
tl, END = P.timeline(); files = []
for i, p in enumerate(tl):
    f = os.path.join(OUT, "%02d-%s-%s.mov" % (i, p["seg"], p.get("role", "p%d" % p.get("j", 0)))); files.append(f)
    if os.path.exists(f): continue
    if p["kind"] == "gap":
        ff("-f", "lavfi", "-i", "color=c=0xF1EFF0:s=1920x1080:r=30:d=%.4f" % p["d"], "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
           "-frames:v", str(round(p["d"] * 30)), "-vf", "format=yuv420p", "-af", "atrim=end=%.6f,apad=whole_dur=%.6f" % (p["d"], p["d"]), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", f)
    else:
        D = p["frames"] / 30; a = p["file_in"]; fi, fo = p["fin_j"], p["fout"]
        ff("-i", os.path.join(P.ROOT, p["src"]), "-filter_complex",
           f"[0:v]trim=start={a:.4f},setpts=PTS-STARTPTS,{V},trim=end_frame={p['frames']}[v];"
           f"[0:a]atrim=start={a:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,atrim=end={D:.6f},apad=whole_dur={D:.6f},"
           f"afade=t=in:d={fi},afade=t=out:st={D - fo:.6f}:d={fo}[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", f)
    print(os.path.basename(f), p["d"], flush=True)
# check every piece's frame count and audio length before joining
for f, p in zip(files, tl):
    nf = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
    ad = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
    want = round(p["d"] * 30)
    assert nf == want and abs(ad - p["d"]) < 0.002, (f, nf, want, ad, p["d"])
lst = os.path.join(OUT, "concat.txt"); open(lst, "w").write("".join("file '%s'\n" % f for f in files))
J = os.path.join(OUT, "joined-lf1.mov")
ff("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", J)
ff("-i", J, "-vn", "-c:a", "pcm_s16le", os.path.join(OUT, "joined-lf1.wav"))
nf = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", J], capture_output=True, text=True).stdout.strip()
json.dump(dict(pieces=[dict(p, file=os.path.basename(f)) for p, f in zip(tl, files)], end=END, frames=int(nf)), open(os.path.join(OUT, "tape-lf1.json"), "w"), indent=1)
print("joined", J, "frames", nf, "expected", round(END * 30))
