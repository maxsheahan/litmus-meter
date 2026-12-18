#!/usr/bin/env python3
"""Step 8 of the headlines video: mix the theme bed and the anchor's lines, then check the finished file. No model calls.

Usage: python3 checks.py <work-dir> [--bed <music.mp3>]
  reads silent.mp4, info.json, timeline.json, vo/, thumb.jpg, thumb-frame.png from the work dir
  writes final.mp4 (story_mix.py: bed from file 0, voice on the grid, -14.6 LUFS) and checks.json
Fails (exit 1) on:
  - a blank frame: under 0.4% of the safe box differs from the background plate (a gap between graphics); the music's
    pickup before the first downbeat (0.465 s), where only the LITMUS mark shows, is not counted
  - a sparse screen: under 18% of the safe box drawn for over 1.0 s (after the title hold)
  - not 1080x1920, or over 90 s
  - a frozen stretch over 3.0 s (target 2.4 s: something moves at least every 2.4 s)
  - the first voice word before 1.32 s (two beats of music first), the tail outside 1.0-2.5 s, loudness outside
    -14..-15 LUFS / -1.5 dBTP (all three enforced by story_mix.py)
  - no voiced sign-off, or a sign-off that does not end before the file does
  - the video's opening frame not matching the thumbnail that uploads (mean difference over 3 levels)
  - from 2026-12-18 (polish.py): a facts screen that is not the dark card, a second theme onset, a TikTok cover whose 3:4 centre is not the thumbnail
"""
import json, os, subprocess, sys

import numpy as np

import polish

HERE = os.path.dirname(os.path.abspath(__file__))
BED = os.path.join(HERE, "..", "music", "litmus-reading-take3-straight-bd9a4700.mp3")
W, H = 270, 480  # frames are checked at quarter size
BOX = (60 // 4, 860 // 4, 270 // 4, 1500 // 4)
DIFF, BLANK_MIN, PICKUP = 40, 0.004, 0.465 + 0.1  # first downbeat + the title's slam-in
# a sparse screen: less than 18% of the safe box drawn for over 1.0 s (Max 2026-12-17; G20 v4 never drops under 21%, the
# first veto cut sat at 13-17% for 6 s). The title hold is exempt, it is the thumbnail.
DENSITY_MIN, DENSITY_MAX_SECS, DENSITY_FROM = 0.18, 1.0, 2.0
MAX_SECS = 90.0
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
    thin, thin_run, thin_at, thin_worst = 0, 0, 0, 1.0
    for i, f in enumerate(frames(video)):
        box = f[y0:y1, x0:x1]
        frac = float((np.abs(box.astype(np.int16) - plate) > DIFF).mean())
        if frac < BLANK_MIN and i / fps >= PICKUP: blanks.append(round(i / fps, 2))
        if i / fps >= DENSITY_FROM:
            thin_run = thin_run + 1 if frac < DENSITY_MIN else 0
            if thin_run > thin: thin, thin_at = thin_run, i
            if frac < thin_worst: thin_worst = frac
        if prev is not None:
            moved = int((np.abs(f.astype(np.int16) - prev) > MOVED_PX).sum())
            run = run + 1 if moved < MOVED_MIN else 0
            if run > longest: longest, at = run, i
        prev = f.astype(np.int16)
    return blanks, longest / fps, round((at - longest) / fps, 2), thin / fps, round((thin_at - thin) / fps, 2), round(thin_worst, 3)


def image_diff(a, b):
    def load(p):
        return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=1080:1920,format=rgb24", "-f", "rawvideo", "-"]), np.uint8)
    return float(np.abs(load(a).astype(np.int16) - load(b).astype(np.int16)).mean())


def raw(args, *post):
    return subprocess.check_output(["ffmpeg", "-v", "error", *args, *post, "-"])


def polish_checks(work, tl, bed, J, res):
    """Max 2026-12-18 polish gates on the finished file (polish.py): dark facts card, one theme onset, TikTok cover inside the 3:4."""
    out = []
    fs = tl["segs"].get("facts")
    if fs:
        t = (fs["vs"] + fs["end"]) / 2
        fr = np.frombuffer(raw(["-ss", f"{t:.2f}", "-i", J("final.mp4"), "-frames:v", "1", "-vf", "scale=270:480,format=rgb24", "-f", "rawvideo"]), np.uint8).reshape(480, 270, 3)
        out += polish.facts_card_problems(fr)
    SR = 8000
    audio = lambda *a: np.frombuffer(raw([*a, "-ac", "1", "-ar", str(SR), "-f", "f32le"]), np.float32)
    mix = audio("-i", J("final.mp4"))
    out += polish.music_problems(audio("-t", f"{len(mix) / SR:.2f}", "-i", bed), mix, SR)
    cov = J("thumb-tiktok-cover.jpg")
    if not os.path.exists(cov): out.append("no thumb-tiktok-cover.jpg: thumb_card.mjs writes it next to thumb.jpg (TikTok keeps only the 3:4 centre)")
    else:
        im = lambda p, sz: np.frombuffer(raw(["-i", p, "-vf", f"scale={sz},format=rgb24", "-f", "rawvideo"]), np.uint8)
        out += polish.cover_problems(im(cov, "1080:1920").reshape(1920, 1080, 3), im(J("thumb.jpg"), "810:1440").reshape(1440, 810, 3))
    res["polish"] = out
    return out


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
    blanks, frozen, frozen_at, thin, thin_at, thin_worst = scan(J("silent.mp4"), bg)
    res.update(sparse_longest=round(thin, 2), sparse_at=thin_at, fill_min=thin_worst)
    if thin > DENSITY_MAX_SECS: fails.append(f"sparse screen: under {DENSITY_MIN:.0%} of the safe box drawn for {thin:.1f} s from {thin_at} s (limit {DENSITY_MAX_SECS}); add a graphic, a bigger quote or a payoff card")
    # TikTok format: 1080x1920 (9:16) and under the length limit
    pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", J("final.mp4")]))
    res["format"] = f"{pr['streams'][0]['width']}x{pr['streams'][0]['height']}"
    if res["format"] != "1080x1920": fails.append(f"final.mp4 is {res['format']}, TikTok needs 1080x1920 (9:16)")
    if float(pr["format"]["duration"]) > MAX_SECS: fails.append(f"final.mp4 runs {float(pr['format']['duration']):.1f} s, over {MAX_SECS:.0f} s")
    res.update(blank_frames=blanks[:20], blank_count=len(blanks), longest_frozen=round(frozen, 2), frozen_at=frozen_at)
    if blanks: fails.append(f"{len(blanks)} blank frames (under {BLANK_MIN:.0%} of the safe box drawn), first at {blanks[0]} s")
    if frozen > FROZEN_MAX: fails.append(f"nothing moves for {frozen:.2f} s from {frozen_at} s (limit {FROZEN_MAX})")
    elif frozen > FROZEN_TARGET: res["warning"] = f"frozen {frozen:.2f} s from {frozen_at} s (target {FROZEN_TARGET})"
    d = image_diff(J("thumb.jpg"), J("thumb-frame.png"))
    res["thumb_vs_opening"] = round(d, 2)
    if d > 3: fails.append(f"the opening frame differs from the thumbnail by {d:.1f} levels on average (limit 3)")
    if tl.get("polish_required"):
        fails += polish_checks(work, tl, bed, J, res)
    res["fails"] = fails
    json.dump(res, open(J("checks.json"), "w"), indent=1)
    print(json.dumps(res))
    if fails:
        print("checks: FAIL\n  " + "\n  ".join(fails)); sys.exit(1)
    print("checks: PASS")


if __name__ == "__main__":
    main()
