#!/usr/bin/env python3
# Build seg-*/base-spec.json for the juvenile-sentences many-answers Short (adapted from popular-vote-20261210 tools/mkbase.py):
# captions aligned to whisper word times (words.json), one clip per speaking turn.
import json, re, sys
ref = json.load(open("/home/user/litmus-meter/pipeline/reference/spec-reference-v1.json"))
SEGS = json.load(open(sys.argv[1])); ASKED = sys.argv[2]
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
for d, S in SEGS.items():
    W = [w for w in json.load(open(f"{d}/words.json"))["transcription"] if norm(w["text"])]
    toks = [(norm(w["text"]), w["offsets"]["from"]/1000, w["offsets"]["to"]/1000) for w in W]
    i = 0; lines = []; A = (S["name"], f"<b>{S['name']}</b> {S['role']}")
    B = (S["asker"][0], f"<b>{S['asker'][0]}</b> {S['asker'][1]}") if S["asker"] else None
    for who, text in S["lines"]:
        ws = [norm(x) for x in text.replace("-", " ").split() if norm(x)]
        start = None; j = i; end = None
        for w in ws:
            hit = next((m for m in range(j, min(j+6, len(toks))) if toks[m][0] == w or toks[m][0].startswith(w[:4]) or w.startswith(toks[m][0][:4])), None)
            if hit is None: continue
            if start is None: start = toks[hit][1]
            j = hit + 1; end = toks[hit][2]
        if start is None: sys.exit(f"{d}: cannot align {text}")
        i = j
        sp = B if who == "B" else A
        lines.append(dict(speaker=sp[0], text=text, at=round(start, 2), until=round(min(end, S["end"]), 2), who=sp[1]))
    label = S["asker"][0] if S["asker"] else S["name"]
    clips = []
    for l in lines:
        if clips and clips[-1]["speaker"] == l["speaker"]: continue
        c = dict(speaker=l["speaker"], at=l["at"] if clips else S["start"], label=label, who=l["who"], asked=ASKED)
        if l["speaker"] != S["name"]: c.update(question=True, answerer=S["name"])
        clips.append(c)
    ci = 0
    for l in lines:
        if l["speaker"] == S["name"]:
            ci += 1; l["id"] = f"{S['group']}-c{ci}"; l["chips"] = []; l["short"] = S["shorts"][ci-1]
    s = dict(template="template-meter66.html", speaker=S["name"], occasion=S["occasion"],
        voice=dict(file="clip.mp4", video="clip.mp4", start=S["start"], end=round(S["end"], 3), fade_out=0.04, cut_note=S["cut_note"]),
        source_line=S["source_line"], tagDelay=ref["tagDelay"], lines=lines,
        card=dict(pages=[{"id": "lines", "title": "Line by line", "at": 0.0}], columns=[dict(speaker=S["name"], name=S["name"], role=S["role"], answers=dict(ducked=S["ducked"], asked=S["claims"]))],
                  verdict={}, receipts={S["name"]: []}, header=dict(label=label, text=ASKED), answers_page="lines", parts=False, moves=False, lean=False, noUse=True, gap=28),
        endcard=dict(ref["endcard"]), hold=dict(ref["hold"]), reference_note="Built from pipeline/reference/spec-reference-v1.json for a kind C segment (juvenile-sentences-many-20261210).",
        clips=clips, answer_row=dict(ducked=S["ducked"], answered=[]))
    s["deviations"] = {"clips": "one clip per speaking turn; a segment with no audible question has a single answer clip", "card": "segment of a kind C compilation: no report card is shown; compile_spec.py draws the verdict card",
        "lines[].who": "v63+ structure", "lines[].id": "v63+ structure", "lines[].short": "v63+ structure", "answer_row": "D1 duck reading", "template": "template-meter66.html (yosemite branch tip)"}
    json.dump(s, open(f"{d}/base-spec.json", "w"), indent=1)
    print(d, [(l["speaker"][:6], l["at"], l["until"], l["text"][:28]) for l in lines])
