"""A/V sync gate for a clip cut from a source with separate video and audio streams (Fox, most HLS news video).

Max 2026-12-20, top 5 Short v4: "The audio and video are way out of sync on Kennedy." Cause: yt-dlp
--download-sections on a Fox page fetched the video-only and audio-only HLS streams separately, and each was
cut at its own segment boundary, so the picture ran about 10 s behind the sound. ffprobe start_time showed
nothing wrong (0.066 vs 0.000), so only a comparison with the source catches it.

Usage: python3 av_sync.py <clip> <source_video> <source_audio> <ss>
  <clip>          the cut used in the edit (any container with one video and one audio stream)
  <source_video>  the WHOLE source video, from time 0 (yt-dlp -f <video format> with no --download-sections)
  <source_audio>  the WHOLE source audio (same file as source_video when it carries audio)
  <ss>            where the clip is supposed to start in the source, seconds
It finds where the clip's sound and the clip's picture each sit in the source and fails when the two differ
by more than TOL_S. The fix is to cut picture and sound from the whole streams at the same ss:
  ffmpeg -ss <ss> -t <dur> -i video.mp4 -ss <ss> -t <dur> -i audio.mp4 -map 0:v -map 1:a ...
"""
import subprocess, sys
import numpy as np

TOL_S = 0.1     # one 30 fps frame is 0.033 s; lips read as off past ~0.1 s
SEARCH_S = 20   # how far either side of ss to look
FPS = 10
MIN_CLIP_S = 1.0


def audio(path, ss, t, sr=8000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(ss, 0)), "-t", str(t), "-i", path,
                          "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32)


def frames(path, ss, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(ss, 0)), "-t", str(t), "-i", path,
                          "-vf", f"fps={FPS},scale=64:36,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 36 * 64).astype(np.float32)


def best_audio_lag(src, probe, sr):
    """Seconds into src where probe best fits (normalized cross-correlation peak)."""
    probe = probe - probe.mean()
    c = np.correlate(src - src.mean(), probe, "valid")
    return int(np.argmax(c)) / sr


def best_frame_lag(src, probe, fps=FPS):
    """Seconds into src where the probe frame run best fits (least mean abs difference)."""
    n = len(probe)
    errs = [np.abs(src[i:i + n] - probe).mean() for i in range(len(src) - n + 1)]
    return int(np.argmin(errs)) / fps


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def probe_window(dur):
    """Where to probe a clip, and for how long: 2 s in for 4 s, or the whole clip when it is too short for that
    (2026-12-28: a 2.0 s clip had nothing left 2.0 s in, so a good cut read as FAIL)."""
    if dur < MIN_CLIP_S:
        raise SystemExit(f"FAIL av_sync: the clip is {dur:.2f} s, too short to compare (needs {MIN_CLIP_S} s): "
                         "check a longer cut from the same start")
    return (2.0, min(4.0, dur - 2.0)) if dur >= 4.0 else (0.0, dur)


def offsets(clip, src_v, src_a, ss):
    at, probe_s = probe_window(duration(clip))
    lo = max(ss - SEARCH_S, 0)
    a = best_audio_lag(audio(src_a, lo, 2 * SEARCH_S + probe_s + at), audio(clip, at, probe_s), 8000) + lo - at
    v = best_frame_lag(frames(src_v, lo, 2 * SEARCH_S + probe_s + at), frames(clip, at, probe_s)) + lo - at
    return a, v


def verdict(a, v, ss):
    probs = []
    if abs(a - v) > TOL_S:
        probs.append(f"picture and sound are {v - a:+.2f} s apart (sound starts at {a:.2f} s in the source, "
                     f"picture at {v:.2f} s): re-cut both from the whole streams at the same ss")
    if abs(a - ss) > TOL_S:
        probs.append(f"sound starts at {a:.2f} s in the source, not at ss {ss:.2f} s: captions and word times will drift")
    return probs


if __name__ == "__main__":
    clip, sv, sa, ss = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
    a, v = offsets(clip, sv, sa, ss)
    probs = verdict(a, v, ss)
    for p in probs:
        print("FAIL", p)
    print(f"av_sync: sound {a:.2f} s, picture {v:.2f} s ->", "PASS" if not probs else "FAIL")
    sys.exit(1 if probs else 0)
