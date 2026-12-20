#!/usr/bin/env python3
"""Cold open for interview Shorts (Max 2026-12-19 5:31 PM: "It's good. It needs a cold open, though."; Massie lesson 27).

Every interview Short (did-they-answer, friendly, pivot) opens on 3 to 5 s of the SOURCE footage before the theme: the hottest whole line
of the exchange, the host's question by default. Same idea as the Deep Dive's cold open (deep-dive-video.md step 2).

Usage: interview_cold_open.py check <cold-open.json> <dash-spec.json|spec-v1.json> [--secs-file cold.mp4]
cold-open.json = {"start": <seconds into the cut>, "secs": 3..5, "label": "<the line, word for word>"}.
  interview_cold_open.py join-check <joined.mp4> <gated-final.mp4> <cold secs>   after the join and thumb_open: body frames match the gated final
  interview_cold_open.py cut <clip.mp4> <cold.mp4> --turn <t0> <t1>   word-time estimates in, measured-gap cut out (writes cold.json beside it)
Lesson 28 (Max 12-19 5:39 PM): the cold open is plain source footage ("we just need the film": blur-fill 9:16, no dashboard, no meter), cut in the
measured silences around the turn (under -40 dB), on whole frames, in one filter graph; the whole Short stays at or under 105 s. After the join re-run
thumb_open and check frames after the cold open against the gated final. Also check the body's turn labels at that boundary for the same drift.
GATE (exit 1): "plain" not true; secs outside 3-5; label not word for word in the spec's caption text; the label is not a whole sentence (must end . ? or !);
start+secs beyond the cut. check_spotlight.py S10 then measures the finished file (item() below)."""
import json, os, re, subprocess, sys

GAP_DB = -40.0     # an energy gap: 5 ms RMS under -40 dB (rms.py), the same measure the clip's in/out points use
MAX_TOTAL = 105.0  # the whole Short stays at or under this (Max 12-19 5:39 PM)
SR = 48000


def energy_db(samples, sr=SR, win_s=0.005):
    """5 ms RMS in dB per window: [(t_start, db)]."""
    import numpy as np
    w = int(sr * win_s)
    n = len(samples) // w
    return [(i * w / sr, float(20 * np.log10(np.sqrt(np.mean(samples[i * w:(i + 1) * w] ** 2)) + 1e-9))) for i in range(n)]


def snap_to_gap(db, t, lo, hi, thresh=GAP_DB):
    """Massie lesson 28: word times ran ~0.45 s off, so the cold open began on the tail of the previous word. Move t to the CENTRE of the nearest
    run of quiet windows (under thresh) inside [lo, hi]; None if there is no gap there (the caller refuses rather than guessing)."""
    runs, cur = [], []
    for ts, d in db:
        if lo <= ts <= hi and d < thresh:
            cur.append(ts)
        elif cur:
            runs.append((cur[0], cur[-1] + 0.005)); cur = []
    if cur:
        runs.append((cur[0], cur[-1] + 0.005))
    runs = [r for r in runs if r[1] - r[0] >= 0.04]       # a gap of at least 40 ms, not one quiet window
    if not runs:
        return None
    a, b = min(runs, key=lambda r: abs((r[0] + r[1]) / 2 - t))
    return round((a + b) / 2, 3)


def frame_round(t, fps=30):
    return round(round(t * fps) / fps, 3)


def snap_turn(db, t0, t1, reach=1.0):
    """(in, out) of a cold open, each snapped to the nearest measured gap within `reach` s of the word-time estimate, on whole frames."""
    a = snap_to_gap(db, t0, t0 - reach, t0 + reach)
    b = snap_to_gap(db, t1, t1 - reach, t1 + reach)
    if a is None or b is None:
        raise ValueError("no audio gap (under %d dB for 40 ms) within %.1f s of the %s: re-pick the line, never cut on word times" % (GAP_DB, reach, "in-point" if a is None else "out-point"))
    return frame_round(a), frame_round(b)


def cut(clip, t0, t1, out, w=1080, h=1920):
    """Plain source footage, blur-fill 9:16 (no dashboard, no meter), cut in ONE filter graph on whole frames: ffmpeg input-seek (-ss before -i)
    gave a full-scale click at the join, so the seek is a filter (trim/atrim) and the audio is faded 5 ms at both ends."""
    import subprocess
    d = t1 - t0
    fg = (f"[0:v]trim={t0}:{t1},setpts=PTS-STARTPTS,split=2[a][b];"
          f"[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=30:5[bg];"
          f"[b]scale={w}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=30,format=yuv420p[v];"
          f"[0:a]atrim={t0}:{t1},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={d - 0.005:.3f}:d=0.005,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-filter_complex", fg, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16",
                    "-c:a", "aac", "-b:a", "192k", out], check=True)


INTERVIEW = ("did-they-answer", "friendly", "pivot")
MIN_S, MAX_S = 3.0, 5.0
nm = lambda x: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9%' ]", " ", (x or "").lower().replace("\u2019", "'"))).strip()


def spec_text(spec):
    if "pages" in spec:   # dash-spec
        return " ".join(w["w"] for p in spec["pages"] for w in p["words"])
    return " ".join(l.get("text", "") for l in spec.get("lines", []))


