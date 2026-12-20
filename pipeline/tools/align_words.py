#!/usr/bin/env python3
"""The only source of clip-words.json: faster-whisper word times aligned onto the CHECKED text (Massie Short lessons 6, 7).

whisper.cpp `-ml 1` word times drifted up to 3.5 s on the 12-19 Theo Von clip, and the fixture's --q phrases failed on misheard words.
Fix: transcribe with faster-whisper (numpy input, word_timestamps), align its words to the checked transcript text (difflib on normalised
tokens, unmatched tokens interpolated between matched neighbours, times forced monotonic), and write a whisper.cpp-format `-ojf` file
(`"aligned": true`) that `litmus_analysis fixture` and add_marks.py read. A drift gate fails if any word is more than 0.4 s from the
faster-whisper time of the same word.

Usage:
  align_words.py transcribe <clip.wav> <fw-words.json> [--model small.en]     (needs faster-whisper; 16 kHz mono wav read as numpy)
  align_words.py align <checked.txt> <fw-words.json> <clip-words.json>        (writes the file; exits 1 if the drift gate fails)
fw-words.json = [{"w": "word", "t0": s, "t1": s}, ...]."""
import difflib, json, re, sys

DRIFT_MAX = 0.4


def norm(w):
    return re.sub(r"[^a-z0-9']", "", (w or "").lower().replace("\u2019", "'"))


def align(checked, fw):
    """checked: list of display tokens (punctuation kept). fw: [{w,t0,t1}]. Returns [{w,t0,t1,matched}] with monotonic times."""
    a = [norm(x) for x in checked]
    b = [norm(x["w"]) for x in fw]
    out = [None] * len(checked)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                out[i1 + k] = (fw[j1 + k]["t0"], fw[j1 + k]["t1"], True)
        elif tag == "replace" and i2 - i1 == j2 - j1:      # a misheard word: same slot, the heard word's own time
            for k in range(i2 - i1):
                out[i1 + k] = (fw[j1 + k]["t0"], fw[j1 + k]["t1"], False)
    # interpolate unmatched runs between matched neighbours (or the clip edges)
    n = len(out)
    i = 0
    while i < n:
        if out[i] is not None:
            i += 1
            continue
        j = i
        while j < n and out[j] is None:
            j += 1
        lo = out[i - 1][1] if i > 0 else (fw[0]["t0"] if fw else 0.0)
        hi = out[j][0] if j < n else (fw[-1]["t1"] if fw else lo)
        step = max(hi - lo, 0.0) / (j - i)
        for k in range(i, j):
            out[k] = (round(lo + (k - i) * step, 3), round(lo + (k - i + 1) * step, 3), False)
        i = j
    res, last = [], 0.0
    for tok, (t0, t1, m) in zip(checked, out):
        t0 = max(t0, last)             # monotonic fix
        t1 = max(t1, t0)
        res.append({"w": tok, "t0": round(t0, 3), "t1": round(t1, 3), "matched": m})
        last = t0
    return res


def drift(words, fw):
    """Words whose start is more than DRIFT_MAX s from the faster-whisper start of the same (matched) word."""
    by = {}
    for x in fw:
        by.setdefault(norm(x["w"]), []).append(x["t0"])
    bad = []
    for w in words:
        if not w["matched"]:
            continue
        near = min(by.get(norm(w["w"]), [w["t0"]]), key=lambda t: abs(t - w["t0"]))
        if abs(near - w["t0"]) > DRIFT_MAX:
            bad.append({"w": w["w"], "t0": w["t0"], "fw_t0": near})
    return bad


def to_whisper_json(words):
    return {"aligned": True, "transcription": [{"text": " " + w["w"], "offsets": {"from": int(round(w["t0"] * 1000)), "to": int(round(w["t1"] * 1000))}} for w in words]}


def transcribe(wav, model="small.en"):
    import numpy as np
    from faster_whisper import WhisperModel
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    segs, _ = WhisperModel(model, compute_type="int8").transcribe(np.frombuffer(raw, np.float32), word_timestamps=True)
    return [{"w": w.word.strip(), "t0": round(w.start, 3), "t1": round(w.end, 3)} for s in segs for w in s.words]


def main(argv):
    if len(argv) >= 3 and argv[0] == "transcribe":
        model = argv[argv.index("--model") + 1] if "--model" in argv else "small.en"
        json.dump(transcribe(argv[1], model), open(argv[2], "w"), indent=1)
        return 0
    if len(argv) == 4 and argv[0] == "align":
        checked = open(argv[1], encoding="utf8").read().split()
        fw = json.load(open(argv[2]))
        words = align(checked, fw)
        bad = drift(words, fw)
        json.dump(to_whisper_json(words), open(argv[3], "w"), indent=1)
        print("align_words: %d words, %d matched, %d interpolated, drift over %.1f s: %d" % (len(words), sum(w["matched"] for w in words), sum(not w["matched"] for w in words), DRIFT_MAX, len(bad)))
        for b in bad[:10]:
            print("  drift %s at %.2f (faster-whisper %.2f)" % (b["w"], b["t0"], b["fw_t0"]))
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
