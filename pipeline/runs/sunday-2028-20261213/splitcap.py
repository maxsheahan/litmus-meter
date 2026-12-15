"""Split long captions into timed chunks (template lines[].cont): same claim, same call; the head keeps id, marks and call.
Chunk starts are whisper word starts on the final clip (raimondo/words.json), each inside a measured pause."""
import json, copy, sys
seg = sys.argv[1]
SPLITS = {"raimondo": {"raise-1": [(11.74, "and I'm obsessed")], "raise-3": [(30.48, "and I'm gonna do"), (34.58, "and make sure")]}}
p = f"{seg}/spec-v1.json"; s = json.load(open(p)); out = []
for l in s["lines"]:
    sp = SPLITS[seg].get(l.get("id")) if not l.get("cont") else None
    if not sp: out.append(l); continue
    text = l["text"]; cuts = []
    for t, w in sp:
        i = text.find(w); assert i > 0, (l["id"], w); cuts.append((t, i))
    pieces = []; prev_i, prev_t = 0, l["at"]
    for t, i in cuts: pieces.append((prev_t, t, text[prev_i:i].strip())); prev_i, prev_t = i, t
    pieces.append((prev_t, l["until"], text[prev_i:].strip()))
    for k, (a, b, tx) in enumerate(pieces):
        c = copy.deepcopy(l); c["text"] = tx; c["at"] = a; c["until"] = round(b - 0.06, 2) if k < len(pieces) - 1 else b
        if k: c["cont"] = True; c["chips"] = []; c.pop("tag", None)
        ms = [m for m in l.get("marks", []) if m["words"].lower() in tx.lower()]
        if ms: c["marks"] = ms
        else: c.pop("marks", None)
        out.append(c)
s["lines"] = out
h = s.get("report", {}).get("hottest")
if h and h.get("text") and not any(l["text"] == h["text"] for l in out):
    h["text"] = next(l["text"] for l in out if l.get("id") and not l.get("cont") and h["text"].startswith(l["text"]))
s["deviations"]["lines[].cont"] = "long answer captions split into timed chunks of one claim (splitcap.py) so the caption stays clear of the name line"
json.dump(s, open(p, "w"), indent=1, ensure_ascii=False)
print(seg, [ (l.get('id'), l.get('cont',False), l['at'], l['until'], l['text'][:40]) for l in out if l.get('id')])
