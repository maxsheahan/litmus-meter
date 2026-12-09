#!/usr/bin/env python3
"""Build a meter Short's spec from ONE scoring run (Max, 2026-11-30: one run feeds the Short and the /method page).
Usage: build_spec.py <base-spec.json> <dial.json> <readings.json> <verdict.json> <out.json> --asked "..." [--speaker-key PREFIX]
base-spec supplies captions, timings, voice, speaker and occasion; every score comes from the three run files.
Rulings applied: line call = dial downplaying OR shrinks (11-21); count claims only (11-30); card fallacies = the verdict's
scored list only, and a live fallacy tag the verdict did not count is dropped (11-30); parts shown after their floors."""
import json, sys, argparse
ap = argparse.ArgumentParser(); [ap.add_argument(a) for a in ("base", "dial", "readings", "verdict", "out")]
ap.add_argument("--asked", required=True); ap.add_argument("--key", default="hassett-inflation-video-")
ap.add_argument("--drop-tag", action="append", default=[], help="a move label that does not fit its words; dropped from live tags and card (Max, 2026-11-30)")
ap.add_argument("--hold-still", type=float, default=12.0, help="seconds the finished card holds still (Max, 2026-11-30: 12)")
a = ap.parse_args()
s = json.load(open(a.base)); D = json.load(open(a.dial))["lines"]; RD = json.load(open(a.readings))["lines"]; V = json.load(open(a.verdict))
v = V["verdict"]
FLOOR_PARTS = {"one-sided on a contested claim": "sourcing", "loaded framing": "framing", "alarm before facts": "structure"}
scored = {f["name"] for f in v.get("fallacies", [])}
k = 0; problems = []
for l in s["lines"]:
    for f in ("dial", "call", "shrank", "tag", "heat", "status", "claim", "grew"): l.pop(f, None)
    if l["speaker"] != s["speaker"]: continue
    k += 1; key = f"{a.key}{k}"; r = D[key]; rr = RD.get(key, {})
    if r["text"].split()[-1].strip(".,") != l["text"].split()[-1].strip(".,"): problems.append(f"{key}: caption/run text differ")
    claim = r["status"] == "scored"
    l["claim"] = claim; l["heat"] = r["score"]; l["status"] = r["status"]
    sh = rr.get("shrinks") is True
    l["call"] = ("downplaying" if (r["dial"] == "downplaying" or sh) else r["dial"]) if claim else None
    l["shrank"] = rr.get("shrinks_what") if (claim and sh) else None
    l["grew"] = rr.get("inflates_what") if (claim and rr.get("inflates")) else None
    dd = [d for d in (r.get("device_detail") or []) if (d["kind"] == "move" or d["label"] in scored) and d["label"] not in a.drop_tag]
    dd.sort(key=lambda d: d["kind"] != "fallacy"); l["tag"] = dd[0] if (dd and claim) else None
    l["appeal"] = r.get("appeal")
    # what he did with the claim (Max, 2026-11-30: "it says he relies on facts but that undersells what he does with them"):
    # the dial's own move per claim, not the stricter device labeler
    l["use"] = (("narrower" if r.get("move") in ("selective_answer", "both") else "credit" if r.get("move") == "comfort_or_credit" else "narrower")
                if r["dial"] == "downplaying" else "bigger" if r["dial"] == "overplaying" else "plain") if claim else None
if k != len([x for x in D]): problems.append(f"speaker lines {k} != run lines {len(D)}")
spk = [l for l in s["lines"] if l.get("claim")]
hot = max(spk, key=lambda l: l["heat"])
moves = {}
for l in s["lines"]:
    if l.get("tag") and l["tag"]["kind"] == "move": moves[l["tag"]["label"]] = moves.get(l["tag"]["label"], 0) + 1
raised_parts = {FLOOR_PARTS[x] for x in v["raised"] if x in FLOOR_PARTS} | ({"fallacies"} if any("fallac" in x for x in v["raised"]) else set())
dn = dict(v["dims"])
# Verdicts made before 2026-11-30 carry pre-floor parts; apply the meter's floors (server/verdict.ts computeVerdict:
# flag floors 3.0, fallacy floor 2.5 / 3.2 / 4.0 by count). Idempotent on post-floor dims.
for x in v["raised"]:
    if x in FLOOR_PARTS: dn[FLOOR_PARTS[x]] = max(dn[FLOOR_PARTS[x]], 3.0)
