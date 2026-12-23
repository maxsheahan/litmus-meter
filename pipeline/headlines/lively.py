#!/usr/bin/env python3
"""The lively-format checks for the full Deep Dive video (Max 2026-12-23: "Let's build in hooks and loops to keep people going,
keep people watching ... we only have video at the beginning ... What can we do to make this more lively?"). Pure functions over
production.json and timeline.json, bound to productions dated LIVELY_FROM or later; the 30-second cut keeps its own eight beats.

production.json "loop": {"question": "<beat id>", "answer": "<beat id>", "holds": ["<words only the answer may say>"],
                         "held_fact": "<the one page fact that IS the answer, word for word; optional>"}
  1 open question    asked in the first 12 s of the finished video, answered in its last 45%; the `holds` words are not voiced or
                     shown before the answer beat. When a Just the facts line is the answer, `held_fact` moves that one line out of
                     the facts card and into the answer beat, which quotes it.
  2 footage returns  at least 3 times after the cold open, once with the speaker's own sound and once in the second half, and
                     never more than 20 s of the body without it. No footage to be found: "footage_short": {"why", "tried": [3+ urls]};
                     the run still ships and prints a FALLBACK line for the final message.
  3 picture pace     no picture holds longer than 6 s (a Just the facts screen: 7.5 s, it has to be read).
Whether a clip is the right moment, a joke lands, or a cut feels alive stays a judgment: rubric rows 28-30.
"""
import os, re, sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")]
import facts_block  # noqa: E402
import footage  # noqa: E402

LIVELY_FROM = "2026-12-24"
QUESTION_BY, ANSWER_AFTER = 12.0, 0.55
RETURNS, FOOTAGE_GAP = 3, 20.0
HOLD, HOLD_FACTS = 6.0, 7.5
TRIED = 3


def applies(prod):
    return str(prod.get("date", "")) >= LIVELY_FROM and not facts_block.is_dd30(prod)


def _n(s):
    return " " + re.sub(r"[^a-z0-9 ]+", " ", str(s).lower().replace("’", "").replace("'", "")).replace("  ", " ").strip() + " "


def _norm(s):
    return re.sub(r"\s+", " ", _n(s))


def held(prod):
    """The page fact the video holds back for the answer beat, or ""."""
    return str((prod.get("loop") or {}).get("held_fact", "")).strip() if applies(prod) else ""


def lead(prod):
    co = prod.get("cold_open") or {}
    return 0.0 if co.get("skip") else float(co.get("secs", 0) or 0)


def footage_short(prod):
    fs = prod.get("footage_short") or {}
    return bool(str(fs.get("why", "")).strip() and len({str(u) for u in fs.get("tried", []) if str(u).startswith("https://")}) >= TRIED)


def production_problems(prod):
    """[errors] before anything is voiced."""
    if not applies(prod): return []
    out, beats = [], prod.get("beats", [])
    ids = [b.get("id") for b in beats]
    lp = prod.get("loop") or {}
    q, a, holds = lp.get("question"), lp.get("answer"), [h for h in lp.get("holds", []) if str(h).strip()]
    if q not in ids or a not in ids or not holds:
        out.append('no open loop: add "loop": {"question": <beat id>, "answer": <beat id>, "holds": [the words only the answer may say]}')
    else:
        qi, ai = ids.index(q), ids.index(a)
        if "?" not in str(beats[qi].get("line", "")): out.append(f'loop.question: beat {q} asks nothing (its line needs a "?")')
        if ai <= qi: out.append(f"loop.answer: beat {a} comes before the question (beat {q})")
        words = lambda b: [("line", b.get("line", ""))] + [(k, it[k]) for it in b.get("show", []) for k in ("strip", "quote", "stat", "label", "cite") if it.get(k)]
        for h in holds:
            if not any(_norm(h) in _norm(t) for _, t in words(beats[ai])): out.append(f'loop.holds: the answer beat {a} never says "{h}"')
            for b in beats[:ai]:
                for k, t in words(b):
                    if _norm(h) in _norm(t): out.append(f'beat {b["id"]} {k} gives the answer away ("{h}") before beat {a}' + ("; if it is a Just the facts line, name it as loop.held_fact" if b["id"] == "facts" and k == "quote" else ""))
        hf = held(prod)
        if hf:
            if not any(_norm(h) in _norm(hf) for h in holds): out.append("loop.held_fact is not the answer: it says none of loop.holds")
            if not any(it.get("quote") and _norm(it["quote"]) in _norm(hf) for it in beats[ai].get("show", [])): out.append(f"loop.held_fact is dropped from the facts card, so the answer beat {a} must quote it on screen, word for word")
    F = prod.get("footage") or {}
    shots = [(F.get(b["bite"], {}), 0) for b in beats if b.get("bite")] + [(F.get(it["v"], {}), it.get("from", 0)) for b in beats for it in b.get("show", []) if it.get("v") and not it.get("band")]
    n = len({(c.get("clip"), round(float(c.get("start") or 0) + float(frm or 0), 1)) for c, frm in shots if not footage.is_photo(c)})  # the same shot shown twice counts once
    if prod.get("footage_short"):
        if not footage_short(prod): out.append(f'footage_short needs "why" and "tried", the {TRIED}+ https pages searched for footage')
    else:
        if n < RETURNS: out.append(f"real footage comes back {n} times after the cold open (needs {RETURNS} different shots): add sound clips (bite beats) and silent footage (v items), or footage_short when there is none")
        if not any(b.get("bite") for b in beats): out.append("no sound clip after the cold open: let a person in the story speak once in the middle (a bite beat)")
    return out


