#!/usr/bin/env python3
"""Fetch window and in-point for a source clip (Massie Short lessons 4-5).

Feed times and YouTube times differ (ads): on 12-19 the feed said 1:00:27 and the planned in-point landed on Massie mid-answer, not on
Von's question. Rule: fetch a PADDED window (+-60 s around the planned exchange), then find the in-point on the FETCHED clip's own
transcript, starting on the host's question.

Usage:
  clip_window.py window <planned_start_s> <planned_end_s> [--pad 60]     -> prints "start-end" for yt-dlp --download-sections
  clip_window.py inpoint <clip-words.json> "<first words of the host question>" [--lead 0.25]
      -> prints the in-point seconds (the question's first word minus --lead); exit 1 if the phrase is not found, or if it is found
         only after the first 2.0 s of an answer-sized stretch (the clip does not start on the question: re-plan)
clip-words.json = the aligned file from align_words.py (whisper.cpp -ojf format)."""
import json, re, sys


def window(start, end, pad=60.0):
    return max(0.0, start - pad), end + pad


def _norm(w):
    return re.sub(r"[^a-z0-9']", "", (w or "").lower().replace("\u2019", "'"))


def words(path):
    d = json.load(open(path))
    return [(x["text"].strip(), x["offsets"]["from"] / 1000.0) for x in d["transcription"] if x.get("text", "").strip()]


def inpoint(ws, phrase, lead=0.25):
    tgt = [_norm(x) for x in phrase.split() if _norm(x)]
    toks = [_norm(w) for w, _ in ws]
    hits = [i for i in range(len(toks) - len(tgt) + 1) if toks[i:i + len(tgt)] == tgt]
    if not hits:
        raise ValueError("host question not found in the fetched clip's transcript: %r (do not use the feed time; re-check the phrase)" % phrase)
    return max(0.0, round(ws[hits[0]][1] - lead, 3))


def main(argv):
    if len(argv) >= 3 and argv[0] == "window":
        pad = float(argv[argv.index("--pad") + 1]) if "--pad" in argv else 60.0
        a, b = window(float(argv[1]), float(argv[2]), pad)
        print("%.0f-%.0f" % (a, b)); return 0
    if len(argv) >= 3 and argv[0] == "inpoint":
        lead = float(argv[argv.index("--lead") + 1]) if "--lead" in argv else 0.25
        try:
            print(inpoint(words(argv[1]), argv[2], lead)); return 0
        except ValueError as e:
            print("clip_window: %s" % e, file=sys.stderr); return 1
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
