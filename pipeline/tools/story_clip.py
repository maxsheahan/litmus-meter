#!/usr/bin/env python3
"""Lay the footage of the person saying the line into the deep-dive video's "In his words" card (segment sq).

Max 2026-12-13 (approved proposal): footage of the person saying the line goes right after what happened, when it
exists; the video never waits on it. The card (story-deepdive.html) leaves #qbox (1080x880 at y 330) empty for it. This
puts the clip there from the segment start + 0.3 s, plays the clip's own sound, ducks the mixed music under it, and
re-checks loudness (-14 to -15 LUFS, true peak <= -1.5 dBTP).

data.json "quote": {"clip": "<mp4, relative to data.json>", "crop": "w:h:x:y" (removes the network's bug and chyron),
"secs", ...}. The clip is cut beforehand to the line itself (word timings), from the source's own player.
Usage: python3 story_clip.py <mixed.mp4> <video-info.json> <data.json> <out.mp4>
"""
import json, os, subprocess, sys


def main():
    if len(sys.argv) != 5:
        print(__doc__); sys.exit(2)
    mixed, info_p, data_p, out = sys.argv[1:]
    q = json.load(open(data_p)).get("quote")
    if not q:
        sys.exit("story_clip: data.json has no quote")
    clip = os.path.join(os.path.dirname(os.path.abspath(data_p)), q["clip"])
    st = next(s["start"] for s in json.load(open(info_p))["segments"] if s["id"] == "sq")
    at, secs = st + 0.3, float(q["secs"])
    w, h, x, y = q["crop"].split(":")
    fc = (f"[1:v]crop={w}:{h}:{x}:{y},scale=1080:880:force_original_aspect_ratio=increase,crop=1080:880,setpts=PTS-STARTPTS+{at}/TB[c];"
          f"[0:v][c]overlay=0:330:enable='between(t,{at},{at + secs})':eof_action=pass[v];"
          f"[0:a]volume='if(between(t,{at - 0.2},{at + secs + 0.2}),0.1,1)':eval=frame[m];"
          f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=2.6,adelay={int(at * 1000)}|{int(at * 1000)}[ca];"
          f"[m][ca]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14.6:TP=-2:LRA=11,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mixed, "-t", f"{secs}", "-i", clip, "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    summ = r[r.rfind("Summary:"):]
    lufs = float(summ.split("I:")[1].split("LUFS")[0]); peak = float(summ.split("Peak:")[1].split("dBFS")[0])
    print(json.dumps({"out": out, "clip_at": round(at, 3), "clip_secs": secs, "lufs": lufs, "true_peak": peak}))
    if not (-15.0 <= lufs <= -14.0 and peak <= -1.5):
        sys.exit(f"story_clip: loudness {lufs} LUFS / {peak} dBTP outside -14..-15 LUFS, <= -1.5 dBTP")


if __name__ == "__main__":
    main()
