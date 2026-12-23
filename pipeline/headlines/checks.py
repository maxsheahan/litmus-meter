#!/usr/bin/env python3
"""Step 8 of the headlines video: mix the theme bed and the anchor's lines, then check the finished file. No model calls.

Usage: python3 checks.py <work-dir> [--bed <music.mp3>]
  reads silent.mp4, info.json, timeline.json, vo/, thumb.jpg, thumb-frame.png from the work dir
  frame scans (blank, sparse, frozen) cover only the video pieces render.mjs drew this run (render.json "pieces"); a
  reused piece reuses its stored scan (chunks/<piece>.mp4.scan-<key>.npz), and runs crossing piece edges count whole.
  Loudness, true peak, format, first word, tail and thumbnail-vs-opening stay whole-file.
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
import rubric  # noqa: E402  (length waiver: Max's quoted words for one cut)
MAX_SECS = 90.0
MOVED_PX, MOVED_MIN, FROZEN_TARGET, FROZEN_MAX = 16, 30, 2.4, 3.0  # a frame 'moves' when 30+ quarter-size pixels change by 16+ levels


def frames(video):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W)
    p.stdout.close(); p.wait()


def runs(flags, i0):
    """One stretch of per-frame flags (global frames i0..): its leading and trailing True counts and its longest run that
    touches neither edge (the first one, with its last frame), so stretches can be joined in order (merge_runs)."""
    n = len(flags)
    pre = next((k for k, v in enumerate(flags) if not v), n)
    if pre == n:
        return {"i0": i0, "n": n, "pre": n, "suf": n, "best": 0, "end": 0}
    suf = next(k for k, v in enumerate(reversed(flags)) if not v)
    best, end, run = 0, 0, 0
    for k in range(pre, n - suf):
        run = run + 1 if flags[k] else 0
        if run > best: best, end = run, i0 + k
    return {"i0": i0, "n": n, "pre": pre, "suf": suf, "best": best, "end": end}


def merge_runs(segs):
    """The longest True run over stretches in frame order, as the one-pass scan finds it: (length, its last frame); the
    first one wins a tie. A run may cross stretch (piece) edges."""
    longest, at, cur, last = 0, 0, 0, 0
    for s in segs:
        if not s["n"]: continue
        last = s["i0"] + s["n"] - 1
        if s["pre"] == s["n"]:
            cur += s["n"]; continue
        if cur + s["pre"] > longest: longest, at = cur + s["pre"], s["i0"] + s["pre"] - 1
        if s["best"] > longest: longest, at = s["best"], s["end"]
        cur = s["suf"]
    if cur > longest: longest, at = cur, last
    return longest, at


def scan_piece(frames_iter, bg, i0=0, fps=30):
    """The frame scans over one stretch of frames starting at global frame i0: blank frames, the thin (sparse) flags' runs,
    the still (frozen) flags' runs inside the stretch, the emptiest fill, and its first and last frames (the still flag of
    a piece's first frame needs the frame before it, which belongs to the previous piece)."""
    x0, x1, y0, y1 = BOX
    plate = bg[y0:y1, x0:x1].astype(np.int16)
    blanks, thin, still, worst, first, prev = [], [], [], 1.0, None, None
    for k, f in enumerate(frames_iter):
        i = i0 + k
        frac = float((np.abs(f[y0:y1, x0:x1].astype(np.int16) - plate) > DIFF).mean())
        if frac < BLANK_MIN and i / fps >= PICKUP: blanks.append(round(i / fps, 2))
        thin.append(i / fps >= DENSITY_FROM and frac < DENSITY_MIN)
        if i / fps >= DENSITY_FROM and frac < worst: worst = frac
        cur = f.astype(np.int16)
        if prev is None: first = f.copy()
        else: still.append(int((np.abs(cur - prev) > MOVED_PX).sum()) < MOVED_MIN)
        prev = cur
    n = len(thin)
    return {"i0": i0, "n": n, "blanks": blanks, "thin": runs(thin, i0), "still": runs(still, i0 + 1), "worst": worst,
            "first": first, "last": None if prev is None else prev.astype(np.uint8)}


