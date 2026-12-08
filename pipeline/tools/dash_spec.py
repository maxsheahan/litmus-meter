#!/usr/bin/env python3
"""Turn a Producer spec (template-meter19 shape, one exchange) into a NEW-DASHBOARD spec (template-meter64: the countdown's
published dashboard, YouTube 43KQipUa_Cc, plus a one-column report card).

The new dashboard's parts (call box, needle resting inside its call's colored arc, duck gray-out, talk bounce driven by the
speech envelope) only switch on in segment mode, so the exchange is written as ONE segment (clips[].seg = 1). Nothing is
scored here: every call, heat, tag and verdict is copied from the input spec, which copied them from the three meter runs.

usage: dash_spec.py <spec-vN.json> <people.json> <out.json> --words <whisper -ml 1 json, clip time> --venue "Senate Banking" --date "Dec. 3"
       [--page2-at <s after close>]

people.json, one entry per speaker on screen (Max 2026-12-07: elected speakers carry party and state on screen; checked on an
official page, and the page goes in "source"):
  {"Jim Banks": {"name": "Sen. Jim Banks", "role": "Senator", "party_state": "R-Ind.", "elected": true, "source": "https://www.banks.senate.gov/"},
   "Jensen Huang": {"name": "Jensen Huang", "role": "Nvidia CEO", "elected": false, "source": "..."}}
Exit 2 on bad input, including an elected speaker with no party_state.
"""
import argparse, json, math, re, subprocess, sys, os

FALLACIES = {"Ad hominem", "Appeal to fear", "Straw man", "False dilemma", "Slippery slope", "Whataboutism", "Bandwagon",
             "Unsupported superlative", "Poisoning the well", "Cherry-picking", "Anecdote as evidence", "Red herring"}  # server/labels.ts
MOVE_DEF = {"Selective answer": "Answers a narrower question than the one asked."}
MARK_MAX_WORDS = 4      # the countdown's underlines ran 2-3 words; short-check item 6: at most 50% of a sentence
WORD_SLACK = 1.5        # whisper -ml 1 word offsets run up to ~1 s off the caption times on a hearing clip; fix_marks.py corrects them
SHARE_MAX = 0.25        # short-check item 6: at most 25% of the answer's words underlined
CALL_EARLY = 1.0        # a call lands at least this long before the close, so the box and the needle settle on the full count
CHIP_AFTER = 0.3        # short-check item 40: chips >= 0.3 s apart from anything landing on the same words
ENV_FPS = 15  # the countdown's spec.env: RMS per 1/15 s of the voice file, (dB + 45) / 25 * 9 clipped 0-9


def die(msg):
    print("dash_spec: " + msg, file=sys.stderr); sys.exit(2)


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def word_tokens(path):
    d = json.load(open(path))
    out = []
    for seg in d.get("transcription", []):
        t = seg.get("text", "").strip()
        if not t or "offsets" not in seg:
            continue
        for piece in t.split():
            n = norm(piece)
            if n:
                out.append((n, seg["offsets"]["from"] / 1000.0, seg["offsets"]["to"] / 1000.0))
    return out


def find_words(tokens, words, lo, hi):
    """First run of tokens inside [lo, hi] s that spells `words`; returns (at0, at1) or None."""
    want = [norm(w) for w in words.split() if norm(w)]
    if not want:
        return None
    for i in range(len(tokens)):
        if tokens[i][1] < lo - WORD_SLACK or tokens[i][1] > hi + WORD_SLACK:
            continue
        if [t[0] for t in tokens[i:i + len(want)]] == want:
            return round(tokens[i][1], 3), round(tokens[i + len(want) - 1][2], 3)
    return None


