#!/usr/bin/env python3
"""End-card music tail gate (Max 2026-12-08: "I like it when the videos have just like a beat or two of music after the
litmustimes.com on that end card. Add to rules.").

The last narration line ("LITMUS. Litmustimes dot com.") must END 1.0 to 2.5 s before the file ends (target 1.5 s), and
music must still be audible in that tail: the RMS of the final mix between (last line end + 0.2 s) and (file end - 0.5 s)
must be above -40 dBFS. The variant's fade-out in mix-throughout.sh covers only the last 0.8 s, so the beat is heard.

usage: end_tail.py <final.mp4> <vo-dir> "<starts>"     (the same vo-dir and starts the mix was given)
       end_tail.py <final.mp4> none ""               (no narration, Max 2026-12-11: text only by default): the end card
       must carry music to the end: RMS between (end - 2.3 s) and (end - 0.5 s) above -40 dBFS.
prints one JSON line; exit 0 PASS, 1 FAIL, 2 usage.
"""
import json, re, subprocess, sys

MIN_TAIL, MAX_TAIL, TARGET, MIN_RMS = 1.0, 2.5, 1.5, -40.0

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())

def rms_db(path, start, end):
    if end - start < 0.2:
        return None
    out = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{start:.3f}", "-to", f"{end:.3f}", "-i", path, "-vn",
                          "-af", "astats=measure_overall=RMS_level:measure_perchannel=none", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"RMS level dB:\s*(-?[\d.]+|-inf)", out)
    if not m:
        return None
    return float("-inf") if m[-1] == "-inf" else float(m[-1])

def main():
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr); sys.exit(2)
    final, vo, starts = sys.argv[1], sys.argv[2], [float(s) for s in sys.argv[3].split()]
    if vo == "none":
        total = dur(final); rms = rms_db(final, total - 2.3, total - 0.5)
        problems = [] if rms is not None and rms >= MIN_RMS else [f"music under the end card measures {rms} dBFS, under {MIN_RMS}: the bed is gone before the end"]
        print(json.dumps({"verdict": "FAIL" if problems else "PASS", "narration": "none", "file_end_s": round(total, 3),
                          "tail_music_rms_dbfs": None if rms is None else round(rms, 1), "problems": problems}))
        sys.exit(1 if problems else 0)
    if not starts:
        print("end_tail: no narration starts given", file=sys.stderr); sys.exit(2)
    n = len(starts)
    last_end = starts[-1] + dur(f"{vo}/0{n}.wav")
    total = dur(final)
    tail = total - last_end
    rms = rms_db(final, last_end + 0.2, total - 0.5)
    problems = []
    if tail < MIN_TAIL: problems.append(f"tail {tail:.2f} s is under {MIN_TAIL} s: hold the end card longer (target {TARGET} s)")
    if tail > MAX_TAIL: problems.append(f"tail {tail:.2f} s is over {MAX_TAIL} s: the end card lingers; trim to about {TARGET} s")
    if rms is None or rms < MIN_RMS: problems.append(f"music in the tail measures {rms} dBFS, under {MIN_RMS}: the bed is gone before the end")
    r = {"verdict": "FAIL" if problems else "PASS", "last_line_end_s": round(last_end, 3), "file_end_s": round(total, 3),
         "tail_s": round(tail, 3), "tail_music_rms_dbfs": None if rms is None else round(rms, 1), "problems": problems}
    print(json.dumps(r))
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()
