#!/usr/bin/env python3
"""Quick video patch: fix a finished cut by touching only the seconds that changed (Max, 2026-12-18: "fixes use the quick patch").

No re-render, no rescore, no new audit. The 12-17 Kennedy fixes were this: cut the video at the change, replace that stretch (or lay
a corrected still over it), join, and encode once.

  video_patch.py replace IN.mp4 OUT.mp4 START END PATCH.mp4   swap IN's [START,END] seconds for PATCH (any length, same look)
  video_patch.py overlay IN.mp4 OUT.mp4 START END IMAGE.png [X:Y]   show IMAGE over IN from START to END (default top-left 0:0); audio untouched
  video_patch.py audio   IN.mp4 OUT.mp4 START END PATCH.wav   swap the audio of [START,END] only (picture untouched)

Check the result on a few stills first (`ffmpeg -ss T -i OUT.mp4 -frames:v 1 t.png`, -ss BEFORE -i), then it is done: the file is
encoded once, at the input's size and frame rate. Stdlib + ffmpeg only.
"""
import subprocess, sys, json

def run(cmd): subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)

def probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", p], capture_output=True, text=True, check=True).stdout
    s = json.loads(o)["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"]

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]

def main(a):
    if len(a) < 6 or a[0] not in ("replace", "overlay", "audio"):
        sys.exit(__doc__)
    mode, src, out, s, e, extra = a[0], a[1], a[2], float(a[3]), float(a[4]), a[5]
    if not 0 <= s < e: sys.exit("START must be before END")
    w, h, fr = probe(src)
    if mode == "replace":
        pw, ph, _ = probe(extra)
        norm = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,fps={fr},setsar=1,format=yuv420p"
        fc = (f"[0:v]trim=0:{s},setpts=PTS-STARTPTS[v0];[0:a]atrim=0:{s},asetpts=PTS-STARTPTS[a0];"
              f"[1:v]{norm},setpts=PTS-STARTPTS[v1];[1:a]aresample=48000,asetpts=PTS-STARTPTS[a1];"
              f"[0:v]trim=start={e},setpts=PTS-STARTPTS[v2];[0:a]atrim=start={e},asetpts=PTS-STARTPTS[a2];"
              f"[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]")
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", extra, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *ENC, out])
    elif mode == "overlay":
        xy = a[6] if len(a) > 6 else "0:0"; x, y = xy.split(":")
        fc = f"[0:v][1:v]overlay={x}:{y}:enable='between(t,{s},{e})'[v]"
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-loop", "1", "-i", extra, "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-shortest", *ENC, out])
    else:
        fc = (f"[0:a]volume=enable='between(t,{s},{e})':volume=0[bed];[1:a]aresample=48000,adelay={int(s*1000)}|{int(s*1000)}[p];"
              f"[bed][p]amix=inputs=2:normalize=0:duration=first[a]")
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", extra, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", out])
    print("wrote", out)

if __name__ == "__main__":
    main(sys.argv[1:])
