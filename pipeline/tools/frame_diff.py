# frame_diff.py (litmus-video short-audit, 0.1.12): decode two renders at 10 fps, 270x480 gray, and list every stretch where they
# differ (|diff| > 24 on the quarter-size frame), with the changed box in 1080x1920 pixels. A re-render audit uses it to prove the new
# render changes only the fixes (countdown v17 -> v18, 2026-12-07: four stretches, all intended). Usage: frame_diff.py A.mp4 B.mp4 out.json
import subprocess, sys, numpy as np, json
a, b, out = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, TH = 270, 480, 10, 24
def pipe(p): return subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
pa, pb = pipe(a), pipe(b); n = W * H; rows = []; i = 0
while True:
    fa, fb = pa.stdout.read(n), pb.stdout.read(n)
    if len(fa) < n or len(fb) < n: break
    d = np.abs(np.frombuffer(fa, np.uint8).astype(int) - np.frombuffer(fb, np.uint8).astype(int)).reshape(H, W) > TH
    if d.any():
        ys, xs = np.where(d); rows.append(dict(t=round(i / FPS, 1), px=int(d.sum()), box=[int(xs.min()) * 4, int(ys.min()) * 4, int(xs.max()) * 4 + 3, int(ys.max()) * 4 + 3]))
    i += 1
runs = []
for r in rows:
    if runs and abs(r["t"] - runs[-1]["t1"]) <= 0.15:
        R = runs[-1]; R["t1"] = r["t"]; R["box"] = [min(R["box"][0], r["box"][0]), min(R["box"][1], r["box"][1]), max(R["box"][2], r["box"][2]), max(R["box"][3], r["box"][3])]; R["frames"] += 1
    else: runs.append(dict(t0=r["t"], t1=r["t"], box=r["box"], frames=1))
json.dump(dict(a=a, b=b, frames_compared=i, threshold=TH, scale=f"{W}x{H} gray, {FPS} fps", runs=runs), open(out, "w"), indent=1)
print(f"{i} frames compared at {FPS} fps; {len(rows)} differ; {len(runs)} stretches")
for R in runs: print(f"  {R['t0']:6.1f} to {R['t1']:6.1f} s  box x {R['box'][0]}-{R['box'][2]}, y {R['box'][1]}-{R['box'][3]}  ({R['frames']} frames)")
