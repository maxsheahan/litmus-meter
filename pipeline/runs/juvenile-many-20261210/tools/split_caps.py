#!/usr/bin/env python3
# Split any caption longer than MAX s into continuation lines (template cont: same id, cont: true), at word gaps from words.json,
# preferring a comma or sentence end. Marks go with the piece whose time span holds them. Usage: split_caps.py <seg-dir>
import json, re, sys
MAX = 6.0
d = sys.argv[1]; p = f"{d}/spec-v1.json"; s = json.load(open(p))
W = [(w["text"].strip(), w["offsets"]["from"]/1000, w["offsets"]["to"]/1000) for w in json.load(open(f"{d}/words.json"))["transcription"] if re.search(r"\w", w["text"])]
out = []
for l in s["lines"]:
    if l["until"] - l["at"] <= MAX + 0.5 or l.get("cont"):
        out.append(l); continue
    toks = l["text"].split()
    # times for caption tokens: walk the whisper words inside the line's span in order
    ws = [w for w in W if l["at"] - 0.05 <= w[1] < l["until"]]
    n = min(len(toks), len(ws))
    def nz(x): return re.sub(r"[^a-z0-9]", "", x.lower())
    times = []; j = 0
    for t in toks:   # start time of each caption token, matched in order to the whisper words (tolerant, like mkbase.py)
        hit = next((m for m in range(j, min(j + 6, len(ws))) if nz(ws[m][0]) == nz(t) or nz(ws[m][0])[:4] == nz(t)[:4]), None)
        if hit is None: times.append(times[-1] if times else l["at"]); continue
        times.append(ws[hit][1]); j = hit + 1
    pieces = []; cur = []; t0 = l["at"]
    for i, t in enumerate(toks):
        cur.append(t)
        ti = times[i + 1] if times and i + 1 < len(toks) else l["until"]
        if i + 1 < len(toks) and (ti - t0 >= MAX * 0.55 and re.search(r"[,.;?]$", t) or ti - t0 >= MAX):
            pieces.append((" ".join(cur), t0, ti)); cur = []; t0 = ti
    if cur: pieces.append((" ".join(cur), t0, l["until"]))
    for k, (txt, a, b) in enumerate(pieces):
        if k == 0:
            h = dict(l); h["text"] = txt; h["full_text"] = l["text"]; h["at"] = round(a, 2); h["until"] = round(b, 2)
            h["marks"] = [m for m in l.get("marks", []) if m["at0"] < b]
            out.append(h)
        else:
            c = {k2: l[k2] for k2 in ("speaker", "who", "id") if k2 in l}
            c.update(text=txt, at=round(a, 2), until=round(b, 2), cont=True, chips=[], marks=[m for m in l.get("marks", []) if a <= m["at0"] < b])
            out.append(c)
    print(d, l["id"], [(round(a, 2), round(b, 2), t[:30]) for t, a, b in pieces])
s["lines"] = out
hot = (s.get("report") or {}).get("hottest") or {}
for l in out:   # the report's hottest quote names a caption that is now split: point it at the claim's first caption (kind C shows no report)
    if l.get("full_text") and hot.get("text") == l["full_text"]: hot["text"] = l["text"]
json.dump(s, open(p, "w"), indent=1)