fc = len(v.get("fallacies", [])); ff = 0 if fc == 0 else 2.5 if fc == 1 else 3.2 if fc == 2 else 4.0
dn["fallacies"] = max(dn["fallacies"], ff)
NAMES = [("framing", "How he framed it"), ("language", "Loaded words"), ("sourcing", "One-sided"), ("fallacies", "Faulty reasoning"), ("structure", "Built for effect")]
s["asked"] = a.asked
s["report"] = dict(
    style=V["style_name"], heat=v["score"], band=v["band"],
    dims=[[n, q, dn[n], n in raised_parts] for n, q in NAMES],
    fallacies=[dict(name=f["name"], words=f["words"], def_=f["def"]) for f in v.get("fallacies", [])],
    moves=sorted([dict(label=m, n=n) for m, n in moves.items()], key=lambda m: -m["n"]),
    appeals=dict(facts=sum(l.get("appeal") == "logos" for l in spk), trust=sum(l.get("appeal") == "ethos" for l in spk), emotion=sum(l.get("appeal") == "pathos" for l in spk)),
    hottest=dict(score=hot["heat"], text=hot["text"]),
    use=dict(numbers=sum(l.get("appeal") == "logos" for l in spk), narrower=sum(l.get("use") == "narrower" for l in spk),
             credit=sum(l.get("use") == "credit" for l in spk), bigger=sum(l.get("use") == "bigger" for l in spk), plain=sum(l.get("use") == "plain" for l in spk)),
    run=dict(dial=a.dial, readings=a.readings, verdict=a.verdict))
# Shorts carry five-word definitions (Max, 2026-11-30, "Hold longer + trim"); the site keeps the full FALLACY_DEF text.
SHORT_DEF = {"Cherry-picking": "Keeps only the helpful numbers.", "Red herring": "Swaps in an easier question.", "Unsupported superlative": "A 'most ever' left unchecked.",
  "Ad hominem": "Attacks the person instead.", "Appeal to fear": "Threat in place of evidence.", "Straw man": "Answers a weaker version.",
  "False dilemma": "Only two choices offered.", "Slippery slope": "One step to catastrophe.", "Whataboutism": "Points at someone else.",
  "Bandwagon": "True because everyone believes.", "Poisoning the well": "Discredits the source first.", "Anecdote as evidence": "One story as proof."}
for f in s["report"]["fallacies"]:
    f.pop("def_", None)
    if f["name"] not in SHORT_DEF: problems.append(f"no short definition for {f['name']}")
    f["def"] = SHORT_DEF.get(f["name"], "")
# hold = card build (five beats) + the still time
s["hold"] = {"secs": round(0.2 + 5 * 1.1 + 0.5 + a.hold_still, 2)}
# floored dims check: the five parts must reproduce the score
b = (2 * dn["framing"] + 2 * dn["language"] + dn["sourcing"] + dn["fallacies"] + dn["structure"]) / 7
if abs(round(b, 1) - v["score"]) > 0.05: problems.append(f"parts give {b:.2f}, score {v['score']}: dims are pre-floor?")
# Cap per-sentence underline at 50% (Max, 2026-12-09: "71 percent is way too high. we have rules for a reason.")
UL_MAX = 0.50
for l in s["lines"]:
    ms = l.get("marks") or ([l["mark"]] if l.get("mark") else [])
    wc = len(l["text"].split())
    if not wc: continue
    for m in ms:
        mw = m["words"].split()
        if len(mw) / wc > UL_MAX:
            keep = max(1, int(wc * UL_MAX))
            m["words"] = " ".join(mw[-keep:])
json.dump(s, open(a.out, "w"), indent=1)
d = sum(l["call"] == "downplaying" for l in spk)
print(f"count {d} of {len(spk)} claims; heat {v['score']} {v['band']}; fallacies {[f['name'] for f in v['fallacies']]}; moves {moves}; hottest {hot['heat']}")
print("PROBLEMS:" if problems else "no problems", *problems, sep="\n  ")
sys.exit(1 if problems else 0)
