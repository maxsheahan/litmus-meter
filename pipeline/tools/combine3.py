#!/usr/bin/env python3
"""Combine three local-meter runs of ONE exchange the way the Huang long-form did (huang-long/local/calls-3run.json,
2026-12-03), so a Short and a long-form are counted the same way.

Usage: combine3.py <video-plan.json> <dial1> <dial2> <dial3> <readings1> <readings2> <readings3> <outdir>

Per line (key "<group>-<i+1>"), majority of three runs:
  status   majority; a line that is not "scored" in most runs is "noclaim" and never counted
  score    median of the scored runs
  dial     majority
  call     STRICT rule (Max: "Strict: 40 of 104"): smaller only when the dial majority says downplaying AND the readings
           majority says it shrinks a charge; bigger when the dial majority says overplaying; else straight
Writes, in <outdir>:
  calls-3run.json      the long-form's per-line record (call, call_or, runs_agree, shrinks_what, move)
  video-dial.json      run 1's dial file with score = median and dial forced to agree with the strict call, so
                       build_spec.py (which counts dial downplaying OR shrinks) yields the strict count
  video-readings.json  run 1's readings with shrinks = (call == smaller), shrinks_what from a run that said it shrinks
  video-scored.json    input for verdict-clip.mjs: claim lines only, median score, run 1's reason
"""
import json, os, statistics as st, sys
from collections import Counter

if len(sys.argv) != 9:
    sys.exit(__doc__)
plan_f, *rest = sys.argv[1:]
dial_fs, read_fs, outdir = rest[0:3], rest[3:6], rest[6]
plan = json.load(open(plan_f))
if len(plan) != 1:
    sys.exit(f"one exchange per Short; plan has {len(plan)} groups")
G, texts = plan[0]["group"], plan[0]["lines"]
D = [json.load(open(f)) for f in dial_fs]
R = [json.load(open(f)) for f in read_fs]
DL = [d["lines"] for d in D]
RL = [r["lines"] for r in R]

calls, dial_out, read_out, scored = [], json.loads(json.dumps(D[0])), json.loads(json.dumps(R[0])), []
for i, text in enumerate(texts):
    k = f"{G}-{i + 1}"
    for n, d in enumerate(DL):
        if k not in d:
            sys.exit(f"{dial_fs[n]} has no line {k}")
        if d[k].get("text") != text:
            sys.exit(f"{dial_fs[n]} line {k} text differs from the plan")
    status = Counter(d[k].get("status") for d in DL).most_common(1)[0][0]
    if status != "scored":
        calls.append(dict(index=i, text=text, call="noclaim"))
        continue
    runs = [d[k] for d in DL if d[k].get("status") == "scored"]
    dial = Counter(x.get("dial") for x in runs).most_common(1)[0][0]
    sh = [bool(r.get(k, {}).get("shrinks")) for r in RL]
    inf = [bool(r.get(k, {}).get("inflates")) for r in RL]
    smaj, imaj = sum(sh) >= 2, sum(inf) >= 2
    score = st.median(x["score"] for x in runs)
    call = "bigger" if dial == "overplaying" else ("smaller" if (dial == "downplaying" and smaj) else "straight")
    call_or = "smaller" if (dial == "downplaying" or smaj) else ("bigger" if (dial == "overplaying" or imaj) else "straight")
    whats = [r[k]["shrinks_what"] for r in RL if r.get(k, {}).get("shrinks") and r[k].get("shrinks_what")]
    move = next((d[k].get("move") for d in DL if d[k].get("move")), None)
    agree = sum(1 for n in range(3) if DL[n][k].get("dial") == "downplaying" and sh[n])
    calls.append(dict(index=i, text=text, score=score, dial=dial, shrinks=smaj, inflates=imaj, call_or=call_or, call=call,
                      runs_agree=agree, shrinks_what=whats[0] if whats else "", move=move))
    # the files build_spec.py reads: make its OR rule produce the strict call
    dl = dial_out["lines"][k]
    dl["score"] = score
    dl["dial"] = "downplaying" if call == "smaller" else ("overplaying" if call == "bigger" else "straight")
    rl = read_out["lines"].setdefault(k, {})
    rl["shrinks"] = call == "smaller"
    rl["shrinks_what"] = (whats[0] if whats else "") if call == "smaller" else ""
    first = next(x for x in runs)
    scored.append(dict(seq=i, text=text, score=score, reason=first.get("reason", "median of three runs"), status="scored",
                       devices=first.get("devices", []), appeal=first.get("appeal")))

claims = [c for c in calls if c["call"] != "noclaim"]
summary = dict(claims=len(claims), made_smaller=sum(c["call"] == "smaller" for c in claims),
               made_bigger=sum(c["call"] == "bigger" for c in claims),
               unanimous_smaller=sum(c["call"] == "smaller" and c["runs_agree"] == 3 for c in claims))
os.makedirs(outdir, exist_ok=True)
json.dump({G: dict(lines=calls, **summary)}, open(os.path.join(outdir, "calls-3run.json"), "w"), indent=1)
dial_out["combined_from"] = dial_fs
read_out["combined_from"] = read_fs
json.dump(dial_out, open(os.path.join(outdir, "video-dial.json"), "w"), indent=1)
json.dump(read_out, open(os.path.join(outdir, "video-readings.json"), "w"), indent=1)
json.dump(dict(lines=scored), open(os.path.join(outdir, "video-scored.json"), "w"), indent=1)
print(json.dumps(dict(group=G, **summary)))