def still_at(a, b):
    """The still flag of frame b after frame a (nothing moved)."""
    return int((np.abs(b.astype(np.int16) - a.astype(np.int16)) > MOVED_PX).sum()) < MOVED_MIN


def merge_pieces(pieces, fps=30):
    """Joins per-piece scans (in frame order) into scan()'s result: a sparse or frozen run crossing a piece edge counts
    whole, exactly as one pass over the file counts it."""
    blanks, worst, still_segs, prev_last = [], 1.0, [], None
    for p in pieces:
        blanks += p["blanks"]; worst = min(worst, p["worst"])
        if p["n"] and p["i0"] > 0:
            fl = prev_last is not None and still_at(prev_last, p["first"])
            still_segs.append({"i0": p["i0"], "n": 1, "pre": int(fl), "suf": int(fl), "best": 0, "end": 0})
        still_segs.append(p["still"])
        if p["n"]: prev_last = p["last"]
    longest, at = merge_runs(still_segs)
    thin, thin_at = merge_runs([p["thin"] for p in pieces])
    return blanks, longest / fps, round((at - longest) / fps, 2), thin / fps, round((thin_at - thin) / fps, 2), round(worst, 3)


def scan(video, bg, fps=30):
    return merge_pieces([scan_piece(frames(video), bg, 0, fps)], fps)


def scan_key(bg, fps):
    """Names a stored piece scan: the scan settings and the background plate (thresholds applied after the merge are not
    part of it)."""
    import hashlib
    h = hashlib.sha1(json.dumps([W, H, BOX, DIFF, BLANK_MIN, PICKUP, DENSITY_MIN, DENSITY_FROM, MOVED_PX, MOVED_MIN, fps]).encode())
    h.update(bg.tobytes())
    return h.hexdigest()[:12]


def save_scan(path, sc):
    meta = {k: v for k, v in sc.items() if k not in ("first", "last")}
    np.savez(path, meta=np.array(json.dumps(meta)), first=sc["first"], last=sc["last"])


def load_scan(path):
    with np.load(path) as z:
        sc = json.loads(str(z["meta"]))
        sc["first"], sc["last"] = z["first"], z["last"]
    return sc


def scan_by_piece(render, bg, fps=30):
    """The frame scans over the pieces render.mjs recorded: a piece drawn this run is scanned from its own file and the
    result stored beside it (keyed by the piece's hash, in its file name, and scan_key); a reused piece reuses its stored
    scan. Returns (scan() result, counts), or None when the pieces cannot stand in for silent.mp4 (then scan the file)."""
    pieces = render.get("pieces") or []
    if not pieces or any(not os.path.exists(p["file"]) for p in pieces): return None
    if [p["c0"] for p in pieces] != [0] + [p["c1"] for p in pieces[:-1]]: return None
    key, out, scanned, kept = scan_key(bg, fps), [], 0, 0
    for p in pieces:
        cache = f"{p['file']}.scan-{key}.npz"
        sc = None
        if not p.get("drawn") and os.path.exists(cache):
            try: sc = load_scan(cache); kept += 1
            except Exception: sc = None
        if sc is None:
            sc = scan_piece(frames(p["file"]), bg, p["c0"], fps); scanned += 1
            if sc["n"] != p["c1"] - p["c0"]: return None
            save_scan(cache, sc)
        out.append(sc)
    return merge_pieces(out, fps), {"pieces_scanned": scanned, "pieces_reused": kept}


def image_diff(a, b):
    def load(p):
        return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=1080:1920,format=rgb24", "-f", "rawvideo", "-"]), np.uint8)
    return float(np.abs(load(a).astype(np.int16) - load(b).astype(np.int16)).mean())