def pictures(tl):
    """[(start, end, what)] of what fills the screen, in order: footage covers cards; a new card, facts screen or payoff is a new picture."""
    clips = sorted((it["tin"], it["tout"], it["name"]) for b in tl["beats"] for it in b["items"] if it["kind"] == "clip")
    over = lambda t: any(a - 1e-6 <= t < z - 1e-6 for a, z, _ in clips)
    marks = [(0.0, "title")]
    for b in tl["beats"]:
        for it in b["items"]:
            if it["kind"] not in ("clip", "band") and not over(it["tin"]): marks.append((it["tin"], f"{b['id']} {'facts screen' if b['id'] == 'facts' else it.get('name') or it['kind']}"))
    for a, z, n in clips:
        marks += [(a, f"footage {n}"), (z, "after " + n)]
    for k in ("payoff", "echo"):
        if tl.get(k): marks.append((tl[k]["tin"], k))
    end = tl["signoff"]["start"]
    marks = sorted({round(t, 2): w for t, w in sorted(marks, reverse=True)}.items())
    marks = [m for m in marks if m[0] < end - 0.05]
    return [(t, marks[i + 1][0] if i + 1 < len(marks) else end, w) for i, (t, w) in enumerate(marks)]


def timeline_problems(prod, tl):
    """[errors] on the finished plan, before render."""
    if not applies(prod): return []
    out, L, segs, total = footage.news_problems(prod, tl), lead(prod), tl["segs"], tl["total"] + lead(prod)
    lp = prod.get("loop") or {}
    if lp.get("question") in segs:
        at = segs[lp["question"]]["vs"] + L
        if at > QUESTION_BY: out.append(f"the open question starts at {at:.1f} s of the finished video, after {QUESTION_BY:.0f} s, where most viewers have left")
    if lp.get("answer") in segs:
        at = segs[lp["answer"]]["start"] + L
        if at < ANSWER_AFTER * total: out.append(f"the answer starts at {at:.1f} s of {total:.1f} s ({at / total:.0%}): hold it past {ANSWER_AFTER:.0%}")
    clips = sorted((it["tin"], it["tout"]) for b in tl["beats"] for it in b["items"] if it["kind"] == "clip" and not it.get("photo"))
    if not footage_short(prod) and clips:
        end, last = tl["signoff"]["start"], tl["opening"]["end"]
        for a, z in clips + [(end, end)]:
            if a - last > FOOTAGE_GAP: out.append(f"{a - last:.1f} s without footage from {last:.1f} s of the body (limit {FOOTAGE_GAP:.0f} s): bring a clip back there")
            last = max(last, z)
        if clips[-1][0] + L < total / 2: out.append("no footage in the second half of the video")
    for a, z, what in pictures(tl):
        cap = HOLD_FACTS if "facts screen" in what else HOLD
        if a >= tl["opening"]["end"] - 0.05 and z - a > cap + 0.05: out.append(f"one picture ({what}) holds {z - a:.1f} s from {a:.1f} s (limit {cap} s): give the next line its own picture")
    return out


def fallback_line(prod):
    if not applies(prod) or not footage_short(prod): return ""
    fs = prod["footage_short"]
    return f'FALLBACK: footage does not come back through the video because {fs["why"].rstrip(".")} (searched {len(fs["tried"])} pages)'
