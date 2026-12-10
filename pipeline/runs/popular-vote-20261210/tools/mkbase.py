#!/usr/bin/env python3
# Build seg<k>/base-spec.json: captions aligned to whisper word times (words.json), clips per speaking turn.
import json, re, sys
ref = json.load(open("/home/user/litmus-meter/pipeline/reference/spec-reference-v1.json"))
B = ("Richard Blumenthal", "<b>Richard Blumenthal</b> Senator (D-Conn.)")
SEGS = json.load(open(sys.argv[1]))
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower().replace("gonna", "going to"))
for d, S in SEGS.items():
    W = [w for w in json.load(open(f"{d}/words.json"))["transcription"] if norm(w["text"])]
    toks = [(norm(w["text"]), w["offsets"]["from"]/1000, w["offsets"]["to"]/1000) for w in W]
    i = 0; lines = []; A = (S["name"], f"<b>{S['name']}</b> {S['role']}")
    for who, text in S["lines"]:
        ws = [norm(x) for x in text.replace("-", " ").split() if norm(x)]
        # find first word from i, tolerant
        start = None; j = i
        for k, w in enumerate(ws):
            # search next 6 tokens for this word
            hit = next((m for m in range(j, min(j+6, len(toks))) if toks[m][0] == w or toks[m][0].startswith(w[:4])), None)
            if hit is None: continue
            if start is None: start = toks[hit][1]
            j = hit + 1; end = toks[hit][2]
        if start is None: sys.exit(f"{d}: cannot align {text}")
        i = j
        sp = B if who == "B" else A
        lines.append(dict(speaker=sp[0], text=text, at=round(start, 2), until=round(end, 2), who=sp[1]))
    # clips: one per turn
    clips = []
    for l in lines:
        q = l["speaker"] != S["name"]
        if clips and clips[-1]["speaker"] == l["speaker"]: continue
        c = dict(speaker=l["speaker"], at=l["at"] if clips else S["start"], label="Richard Blumenthal", who=l["who"], asked=S["asked"])
        if q: c.update(question=True, answerer=S["name"])
        clips.append(c)
    ci = 0
    for l in lines:
        if l["speaker"] == S["name"]:
            ci += 1; l["id"] = f"{S['group']}-c{ci}"; l["chips"] = []; l["short"] = S["shorts"][ci-1]
    s = dict(template="template-meter66.html", speaker=S["name"], occasion="Senate Homeland Security Committee hearing · Nov. 19, 2026",
        voice=dict(file="clip.mp4", video="clip.mp4", start=S["start"], end=S["end"], fade_out=0.04, cut_note=S["cut_note"]),
        source_line="Video and audio: U.S. Senate Committee on Homeland Security and Governmental Affairs, hearing of November 19, 2026. Scored by the LITMUS meter on December 10.",
        tagDelay=ref["tagDelay"], lines=lines,
        card=dict(pages=[{"id": "lines", "title": "Line by line", "at": 0.0}], columns=[dict(speaker=S["name"], name=S["name"], role=S["role"], answers=dict(ducked=S["ducked"], asked=S["claims"]))],
                  verdict={}, receipts={S["name"]: []}, header=dict(label="Richard Blumenthal", text=S["asked"]), answers_page="lines", parts=False, moves=False, lean=False, noUse=True, gap=28),
        endcard=dict(ref["endcard"]), hold=dict(ref["hold"]), reference_note="Built from pipeline/reference/spec-reference-v1.json for a kind C segment (popular-vote-20261210).",
        clips=clips, answer_row=dict(ducked=S["ducked"], answered=[]))
    s["deviations"] = {"clips": "one clip per speaking turn: the senator's interjections sit under his own name line", "card": "segment of a kind C compilation: no report card is shown; compile_spec.py draws the verdict card",
        "lines[].who": "v63+ structure", "lines[].id": "v63+ structure", "lines[].short": "v63+ structure", "answer_row": "D1 duck reading", "template": "template-meter66.html (yosemite branch tip)"}
    json.dump(s, open(f"{d}/base-spec.json", "w"), indent=1)
    print(d, [(l["speaker"][:5], l["at"], l["until"], l["text"][:30]) for l in lines])
