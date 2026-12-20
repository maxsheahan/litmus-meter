#!/usr/bin/env python3
"""Music and narration mix for a Short with the on-beat intro and the spotlight end screen (Max 2026-12-11).

Usage: mix_spotlight.py <in.mp4> <out.mp4> <close_s> <vo-dir|none> "<starts>" [--nar -17] [--var -19.5] [--tail 5] [--gain 0.5] [--lim 0.76] [--stems <dir>] [--lead <s>]
--lead <s> (Max 2026-12-19, interview cold open, producer.md step 7b0): the Short opens on <s> seconds of source footage before the theme; the Straight
bed then starts at <s>, not at file 0, so the intro's hits still land on its grid. <close_s> is still the close in the FINISHED file.

From mix2.py (trump-huang-limits-20261211, rebuild 1), which passed check_short items 31 and 37 where mix-throughout.sh's
card section failed them (the variant, ducked 10:1, swelled 11 to 20 LU between lines). Here:
- The Straight bed starts at file 0, under the on-beat intro (its hits are cut to this bed's beat grid; the music is never
  edited), runs under the footage sidechain-ducked lightly by the hearing (0.1 / 2), and crossfades out over 1.2 s at the close.
- The call's variant (in.mp4's end screen was fitted to it by focus_end.py, started 0.2 s before the close) runs at one steady
  level under the end-screen narration, no ducking, rises <tail> dB 0.1 s after the last line (the end-card music tail,
  Max 2026-12-08) and fades over the last 0.8 s.
- Each narration take (vo-dir/01.wav, 02.wav, ...; one per spotlight beat, then the sign-off) is set to <nar> LUFS.
- A 4x-oversampled limiter keeps true peak under -1.5 dBTP.
The variant is picked from the card's larger side: --variant <mp3> (default: $MUSIC/litmus-reading-downplaying-ff94f64e.mp3)."""
import os, re, subprocess, sys


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def lufs(path, extra=()):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *extra, "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))


def main():
    a = [x for i, x in enumerate(sys.argv[1:], 1) if not x.startswith("--") and not sys.argv[i - 1].startswith("--")]
    if len(a) < 5:
        print(__doc__); return 2
    IN, OUT, C, VO, starts = a[0], a[1], float(a[2]), a[3], [float(s) for s in a[4].split()]
    if VO == "none":   # a format with no narration (Max 2026-12-11: "Some formats should not have narration")
        starts = []
    NAR, VAR, TAIL, GAIN, LIM = float(opt("--nar", -17)), float(opt("--var", -19.5)), float(opt("--tail", 5)), float(opt("--gain", 0.5)), opt("--lim", "0.76")
    M = os.environ.get("MUSIC", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "music"))
    straight = os.path.join(M, "litmus-reading-take3-straight-bd9a4700.mp3")
    variant = opt("--variant", os.path.join(M, "litmus-reading-downplaying-ff94f64e.mp3"))
    T = dur(IN); XF = 1.2; LEAD = float(opt("--lead", 0))
    ins, F, mix, last_end = [], "", "", 0
    for i, st in enumerate(starts, 1):
        w = os.path.join(VO, "%02d.wav" % i); g = NAR - lufs(w); last_end = st + dur(w)
        ins += ["-i", w]; F += f"[{i + 2}:a]aresample=48000,aformat=channel_layouts=mono,volume={g:.2f}dB,adelay={int(st * 1000)}:all=1[n{i}];"; mix += f"[n{i}]"
    BED_END, BED_FADE, VLEN, VDELAY = round(C + XF, 3), round(C - 0.2, 3), round(T - C + 0.2, 3), int((C - 0.2) * 1000)
    up = (last_end + 0.1 - (C - 0.2)) if starts else 0.0   # no narration: the variant plays at its tail level over the whole end
    NARG = (f"{F}{mix}amix=inputs={len(starts)}:normalize=0:duration=longest," if starts else f"anullsrc=r=48000:cl=mono,") + f"apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo[nar];"
    G = NARG + f"""
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[voice][vkey];
[1:a]atrim=0:{BED_END - LEAD:.3f},asetpts=N/SR/TB,loudnorm=I=-31.0:TP=-9:LRA=7,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={BED_FADE - LEAD:.3f}:d={XF},adelay={int(LEAD * 1000)}:all=1,apad=whole_dur={T}[bed0];
[bed0][vkey]sidechaincompress=threshold=0.1:ratio=2:attack=30:release=500:makeup=1[bed];
[2:a]atrim=0:{VLEN},asetpts=N/SR/TB,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000,volume={VAR}dB,asplit=2[va][vb];
[vb]volume={10 ** (TAIL / 20) - 1:.4f},afade=t=in:st={up:.3f}:d=0.25[vb2];
[va][vb2]amix=inputs=2:normalize=0:duration=first,afade=t=in:d={XF},afade=t=out:st={T - C - 0.6:.3f}:d=0.8,adelay={VDELAY}:all=1,aformat=channel_layouts=stereo,apad=whole_dur={T}[var]"""
    base = ["ffmpeg", "-v", "error", "-y", "-i", IN, "-i", straight, "-i", variant, *ins]
    st = opt("--stems", None)
    if st:
        os.makedirs(st, exist_ok=True)
        subprocess.run(base + ["-filter_complex", G + f";[voice][nar]amix=inputs=2:normalize=0:duration=first,volume={GAIN}dB[sp];[bed][var]amix=inputs=2:normalize=0:duration=first,volume={GAIN}dB[bd]",
                               "-map", "[sp]", "-t", str(T), os.path.join(st, "speech.wav"), "-map", "[bd]", "-t", str(T), os.path.join(st, "bed.wav")], check=True)
    subprocess.run(base + ["-filter_complex", G + f";[voice][bed][var][nar]amix=inputs=4:normalize=0:duration=first,volume={GAIN}dB,aresample=192000,alimiter=limit={LIM}:level=false,aresample=48000[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], check=True)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", OUT, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print("mix_spotlight: close %.3f total %.3f starts %s last line ends %.3f | %s LUFS, true peak %s dBFS" % (C, T, " ".join(map(str, starts)), last_end, re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