def envelope(path, seconds):
    """0-9 per 1/15 s of the voice file, from 16 kHz mono RMS (the countdown's env formula)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-t", f"{seconds:.3f}", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    import array
    a = array.array("h"); a.frombytes(raw)
    step = 16000 // ENV_FPS
    out = []
    for k in range(0, len(a), step):
        w = a[k:k + step]
        if not w:
            break
        rms = math.sqrt(sum(x * x for x in w) / len(w)) / 32768.0
        db = 20 * math.log10(rms) if rms > 0 else -120
        out.append(str(int(max(0, min(9, round((db + 45) / 25 * 9))))))
    return "".join(out)


def trunc(s, n=6):
    w = s.split()
    return s if len(w) <= n else " ".join(w[:n]).rstrip(",;:.") + "…"


def who_line(p, venue, date):
    bits = [f"<b>{p['name']}</b>"]
    if p.get("elected"):
        bits.append(p["party_state"])
    elif p.get("role"):
        bits.append(p["role"])
    bits += [venue, date]
    return " · ".join(bits)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("people"); ap.add_argument("out")
    ap.add_argument("--words", required=True); ap.add_argument("--venue", required=True); ap.add_argument("--date", required=True)
    ap.add_argument("--page2-at", type=float, default=None, help="seconds after close when the card's second page comes up (default: half the hold)")
    ap.add_argument("--template", default="template-meter64.html")
    ap.add_argument("--chips", choices=["key", "line"], default="key", help="key: one chip row per answer (countdown model); line: each line its own badge and chips")
    ap.add_argument("--notes", help="optional JSON {line index: note} in plain words, written by the Producer; overrides the tag-label note")
    a = ap.parse_args()

    s = json.load(open(a.spec)); people = json.load(open(a.people))
    spec_dir = os.path.dirname(os.path.abspath(a.spec))
    lines = s.get("lines") or die("spec has no lines")
    rep = s.get("report") or die("spec has no report (run verdict3.py and build_spec.py first)")
    answer = [l for l in lines if l.get("call")]
    if not answer:
        die("no scored line (no line carries a call)")
    answerer = answer[0]["speaker"]
    if any(l["speaker"] != answerer for l in answer):
        die("scored lines name more than one speaker; this tool renders one answerer")
    askers = [l for l in lines if l["speaker"] != answerer]
    asker = askers[0]["speaker"] if askers else None
    for name in {l["speaker"] for l in lines}:
        p = people.get(name) or die(f"people.json has no entry for {name!r}")
        if p.get("elected") and not p.get("party_state"):
            die(f"{name} is elected but has no party_state (Max 2026-12-07: elected speakers carry party and state on screen)")
        if not p.get("source"):
            die(f"{name}: people.json needs the official page the name, title and party were checked on (source)")
    tokens = word_tokens(a.words)
    notes = {int(k): v for k, v in json.load(open(a.notes)).items()} if a.notes else {}

    out_lines, found, missed, capped, clamped = [], 0, [], [], []
    for i, l in enumerate(lines):
        if l["speaker"] != answerer:
            o = {"speaker": l["speaker"], "text": l["text"], "at": l["at"], "until": l["until"], "claim": False, "heat": 1,
                 "status": "noclaim", "call": None, "tag": None, "question": True}
            if l["at"] > answer[0]["at"]:  # an interjection inside the answer clip shows its own name line (template 50 (13))
                o["who"] = who_line(people[l["speaker"]], a.venue, a.date)
            out_lines.append(o); continue
        o = {"speaker": l["speaker"], "text": l["text"], "at": l["at"], "until": l["until"], "claim": l.get("claim", True),
             "heat": l["heat"], "status": l.get("status", "scored"), "call": l["call"], "tag": None, "id": f"l{i}",
             "appeal": l.get("appeal"), "short": trunc(l["text"]), "why": None, "badge": True, "chips": [],
             "shrank": l.get("shrank"), "grew": l.get("grew"), "use": l.get("use")}
        tag = l.get("tag")
        if tag and tag.get("words"):
            ws = tag["words"].split()
            cap = min(MARK_MAX_WORDS, max(1, len(l["text"].split()) // 2))
            if len(ws) > cap:
                capped.append(f"{tag['words']!r} -> {' '.join(ws[:cap])!r}")
                tag = dict(tag, words=" ".join(ws[:cap]).rstrip(",;:."))
        if tag:
            kind = "fallacy" if tag["label"] in FALLACIES else "move"  # DASHBOARD-BRIEF section 4: fallacy chips are amber
            hit = find_words(tokens, tag.get("words", ""), l["at"], l["until"])
            chip = {"label": tag["label"], "kind": kind, "source": "meter tag, Producer spec " + os.path.basename(a.spec)}
            if hit:
                found += 1
                o["marks"] = [{"words": tag["words"], "at0": hit[0], "at1": hit[1], "kind": "note",
                               "source": "whisper word onsets " + os.path.basename(a.words)}]
                chip["at"] = round(hit[0] + CHIP_AFTER, 3)   # short-check items 7/40: a chip never lands in the note's frame
            elif tag.get("words") and tag["words"].lower() in l["text"].lower():
                missed.append(tag["words"])
                # the template's own character-position timing, written into the spec so short-check measures the same time the
                # template draws (template: t0 = start + 0.1 + dur * a / len, dur = until - at - 0.2)
                pos = l["text"].lower().index(tag["words"].lower()); dur = max(0.5, l["until"] - l["at"] - 0.2); n = len(l["text"])
                at0 = round(l["at"] + 0.1 + dur * pos / n, 3); at1 = round(l["at"] + 0.1 + dur * (pos + len(tag["words"])) / n, 3)
                o["marks"] = [{"words": tag["words"], "at0": at0, "at1": at1, "kind": "note",
                               "source": "character position (whisper did not hear these words; a transcript question for the report)"}]
                chip["at"] = round(at0 + CHIP_AFTER, 3)
            o["chips"].append(chip)
            o["note"] = f"{tag['label']}: “{tag['words']}”" if tag.get("words") else tag["label"]
        if i in notes:
            o["note"] = notes[i]
        out_lines.append(o)

    # the dashboard closes 0.4 s before voice.end (template: close = end - 0.4) and fades from there; a call that lands after
    # that never shows in the call box (proof v5: the box read 5 of 5 while the card read 6 of 6). Land it CALL_EARLY before.
    close_clip = s["voice"]["end"] - 0.4
    for o in out_lines:
        if o.get("call") and o["until"] > close_clip - CALL_EARLY:
            o["call_at"] = round(max(o["at"] + 0.5, close_clip - CALL_EARLY), 3)
            clamped.append(o["text"][:40])
    # underline share: drop the latest marks until at most SHARE_MAX of the answer's words are underlined (the chip stays)
    words_total = sum(len(o["text"].split()) for o in out_lines if o.get("call"))
    dropped = []
    while words_total and sum(len(o["marks"][0]["words"].split()) for o in out_lines if o.get("marks")) / words_total > SHARE_MAX:
        last = [o for o in out_lines if o.get("marks")][-1]
        dropped.append(last["marks"][0]["words"]); last.pop("marks"); last.pop("note", None)
    # one call per segment (the countdown's dashboard): the call box carries the running count, so per-line badges would repeat it;
    # ONE key line holds the chip row for the rest of the answer (template 48 (6)); every other line keeps its call, heat and bar.
    if a.chips == "key":
        calls = [o["call"] for o in out_lines if o.get("call")]
        major = max(set(calls), key=calls.count)
        key = next((o for o in out_lines if o.get("call") == major and o.get("chips")), next(o for o in out_lines if o.get("call") == major))
        labels = []
        for o in out_lines:
            for c in o.get("chips", []):
                if c["label"] not in [x["label"] for x in labels]:
                    labels.append(c)
            if o is not key:
                o["chips"] = []; o["badge"] = False
        key["chips"] = labels; key["key"] = True; key["badge"] = True
    for o in out_lines:
        o.pop("_tagged", None)

    first_q = min([l["at"] for l in out_lines if l.get("question")] or [s["voice"]["start"]])
    a0 = answer[0]["at"]
    clips = []
    if asker:
        clips.append({"at": round(min(first_q, a0) if first_q < a0 else s["voice"]["start"], 4), "seg": 1, "label": "Asked",
                      "asked": s.get("asked", ""), "who": who_line(people[asker], a.venue, a.date), "speaker": asker,
                      "question": True, "answerer": answerer})
    clips.append({"at": round(max(s["voice"]["start"], a0 - 0.04), 4), "seg": 1, "label": "Asked", "asked": s.get("asked", ""),
                  "who": who_line(people[answerer], a.venue, a.date), "speaker": answerer})

    use = rep.get("use", {})
    sp = {"style": rep["style"], "heat": rep["heat"], "band": rep["band"], "dims": rep.get("dims", []),
          "fallacies": [{"name": f.get("name", f) if isinstance(f, dict) else f, "def": "", "words": (f.get("words", "") if isinstance(f, dict) else "")} for f in rep.get("fallacies", [])],
          "moves": [{"label": m["label"], "n": m.get("n", 1), "def": MOVE_DEF.get(m["label"], "")} for m in rep.get("moves", [])],
          "appeals": rep.get("appeals", {"facts": 0, "trust": 0, "emotion": 0}),
          "hottest": {"score": rep.get("hottest", {}).get("score", 0), "short": trunc(rep.get("hottest", {}).get("text", ""), 12)},
          "use": {k: use.get(k, 0) for k in ("numbers", "narrower", "credit", "bigger", "plain")}}
    hold = (s.get("hold") or {}).get("secs", 24.0)
    surname = answerer.split()[-1]
    pa = people[answerer]
    card = {"parts": False, "answers_page": "lines",
            "pages": [{"id": "lines", "title": "Line by line", "at": 0.4, "stagger": 0.6},
                      {"id": "how", "title": f"How {surname} spoke", "at": round(a.page2_at if a.page2_at is not None else hold / 2, 2), "stagger": 0.3}],
            "header": {"label": "Report card", "text": s.get("asked", "")},
            "columns": [{"speaker": answerer, "name": pa["name"], "role": (pa["party_state"] if pa.get("elected") else pa.get("role", ""))}]}

    voice = dict(s["voice"])
    vfile = os.path.join(spec_dir, voice["file"])
    if not os.path.exists(vfile):
        die(f"voice file not found: {vfile}")
    out = {"template": a.template, "kind": "A1", "speaker": s.get("speaker", answerer), "occasion": s.get("occasion", ""),
           "voice": voice, "source_line": s.get("source_line", ""), "tagDelay": s.get("tagDelay", 0.1), "lines": out_lines,
           "clips": clips, "count_segs": [1], "card": card, "report": {"speakers": {answerer: sp}, "run": rep.get("run")},
           "target": s.get("target"), "asked": s.get("asked"), "hold": {"secs": hold}, "endcard": s.get("endcard"),
           "env": {"fps": ENV_FPS, "src": f"{voice['file']} RMS per 1/{ENV_FPS} s, (dB+45)/25*9 clipped 0-9",
                   "v": envelope(vfile, voice["end"] + 1.0)},
           "people": {k: people[k] for k in {l['speaker'] for l in lines}},
           "build_notes": {"from": os.path.basename(a.spec), "tool": "pipeline/tools/dash_spec.py",
                           "marks_timed": found, "marks_by_position": missed, "marks_capped": capped,
                           "marks_dropped_for_share": dropped, "calls_landed_early": clamped, "chips": a.chips},
           "deviations": dict(s.get("deviations") or {}, **{
               "dashboard": "template-meter64 (the countdown's published dashboard + a one-column card); one segment so the call box, needle rest and duck gray-out apply",
               "card": "report card = Line by line + How he spoke; parts off; no Answers row (the always-on pipeline runs no duck reading)"})}
    json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"out": a.out, "lines": len(out_lines), "scored": len(answer), "answerer": answerer, "asker": asker,
                      "marks_timed": found, "marks_by_position": missed, "capped": capped, "dropped": dropped, "env_steps": len(out["env"]["v"])}))


if __name__ == "__main__":
    main()
