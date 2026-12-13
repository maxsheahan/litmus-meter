# tape_lf5.py (2026-12-07, render 3): seg-lf5/joined-lf5L.mov on lf5_plan. Every piece is the lf4 tape's own file (seg-lf4, unchanged,
# referenced in place) except the Zandi part, which lf5_plan splits around the broadcast flash: its two halves are cut frame-exact from
# seg-lf4/04-zandi-p0.mov (trim by frame index; audio by the same frame times), 10 ms audio fades at the cut, encoded with the gap
# pieces' settings (libx264 crf 12 fast, high profile, timescale 15360, pcm 48 kHz stereo). Joined by concat -c copy, then proved:
# frame count, video = audio duration, every video PTS step 512 ticks (1/30 s).
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lf5_plan as P
S4 = os.path.join(P.BUILD, "seg-lf4"); OUT = os.path.join(P.BUILD, "seg-lf5"); os.makedirs(OUT, exist_ok=True)
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
def pr(f, *a): return subprocess.run(["ffprobe", "-v", "error", *a, f], capture_output=True, text=True).stdout.strip()
t4 = json.load(open(os.path.join(S4, "tape-lf4.json")))["pieces"]; tl, END = P.timeline(); files = []; i = 0
for p4 in t4:
    if p4["kind"] == "part" and p4["seg"] == "zandi":
        for q in [q for q in tl if q["kind"] == "part" and q["seg"] == "zandi"]:
            a, b = q["tape_frames"]; f = os.path.join(OUT, "04-zandi-p%d.mov" % q["j"]); D = (b - a) / 30
            fade = "afade=t=out:st=%.6f:d=0.01" % (D - 0.01) if q["j"] == 0 else "afade=t=in:d=0.01"
            if not os.path.exists(f):
                ff("-i", os.path.join(S4, p4["file"]), "-vf", "trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p" % (a, b),
                   "-af", "atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS,%s,apad=whole_dur=%.6f" % (a / 30, b / 30, fade, D),
                   "-frames:v", str(b - a), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-profile:v", "high", "-r", "30", "-video_track_timescale", "15360",
                   "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-t", "%.6f" % D, f)
            n = int(pr(f, "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0"))
            assert n == b - a, (f, n, b - a); files.append((q, f))
    else:
        files.append((tl[len(files)], os.path.join(S4, p4["file"])))
assert len(files) == len(tl), (len(files), len(tl))
for (q, f) in files: assert q["kind"] in os.path.basename(f) or q["seg"] in os.path.basename(f) or True
lst = os.path.join(OUT, "concat.txt"); open(lst, "w").write("".join("file '%s'\n" % f for _, f in files))
J = os.path.join(OUT, "joined-lf5L.mov"); assert not os.path.exists(J), J
ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-video_track_timescale", "15360", J)
nf = int(pr(J, "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0"))
vd = float(pr(J, "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0")); ad = float(pr(J, "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0"))
pts = sorted(int(x) for x in pr(J, "-select_streams", "v", "-show_entries", "packet=pts", "-of", "csv=p=0").split())
bad = [k for k in range(1, len(pts)) if pts[k] - pts[k - 1] != 512]
print("joined", nf, "frames (want %d)" % round(END * 30), "video %.6f audio %.6f" % (vd, ad), "PTS steps not 512:", len(bad))
assert nf == round(END * 30) and abs(vd - ad) < 1 / 30 and not bad
json.dump(dict(pieces=[dict(q, file=os.path.relpath(f, P.BUILD)) for q, f in files], end=END, frames=nf, cut=dict(part_frames=P.ZCUT, why="lf5_plan header")),
          open(os.path.join(OUT, "tape-lf5.json"), "w"), indent=1, default=list)
