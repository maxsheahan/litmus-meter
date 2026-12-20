"""Canonical conversation model (schema: pipeline/analysis/schema/conversation-v1.schema.json).

A conversation is built from three inputs, all in SOURCE seconds:
  words   word-level transcript (words.load_whisper)
  turns   [{"at": seconds, "speaker": id}] speaker changes. LITMUS has no automatic diarization (audit 2026-12-15);
          turns are assigned by the editor or an assisting session and carry `attribution` provenance. Whisper's
          "-" hints are offered to whoever writes them, never applied silently.
  edits   the excerpt actually shown: [[src_start, src_end], ...] in clip order. Everything outside is "available
          source, not shown"; the analysis may read it (context), the renderer may only show what is in the clip.

Utterances are sentence-like units inside one turn. They are split on terminal punctuation, then short fragments the
recognizer split off ("U." "S.") are merged forward, so a classification never flips because of a period.
Stable ids: turns T01.., utterances U001.. in source order; they are the keys every finding refers to.
"""
from __future__ import annotations

from .words import norm

TERMINAL = (".", "?", "!")
ACK_WORDS = {"mhm", "mmhmm", "uhhuh", "yeah", "yes", "right", "okay", "ok", "sure", "correct", "interesting",
             "thats", "really", "great", "wow", "no", "well", "thank", "you", "so", "much", "all", "alright"}


def _split_utterances(ws: list[dict]) -> list[list[dict]]:
    out: list[list[dict]] = []
    cur: list[dict] = []
    for w in ws:
        cur.append(w)
        if w["w"].endswith(TERMINAL):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    # merge fragments: a piece of <= 1 word ending in a single capital letter + "." (U. S. L. S. U.) joins the next
    merged: list[list[dict]] = []
    carry: list[dict] = []
    for u in out:
        u = carry + u
        carry = []
        last = u[-1]["w"]
        if len(u) <= 2 and len(last.rstrip(".")) <= 1 and last.endswith("."):
            carry = u
            continue
        merged.append(u)
    if carry:
        if merged:
            merged[-1].extend(carry)
        else:
            merged.append(carry)
    return merged


def in_edits(t0: float, t1: float, edits: list[list[float]]) -> float:
    """Fraction of [t0, t1] inside the shown excerpt."""
    if t1 <= t0:
        return 1.0 if any(a <= t0 <= b for a, b in edits) else 0.0
    cov = sum(max(0.0, min(t1, b) - max(t0, a)) for a, b in edits)
    return round(min(1.0, cov / (t1 - t0)), 3)


def src_to_clip(t: float, edits: list[list[float]]) -> float | None:
    """Source second -> clip second, or None when t is not in the excerpt."""
    off = 0.0
    for a, b in edits:
        if a <= t <= b:
            return round(off + (t - a), 3)
        off += b - a
    return None


def clip_to_src(t: float, edits: list[list[float]]) -> float:
    off = 0.0
    for a, b in edits:
        if t <= off + (b - a):
            return round(a + (t - off), 3)
        off += b - a
    return edits[-1][1]


def is_acknowledgment(text: str) -> bool:
    toks = [norm(x) for x in text.split()]
    toks = [x for x in toks if x]
    return 0 < len(toks) <= 4 and all(x in ACK_WORDS for x in toks)


STRAY_GAP = 0.6   # seconds


def drop_stray_turns(words: list[dict], turns: list[dict]) -> tuple[list[dict], list[dict]]:
    """A one-word turn of speaker B sitting inside speaker A's turn with under STRAY_GAP s either side is a stray cross-turn word
    (Massie Short 2026-12-19: a listener's "think" split a host question and broke the punctuation). It is folded into A's turn and
    logged; returns (turns, dropped)."""
    turns = sorted(turns, key=lambda t: t["at"])
    dropped = []
    changed = True
    while changed:
        changed = False
        for k in range(1, len(turns) - 1):
            a, b, c = turns[k - 1], turns[k], turns[k + 1]
            if a["speaker"] != c["speaker"] or b["speaker"] == a["speaker"]:
                continue
            ws = [w for w in words if b["at"] - 0.02 <= w["t0"] < c["at"] - 0.02]
            before = [w for w in words if a["at"] - 0.02 <= w["t0"] < b["at"] - 0.02]
            after = [w for w in words if w["t0"] >= c["at"] - 0.02]
            if len(ws) == 1 and before and after and ws[0]["t0"] - before[-1]["t1"] < STRAY_GAP and after[0]["t0"] - ws[0]["t1"] < STRAY_GAP:
                dropped.append({"word": ws[0]["w"], "at": ws[0]["t0"], "speaker": b["speaker"]})
                turns = turns[:k] + turns[k + 2:]   # b and the same-speaker turn c after it fold into a
                changed = True
                break
    return turns, dropped


def build(meta: dict, words: list[dict], turns: list[dict], edits: list[list[float]] | None) -> dict:
    speakers = {s["id"]: s for s in meta["speakers"]}
    for t in turns:
        if t["speaker"] not in speakers:
            raise ValueError(f"turn at {t['at']} names unknown speaker {t['speaker']}")
    turns, stray = drop_stray_turns(words, turns)
    for d in stray:
        print(f"conversation: dropped stray one-word turn {d['word']!r} at {d['at']:.2f} s ({d['speaker']}) inside another speaker's turn")
    edits = edits or [[words[0]["t0"], words[-1]["t1"]]]
    out_turns, utts = [], []
    for k, t in enumerate(turns):
        end = turns[k + 1]["at"] if k + 1 < len(turns) else float("inf")
        ws = [w for w in words if t["at"] - 0.02 <= w["t0"] < end - 0.02]
        if not ws:
            continue
        tid = f"T{len(out_turns) + 1:02d}"
        uids = []
        for piece in _split_utterances(ws):
            uid = f"U{len(utts) + 1:03d}"
            text = " ".join(w["w"] for w in piece)
            u = {"id": uid, "turn": tid, "speaker": t["speaker"], "role": speakers[t["speaker"]]["role"],
                 "w0": piece[0]["i"], "w1": piece[-1]["i"], "t0": piece[0]["t0"], "t1": piece[-1]["t1"],
                 "text": text, "ack": is_acknowledgment(text), "in_excerpt": in_edits(piece[0]["t0"], piece[-1]["t1"], edits)}
            utts.append(u)
            uids.append(uid)
        out_turns.append({"id": tid, "speaker": t["speaker"], "role": speakers[t["speaker"]]["role"],
                          "t0": ws[0]["t0"], "t1": ws[-1]["t1"], "utterances": uids,
                          "attribution": t.get("attribution", meta.get("turn_attribution", "editor")),
                          "substantive": not all(u["ack"] for u in utts if u["id"] in uids)})
    return {"schema": "litmus.conversation/1", "interview": meta["interview"], "source": meta["source"],
            "speakers": meta["speakers"], "edits": edits, "words": words, "turns": out_turns, "utterances": utts,
            "asr_fixes_applied": [w["i"] for w in words if "asr_fix" in w], **({"stray_dropped": stray} if stray else {})}


def utterance_index(conv: dict) -> dict[str, dict]:
    return {u["id"]: u for u in conv["utterances"]}
