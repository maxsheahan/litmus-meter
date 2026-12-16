#!/usr/bin/env python3
"""Step 8 of the headlines video: mix the theme bed and the anchor's lines, then check the finished file. No model calls.

Usage: python3 checks.py <work-dir> [--bed <music.mp3>]
  reads silent.mp4, info.json, timeline.json, vo/, thumb.jpg, thumb-frame.png from the work dir
  writes final.mp4 (story_mix.py: bed from file 0, voice on the grid, -14.6 LUFS) and checks.json
Fails (exit 1) on:
  - a blank frame: under 0.4% of the safe box differs from the background plate (a gap between graphics); the music's
    pickup before the first downbeat (0.465 s), where only the LITMUS mark shows, is not counted
  - a frozen stretch over 3.0 s (target 2.4 s: something moves at least every 2.4 s)
  - the first voice word before 1.32 s (two beats of music first), the tail outside 1.0-2.5 s, loudness outside
    -14..-15 LUFS / -1.5 dBTP (all three enforced by story_mix.py)
  - no voiced sign-off, or a sign-off that does not end before the file does
  - the video's opening frame not matching the thumbnail that uploads (mean difference over 3 levels)
"""
import json, os, subprocess, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BED = os.path.join(HERE, "..", "music", "litmus-reading-take3-straight-bd9a4700.mp3")
W, H = 270, 480  # frames are checked at quarter size
BOX = (60 // 4, 860 // 4, 270 // 4, 1500 // 4)
DIFF, BLANK_MIN, PICKUP = 40, 0.004, 0.465 + 0.1  # first downbeat + the title's slam-in
MOVED_PX, MOVED_MIN, FROZEN_TARGET, FROZEN_MAX = 16, 30, 2.4, 3.0  # a frame 'moves' when 30+ quarter-size pixels change by 16+ levels


def frames(video):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W)
    p.wait()


def scan(video, bg, fps=30):
    x0, x1, y0, y1 = BOX
    plate = bg[y0:y1, x0:x1].astype(np.int16)
    blanks, runs, prev, run, longest, at = [], [], None, 0, 0, 0
    for i, f in enumerate(frames(video)):
        box = f[y0:y1, x0:x1]
        frac = float((np.abs(box.astype(np.int16) - plate) > DIFF).mean())
        if frac < BLANK_MIN and i / fps >= PICKUP: blanks.append(round(i / fps, 2))
        if prev is not None:
            moved = int((np.abs(f.astype(np.int16) - prev) > MOVED_PX).sum())
            run = run + 1 if moved < MOVED_MIN else 0
            if run > longest: longest, at = run, i
        prev = f.astype(np.int16)
    return blanks, longest / fps, round((at - longest) / fps, 2)


def image_diff(a, b):
    def load(p):
        return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=1080:1920,format=rgb24", "-f", "rawvideo", "-"]), np.uint8)
    return float(np.abs(load(a).astype(np.int16) - load(b).astype(np.int16)).mean())


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    work = sys.argv[1]
    bed = sys.argv[sys.argv.index("--bed") + 1] if "--bed" in sys.argv else BED
    J = lambda *p: os.path.join(work, *p)
    fails, res = [], {}
    tl = json.load(open(J("timeline.json")))
    # mix (story_mix enforces first word >= 1.32 s, the 1.0-2.5 s tail and loudness)
    r = subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "story_mix.py"), J("silent.mp4"), J("info.json"), J("vo"), bed, J("final.mp4")],
                       capture_output=True, text=True)
    if r.returncode:
        fails.append("mix: " + (r.stderr.strip() or r.stdout.strip()).splitlines()[-1])
    else:
        res["mix"] = json.loads(r.stdout.strip().splitlines()[-1])
        segs = [v["seg"] for v in res["mix"]["vo"]]
        if "signoff" not in segs:
            fails.append("no voiced sign-off in the mix (Max 2026-12-16: the narrator always ends on it)")
        else:
            so = [v for v in res["mix"]["vo"] if v["seg"] == "signoff"][0]
            if so["at"] + so["secs"] > tl["total"] - 1.0 + 1e-3:
                fails.append("the sign-off runs into the last second")
    bg = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", J("layers", "bg.png"), "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"]), np.uint8).reshape(H, W)
    blanks, frozen, frozen_at = scan(J("silent.mp4"), bg)
    res.update(blank_frames=blanks[:20], blank_count=len(blanks), longest_frozen=round(frozen, 2), frozen_at=frozen_at)
    if blanks: fails.append(f"{len(blanks)} blank frames (under {BLANK_MIN:.0%} of the safe box drawn), first at {blanks[0]} s")
    if frozen > FROZEN_MAX: fails.append(f"nothing moves for {frozen:.2f} s from {frozen_at} s (limit {FROZEN_MAX})")
    elif frozen > FROZEN_TARGET: res["warning"] = f"frozen {frozen:.2f} s from {frozen_at} s (target {FROZEN_TARGET})"
    d = image_diff(J("thumb.jpg"), J("thumb-frame.png"))
    res["thumb_vs_opening"] = round(d, 2)
    if d > 3: fails.append(f"the opening frame differs from the thumbnail by {d:.1f} levels on average (limit 3)")
    res["fails"] = fails
    json.dump(res, open(J("checks.json"), "w"), indent=1)
    print(json.dumps(res))
    if fails:
        print("checks: FAIL\n  " + "\n  ".join(fails)); sys.exit(1)
    print("checks: PASS")


if __name__ == "__main__":
    main()
