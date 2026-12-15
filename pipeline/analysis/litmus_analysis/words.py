"""Word-level transcript loading.

Input: whisper.cpp JSON written with `-ml 1 -sow -ojf` (one segment per word, offsets in ms), the format every
LITMUS run already produces (pipeline/setup.sh builds whisper.cpp; add_marks.py reads the same file).
Output: a list of Word dicts {i, w, t0, t1} in SOURCE seconds. Whisper's own "-" segments (it writes one where it
hears a speaker change) are kept out of the word list and returned separately as turn hints; they are hints only,
never used as speaker attribution on their own.

ASR fixes: a run may list exact, logged substitutions (fixture `asr_fixes`), e.g. "10" -> "Ten" before
"Commandments". Each applied fix is recorded on the word (`asr_fix`) so the transcript shown on screen can be traced
back to what the recognizer heard. Nothing else in the words is changed.
"""
from __future__ import annotations

import json
import re

_PUNCT_ONLY = re.compile(r"^[\-–—\s]*$")


def load_whisper(path: str) -> tuple[list[dict], list[float]]:
    with open(path) as f:
        d = json.load(f)
    segs = d["transcription"]
    if isinstance(segs, str):  # older runs stored the list as a Python repr string; refuse rather than eval it
        raise ValueError(f"{path}: transcription is a string; re-run whisper with -ojf")
    words: list[dict] = []
    hints: list[float] = []
    for s in segs:
        text = s.get("text", "")
        t0, t1 = s["offsets"]["from"] / 1000.0, s["offsets"]["to"] / 1000.0
        if not text.strip():
            continue
        if _PUNCT_ONLY.match(text):
            hints.append(t0)
            continue
        words.append({"i": len(words), "w": text.strip(), "t0": round(t0, 3), "t1": round(max(t1, t0), 3)})
    return words, hints


def apply_fixes(words: list[dict], fixes: list[dict]) -> int:
    """fixes: [{"from": "10", "to": "Ten", "next": "Commandments"}] (next optional, matched case-insensitively,
    ignoring trailing punctuation). Returns the number of words changed."""
    n = 0
    for k, w in enumerate(words):
        for fx in fixes:
            if w["w"].rstrip(".,?!;:") != fx["from"]:
                continue
            nxt = fx.get("next")
            if nxt:
                if k + 1 >= len(words) or words[k + 1]["w"].rstrip(".,?!;:").lower() != nxt.lower():
                    continue
            tail = w["w"][len(w["w"].rstrip(".,?!;:")):]
            w["asr_fix"] = {"heard": w["w"]}
            w["w"] = fx["to"] + tail
            n += 1
            break
    return n


def norm(token: str) -> str:
    """Lower-case, strip punctuation: the form used for verbatim-quote checks."""
    return re.sub(r"[^a-z0-9']", "", token.lower().replace("’", "'"))