def problems(cold, spec, cut_secs=None):
    bad = []
    if not cold:
        return ["no cold open: an interview Short opens on 3-5 s of the source footage before the theme (producer.md step 7b0)"]
    secs = float(cold.get("secs", 0))
    if not MIN_S <= secs <= MAX_S:
        bad.append("cold open is %.1f s: 3 to 5 s" % secs)
    label = (cold.get("label") or "").strip()
    if not label or nm(label) not in nm(spec_text(spec)):
        bad.append("cold-open label is not word for word in the spec's captions: %r" % label)
    if label and not re.search(r"[.?!][\"'\u201d)]*$", label):
        bad.append("cold-open label must be a whole sentence (ends . ? or !), not a fragment: %r" % label)
    if cold.get("plain") is not True:
        bad.append('cold open must be plain source footage: cold-open.json "plain": true (blur-fill 9:16, no dashboard, no meter; Max 12-19 5:39 PM: "we just need the film")')
    if cut_secs is not None and float(cold.get("start", 0)) + secs > cut_secs + 0.05:
        bad.append("cold open runs past the end of the cut")
    return bad


def item(fmt, run, final, cold, total, same):
    """(ok, note) for check_spotlight S10, or (None, '') when the format is not an interview format."""
    if fmt not in INTERVIEW:
        return None, ""
    try:
        spec = json.load(open(os.path.join(run, "spec-v1.json")))
    except Exception:
        spec = {}
    bad = problems(cold, spec) if cold else problems(None, spec)
    if cold and not bad:
        cm = os.path.join(run, "cold.mp4")
        if not os.path.exists(cm):
            bad.append("cold.mp4 is not in the run folder")
        else:
            a, b = same(final, 0.5, cm, 0.5), same(final, float(cold["secs"]) - 0.1, cm, float(cold["secs"]) - 0.1)
            if a is None or b is None or a >= 12 or b >= 12:
                bad.append("the finished file does not open on cold.mp4 (luma diff %s / %s)" % (a, b))
    if total is not None and total > MAX_TOTAL:
        bad.append("the whole Short is %.1f s: at most %.0f s with the cold open" % (total, MAX_TOTAL))
    return (not bad), ("cold open %.1f s: %r" % (float(cold["secs"]), cold.get("label")) if not bad else "; ".join(bad))


def _gray(path, t, w=108, h=192):
    import subprocess
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % max(0, t), "-i", path, "-frames:v", "1", "-vf", "scale=%d:%d,format=gray" % (w, h), "-f", "rawvideo", "-"], capture_output=True).stdout
    return r


def _dur(path):
    import subprocess
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip())


def join_problems(joined, gated, secs, fps=30, tol=12.0):
    """Massie lesson 28: after the cold open is joined (and thumb_open re-run), every frame of `joined` after the cold open must be the gated
    final's frame `secs` earlier, and the length must be the gated length + secs (within 2 frames). Sampled at 1 s, a quarter, the middle, three
    quarters and 1 s before the end. A cold open that shifted, clipped or re-encoded the body fails here, not in Max's review."""
    bad = []
    dj, dg = _dur(joined), _dur(gated)
    if abs(dj - (dg + secs)) > 2.0 / fps:
        bad.append("length %.3f s is not the gated %.3f s + cold open %.3f s" % (dj, dg, secs))
    for t in (1.0, dg * 0.25, dg * 0.5, dg * 0.75, dg - 1.0):
        a, b = _gray(joined, t + secs), _gray(gated, t)
        if not a or not b or len(a) != len(b):
            bad.append("no comparable frame at %.2f s" % t); continue
        d = sum(abs(x - y) for x, y in zip(a, b)) / len(a)
        if d > tol:
            bad.append("frame at gated %.2f s differs after the join (luma diff %.1f > %.0f)" % (t, d, tol))
    return bad


def main(argv):
    if len(argv) == 4 and argv[0] == "join-check":      # join-check <joined.mp4> <gated-final.mp4> <cold secs>
        bad = join_problems(argv[1], argv[2], float(argv[3]))
        for b in bad:
            print("cold_open: " + b)
        print("cold_open join: %s" % ("FAIL" if bad else "PASS")); return 1 if bad else 0
    if len(argv) >= 6 and argv[0] == "cut":      # cut <clip> <out> --turn <t0> <t1>
        import subprocess, numpy as np
        i = argv.index("--turn")
        t0, t1 = float(argv[i + 1]), float(argv[i + 2])
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(0, t0 - 2)), "-to", str(t1 + 2), "-i", argv[1], "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
        base = max(0, t0 - 2)
        db = [(ts + base, d) for ts, d in energy_db(np.frombuffer(raw, np.int16).astype(float) / 32768)]
        try:
            a, b = snap_turn(db, t0, t1)
        except ValueError as e:
            print("cold_open: %s" % e); return 1
        cut(argv[1], a, b, argv[2])
        json.dump({"start": a, "secs": round(b - a, 3), "plain": True, "snapped_from": [t0, t1]}, open(os.path.splitext(argv[2])[0] + ".json", "w"))
        print("cold_open: cut %.3f-%.3f (%.2f s), word times were %.3f-%.3f" % (a, b, b - a, t0, t1)); return 0
    if len(argv) < 3 or argv[0] != "check":
        print(__doc__); return 2
    cold, spec = json.load(open(argv[1])), json.load(open(argv[2]))
    bad = problems(cold, spec)
    for b in bad:
        print("cold_open: " + b)
    print("cold_open: %s" % ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
