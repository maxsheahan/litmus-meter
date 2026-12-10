#!/usr/bin/env python3
# After build_spec.py: kind C deviations, target, duck chip (gonzalez-c2). Usage: post.py <seg-dir>
import json, sys
d = sys.argv[1]; p = f"{d}/spec-v1.json"; s = json.load(open(p)); dv = s["deviations"]; dv.pop("card", None)
CARD = "template-meter63+ card structure; a kind C segment's card is never shown (compile_spec.py draws the verdict card)"
for k in ("answers_page", "columns", "header", "pages", "parts", "receipts", "verdict"): dv[f"card.{k}"] = CARD
dv["card.lean"] = dv["card.moves"] = "kind C segment: no report card"
dv["hold.secs"] = "kind C segment: no report card hold; compile_spec.py sets the slate"
dv["lines[].marks"] = "step 5a underlines (add_marks.py, picks.json)"
dv["lines[].cont"] = "a claim longer than about 6 s is shown as continuation captions (template cont lines: same id, cont: true), cut at word times from words.json; the claim and its call are unchanged"
dv["report.speakers"] = "template-meter63+ structure"
dv["lines[].full_text"] = "the whole claim, kept on the first caption of a split claim (the meter scored this text)"
ducked = {l["id"] for l in json.load(open(f"{d}/duck-out/ducked.json")) if l.get("label") == "Ducked"}
n = 0
for l in s["lines"]:
    if l.get("id") and l["id"].rsplit("-c", 1)[0] + "-" + l["id"].rsplit("-c", 1)[1] in ducked:
        l.setdefault("chips", []).append({"kind": "duck", "label": "Ducked the question", "source": "D1 duck reading"}); n += 1
dv["lines[].chips"] = f"D1 duck reading: {n} Ducked line(s) carry the duck chip" if n else "D1 duck reading: no line Ducked, so every chips list is empty"
s["answer_row"] = {"ducked": n, "answered": []}
s["target"] = {"smaller": None, "source": "calls-3run.json and video-readings.json: no line shrinks in 3 of 3 runs, so there is no 'made smaller' text", "scope": "answer"}
json.dump(s, open(p, "w"), indent=1); print(d, "ducks", n)