def polish_checks(work, tl, bed, J, res):
    """Max 2026-12-18 polish gates on the finished file (polish.py): dark facts card, one theme onset, the 1080x1440 TikTok cover (tiktok_cover.py check)."""
    out = polish.file_problems(J("final.mp4"), bed, J("thumb.jpg"), J("tiktok-cover.jpg"), facts_moment(tl), strip=any(it["kind"] == "band" for b in tl["beats"] if b["id"] == "facts" for it in b["items"]))
    res["polish"] = out
    return out


def facts_moment(tl):
    """A second when the facts card itself is on screen: the middle of the beat, or of its longest stretch no footage covers."""
    fs = tl["segs"].get("facts")
    if not fs: return None
    clips = sorted((it["tin"], it["tout"]) for b in tl["beats"] for it in b["items"] if it["kind"] == "clip" and it["tout"] > fs["vs"] and it["tin"] < fs["end"])
    if not clips: return (fs["vs"] + fs["end"]) / 2
    free, t = [], fs["vs"]
    for a, z in clips + [(fs["end"], fs["end"])]:
        free.append((a - t, (a + t) / 2)); t = max(t, z)
    return max(free)[1]


def beat_at(tl, t):
    """The beat on screen at t seconds, so a gate failure names what to fix (only that 5 s piece re-renders)."""
    best = None
    for b in tl.get("beats", []):
        ts = [it["tin"] for it in b.get("items", []) if "tin" in it]
        if ts and min(ts) <= t + 0.05: best = b.get("id")
    return best or "opening"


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
    # frame scans: only the pieces drawn this run are scanned; reused pieces keep their stored scans (render.json pieces)
    by = None
    if os.path.exists(J("render.json")):
        rj = json.load(open(J("render.json")))
        by = scan_by_piece(rj, bg, rj.get("fps", 30))
    if by:
        (blanks, frozen, frozen_at, thin, thin_at, thin_worst), res["frame_scan"] = by
    else:
        blanks, frozen, frozen_at, thin, thin_at, thin_worst = scan(J("silent.mp4"), bg)
        res["frame_scan"] = "whole file"
    so_at = (tl.get("signoff") or {}).get("start")
    if thin > DENSITY_MAX_SECS and so_at is not None and thin_at >= so_at - 0.05:
        # Max 12-20: the end screen is the fixed LITMUS card with no box behind it on any ground (teal reads under 18%);
        # it is exempt, and everything before it is scanned again on its own so no other sparse run hides behind it
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            cut = os.path.join(td, "pre.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", J("silent.mp4"), "-t", f"{so_at:.3f}", "-an", cut], check=True)
            _, _, _, thin, thin_at, _ = scan(cut, bg)
        res["sparse_signoff_exempt"] = True
    res.update(sparse_longest=round(thin, 2), sparse_at=thin_at, fill_min=thin_worst)
    if thin > DENSITY_MAX_SECS: fails.append(f"sparse screen: under {DENSITY_MIN:.0%} of the safe box drawn for {thin:.1f} s from {thin_at} s, beat {beat_at(tl, thin_at)} (limit {DENSITY_MAX_SECS}); add a graphic, a bigger quote or a payoff card")
    # TikTok format: 1080x1920 (9:16) and under the length limit
    pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", J("final.mp4")]))
    res["format"] = f"{pr['streams'][0]['width']}x{pr['streams'][0]['height']}"
    if res["format"] != "1080x1920": fails.append(f"final.mp4 is {res['format']}, TikTok needs 1080x1920 (9:16)")
    if float(pr["format"]["duration"]) > MAX_SECS and not rubric.length_waived(tl, float(pr["format"]["duration"])): fails.append(f"final.mp4 runs {float(pr['format']['duration']):.1f} s, over {MAX_SECS:.0f} s")
    res.update(blank_frames=blanks[:20], blank_count=len(blanks), longest_frozen=round(frozen, 2), frozen_at=frozen_at)
    if blanks: fails.append(f"{len(blanks)} blank frames (under {BLANK_MIN:.0%} of the safe box drawn), first at {blanks[0]} s, beat {beat_at(tl, blanks[0])}; fix that beat and re-run with --from 7 (only its 5 s piece re-renders)")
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
