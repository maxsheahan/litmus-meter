#!/usr/bin/env python3
"""Mix the deep-dive story video: the Straight bed from file 0 (the card's hits are cut to its beat grid; the music file
is never edited), the anchor's lines (story_vo.py) placed at their segments, the bed ducked under the voice, a 0.8 s
fade at the very end. Target -14 to -15 LUFS, true peak <= -1.5 dBTP (producer.md step 10).

Usage: python3 story_mix.py <silent.mp4> <silent-info.json> <vo-dir|none> <bed.mp3> <out.mp4>
  vo-dir holds <seg>.wav from story_vo.py; `none` mixes music only (text-only build).
  A segment in info may carry "vs" (its voice start, seconds in the file); then that is where its line goes.
Prints the VO starts (seconds in the file) as JSON, for end_tail.py: `end_tail.py out.mp4 vo-end "<starts>"` needs the
narration dir laid out as 01.wav..; the check here is done by measuring the last line's end against the file end.
"""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(__file__))
from story_vo import LEAD, FIRST_LEAD, SIGNOFF_AT  # noqa: E402


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def next_gain(lufs, gain):
    """One-pass loudness normalising lands a short clip outside -14..-15 LUFS (12-21 graveyard cut: -15.1); nudge the gain toward
    -14.5 and re-measure. Inside the window the gain stands."""
    if -15.0 <= lufs <= -14.0:
        return gain
    return round(gain + (-14.5 - lufs), 2)


def main():
    if len(sys.argv) != 6:
        print(__doc__); sys.exit(2)
    video, info_p, vo, bed, out = sys.argv[1:]
    info = json.load(open(info_p)); D = dur(video)
    starts = {s["id"]: s["start"] for s in info["segments"]}
    vstart = {s["id"]: s["vs"] for s in info["segments"] if "vs" in s}
    lines = []
    if vo != "none":
        for n, (seg, st) in enumerate(starts.items()):
            w = os.path.join(vo, seg + ".wav")
            if os.path.exists(w):
                vs = vstart.get(seg)  # a planner that already put the voice on the grid (pipeline/headlines/plan.py) says where
                at = vs if vs is not None else st + (SIGNOFF_AT if seg == "s6" else FIRST_LEAD if n == 0 else LEAD)
                lines.append((seg, w, round(at, 3), dur(w)))
    if lines and lines[0][2] < 2 * 0.661 - 0.02:
        sys.exit(f"story_mix: first voice word at {lines[0][2]:.2f} s; music must play alone for two beats (1.32 s) first (Max 2026-12-16)")
    # end-tail rule (Max 2026-12-08): the last line ends 1.0 to 2.5 s before the file ends, music under it to the end
    if lines:
        last_end = lines[-1][2] + lines[-1][3]
        tail = D - last_end
        if not 1.0 <= tail <= 2.5:
            sys.exit(f"story_mix: last line ends {tail:.2f} s before the file end (needs 1.0 to 2.5); change the brief's tail")
    ins = ["-i", video, "-i", bed] + sum([["-i", w] for _, w, _, _ in lines], [])
    fc = [f"[1:a]atrim=0:{D:.3f},asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo[bed0]"]
    if lines:
        for i, (_, _, at, _) in enumerate(lines):
            ms = int(at * 1000)
            fc.append(f"[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
        fc.append("".join(f"[v{i}]" for i in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,apad=whole_dur={D:.3f}[vo]")
        fc.append("[vo]asplit=2[vo1][vo2]")
        fc.append("[bed0]volume=-6dB[bedq]")
        fc.append("[bedq][vo1]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400:makeup=1[bedd]")
        fc.append("[bedd][vo2]amix=inputs=2:normalize=0:weights='1 1.6'[m]")
    else:
        fc.append("[bed0]anull[m]")
    # AAC re-encoding overshoots a limited peak by up to ~3 dB at a sharp transient (2026-12-19: -2.5 dBFS in, +0.7 dBTP out),
    # so the limiter ceiling steps down until the ENCODED file's true peak is under the bar.
    limit, gain = 0.75, 0.0
    for _ in range(5):
        fcl = fc + [f"[m]afade=t=out:st={D-0.8:.3f}:d=0.8,loudnorm=I=-14.6:TP=-2:LRA=11,volume={gain:.2f}dB,aresample=48000,alimiter=limit={limit:.3f}:attack=3:release=50:level=disabled[a]"]
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fcl), "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{D:.3f}", out], check=True)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        summ = r[r.rfind("Summary:"):]
        lufs = float(summ.split("I:")[1].split("LUFS")[0]); peak = float(summ.split("Peak:")[1].split("dBFS")[0])
        if peak <= -1.5 and -15.0 <= lufs <= -14.0:
            break
        if peak > -1.5:
            limit *= 10 ** (-(peak + 2.0) / 20)
        gain = next_gain(lufs, gain)
    res = {"out": out, "secs": round(D, 2), "lufs": lufs, "true_peak": peak, "vo": [{"seg": s, "at": a, "secs": round(d, 2)} for s, _, a, d in lines]}
    print(json.dumps(res))
    if not (-15.0 <= lufs <= -14.0 and peak <= -1.5):
        sys.exit(f"story_mix: loudness {lufs} LUFS / {peak} dBTP outside -14..-15 LUFS, <= -1.5 dBTP")


if __name__ == "__main__":
    main()
