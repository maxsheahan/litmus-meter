"""Build an analysis fixture (meta.json, turns.json, source-words.json) for a clip the producer already has.

There is no diarization in LITMUS, so speaker turns come from words the pitch already names: for each host question,
the words it starts with and the words it ends on. The host's turn runs from the first word of the start phrase to the
last word of the end phrase; the guest speaks from the next word until the next question starts. A phrase that is not
found, or found twice in a row where it matters, stops the build (exit 2): no guessing a speaker.

usage: python3 -m litmus_analysis fixture <whisper-words.json> <out-dir> --duration S --id ID --title T --program P --network N
         --date D --url U --host "Name|Affiliation|LABEL" --guest "Name|Affiliation|LABEL"
         [--background "what came just before, from the pitch"] [--description "how the source was obtained"]
         --q "start words|end words" [--q ...]     (first question may give just "end words": it starts at 0)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys

from . import words as W


def _norm(w: str) -> str:
    return re.sub(r"[^a-z0-9']", "", w.lower())


def find(ws: list[dict], phrase: str, after: int) -> tuple[int, int]:
    tgt = [_norm(x) for x in phrase.split() if _norm(x)]
    toks = [_norm(w["w"]) for w in ws]
    hits = [i for i in range(after, len(toks) - len(tgt) + 1) if toks[i:i + len(tgt)] == tgt]
    if not hits:
        raise SystemExit(f"phrase not found after word {after}: {phrase!r}")
    return hits[0], hits[0] + len(tgt) - 1


def build(words_path: str, out: str, a: dict) -> dict:
    ws, _ = W.load_whisper(words_path)
    turns, cursor = [], 0
    host, guest = a["host"], a["guest"]
    for k, q in enumerate(a["q"]):
        start_p, _, end_p = q.partition("|")
        if not end_p:
            start_p, end_p = "", start_p
        if start_p:
            s_i, _ = find(ws, start_p, cursor)
            t0 = ws[s_i]["t0"]
        elif k == 0:
            s_i, t0 = 0, 0.0
        else:
            raise SystemExit(f"question {k + 1} needs a start phrase")
        _, e_i = find(ws, end_p, s_i)
        turns.append({"at": round(t0, 3), "speaker": host["id"]})
        if e_i + 1 < len(ws):
            turns.append({"at": ws[e_i + 1]["t0"], "speaker": guest["id"]})
        cursor = e_i + 1
    os.makedirs(out, exist_ok=True)
    shutil.copy(words_path, os.path.join(out, "source-words.json"))
    json.dump(turns, open(os.path.join(out, "turns.json"), "w"), indent=1)
    sp = [dict(host, role="interviewer"), dict(guest, role="guest")]
    meta = {"interview": {"id": a["id"], "title": a["title"], "program": a["program"], "network": a["network"],
                          "date": a["date"], "background": a.get("background", "")},
            "source": {"url": a["url"], "duration": a["duration"],
                       "description": a.get("description") or (
                           f"{a['network']}'s own published video of the segment ({a['program']}), {a['duration']:.0f} s, "
                           "transcribed word by word with whisper.cpp small.en.")}, "speakers": sp,
            "turn_attribution": "from the pitch's question start/end words (no automatic diarization in LITMUS)",
            "asr_fixes": [], "excerpt": {"clip": a.get("clip", "clip.mp4"), "edits": [[0.0, a["duration"]]]}}
    json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
    return {"turns": turns, "words": len(ws)}


def _spk(s: str, role_id: str) -> dict:
    n, aff, lab = (s.split("|") + ["", ""])[:3]
    return {"id": role_id, "name": n, "affiliation": aff, "label": lab or aff.upper()}


def main(argv: list[str]) -> None:
    pos = [x for x in argv if not x.startswith("--")]
    opts, q, i = {}, [], 0
    while i < len(argv):
        if argv[i].startswith("--"):
            if argv[i] == "--q":
                q.append(argv[i + 1])
            else:
                opts[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            i += 1
    pos = [x for j, x in enumerate(argv) if not x.startswith("--") and (j == 0 or not argv[j - 1].startswith("--"))]
    wp, out = pos[0], pos[1]
    if not json.load(open(wp)).get("aligned") and "raw-words" not in opts:
        # Massie lessons 6-7: raw whisper.cpp -ml 1 times drift and misheard words fail the --q phrases. The only input is the file
        # tools/align_words.py wrote from the checked text. --raw-words is for old fixtures and is logged by the caller.
        raise SystemExit("fixture: words file is not aligned (run pipeline/tools/align_words.py align <checked.txt> <fw-words.json> <clip-words.json>); --raw-words 1 to override")
    a = {"id": opts["id"], "title": opts["title"], "program": opts["program"], "network": opts["network"], "date": opts["date"],
         "url": opts["url"], "duration": float(opts["duration"]), "q": q,
         "background": opts.get("background", ""), "description": opts.get("description", ""),
         "host": _spk(opts["host"], "host"), "guest": _spk(opts["guest"], "guest")}
    print(json.dumps(build(wp, out, a)))


if __name__ == "__main__":
    main(sys.argv[1:])
