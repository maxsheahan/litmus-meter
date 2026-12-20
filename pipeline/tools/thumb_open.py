#!/usr/bin/env python3
"""Open a Short on its own thumbnail design (Max 2026-12-13, yes to "open every Short on its thumbnail design").

Why: the custom thumbnail (thumbnails.set) shows on the channel's Shorts tab, search and Studio, but YouTube's Shorts
swipe feed and some app lists show a frame from the video itself (frame0 / oar2), which was the old dashboard. Putting
the thumbnail on the first frames makes that frame the designed one. The video is not lengthened: the thumbnail covers
the first `--hold` seconds (default 0.3 s, under one beat), so the intro's on-beat timing and the audio are unchanged.

Usage: thumb_open.py <final.mp4> <thumb.jpg> <out.mp4> [--hold 0.3]
Run it LAST, after every gate on final.mp4, then upload <out.mp4> (and commit it as the run's video).
GATE (exit 1): the out file's first frame must match the thumbnail, a frame after the hold must match the input, and
the duration must be unchanged (within one frame). Prints one JSON line.
"""
import argparse, json, subprocess, sys, tempfile, os


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate:format=duration", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out); s = j["streams"][0]; n, d = s["r_frame_rate"].split("/")
    return s["width"], s["height"], float(n) / float(d), float(j["format"]["duration"])


def audio_secs(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return None


def frame(path, t, w, h, size=(54, 96)):
    """A small grey frame at time t (raw bytes), for comparing pictures without numpy."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf",
                          f"scale={w}:{h},scale={size[0]}:{size[1]},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return raw


def image(path, w, h, size=(54, 96)):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                           f"scale={w}:{h},scale={size[0]}:{size[1]},format=gray", "-f", "rawvideo", "-"],
                          capture_output=True, check=True).stdout


def diff(a, b):
    n = min(len(a), len(b))
    return sum(abs(a[i] - b[i]) for i in range(n)) / max(n, 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video"); ap.add_argument("thumb"); ap.add_argument("out")
    ap.add_argument("--hold", type=float, default=0.3)
    a = ap.parse_args()
    w, h, fps, dur = probe(a.video)
    if not 0 < a.hold <= 1.0:
        sys.exit("thumb_open: --hold must be over 0 and at most 1 s (the intro must still land on its beat)")
    vf = (f"[1:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1[t];"
          f"[0:v][t]overlay=0:0:enable='lt(t,{a.hold})'[v]")
    # Massie lesson 19 ("duration changed", recurring): audio shorter than the video makes -shortest cut the video. Pad it with silence to the
    # video's length (apad, then -t) instead of copying a short stream.
    asec = audio_secs(a.video)
    short_audio = asec is not None and asec < dur - 1.0 / fps
    acodec = ["-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}"] if short_audio else ["-c:a", "copy"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-loop", "1", "-framerate", f"{fps:g}", "-i", a.thumb,
                    "-filter_complex", vf, "-map", "[v]", "-map", "0:a?", *acodec, "-c:v", "libx264", "-crf", "18",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-r", f"{fps:g}", "-shortest", "-movflags", "+faststart",
                    a.out], check=True)
    _, _, _, dur2 = probe(a.out)
    first, after = frame(a.out, 0, w, h), frame(a.out, min(a.hold + 0.5, dur2 - 0.1), w, h)
    want_first, want_after = image(a.thumb, w, h), frame(a.video, min(a.hold + 0.5, dur - 0.1), w, h)
    errs = []
    if diff(first, want_first) > 12: errs.append(f"first frame is not the thumbnail (diff {diff(first, want_first):.1f})")
    if diff(after, want_after) > 12: errs.append(f"frame after the hold differs from the input (diff {diff(after, want_after):.1f})")
    if abs(dur2 - dur) > 1.5 / fps: errs.append(f"duration changed {dur:.3f} -> {dur2:.3f}")
    print(json.dumps({"out": a.out, "hold": a.hold, "duration": round(dur2, 3), "ok": not errs, "errors": errs}))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
