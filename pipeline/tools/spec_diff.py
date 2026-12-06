#!/usr/bin/env python3
"""Pre-render gate for a LITMUS Short: diff a new spec against the approved reference spec, key by key (2026-12-03, litmus2-5f,
after Max on the Warren/Kennedy v1 defects: "jesus thes are amateur mistakes").

A new Short starts as a COPY of the reference (today huang/spec-v10c.json). Only CONTENT fields may change freely. Every other
difference must be listed in the new spec's "deviations" map ({"<dotted.path>": "<reason>"}) or this exits 1 and the render is refused.

Checks:
  1. Structure: every non-content key, added, removed or changed, needs a deviation (template, tagDelay, card, endcard, hold, voice
     keys other than the clip's in/out, a line or report key the reference does not carry, ...).
  2. Sources: target.source, report.run, and a voice.cut_note must exist and name files.
  3. Speaker labels match the reference style (plain names: "Tim Scott", never "Sen. John Kennedy (R-La.)").
  4. Window: every caption and tag sits inside voice.start..voice.end; every tag's words are in its line's text; report.hottest.text
     is a line in the Short; target.from_at (the time of the line the "made smaller" text came from) is inside the window, or
     target.scope is "answer" (a label read from the whole answer, as in the Huang Short; every line is already window-checked).
  Limit: it cannot see a move tag the builder never wrote (Warren v1 `moves: []`); the auditor's check 5 still covers that.
  5. --long-group G (a cutdown from the long-form): style, heat, band and the five dims must equal huang-long/render/report_cards.py
     data(G), the code that draws the long-form card, never a sibling verdict run; report.moves must equal the move tags on the lines.
Usage: spec_diff.py <reference.json> <new.json> [--long-group <group>]     exit 0 = PASS, 1 = FAIL, 2 = usage
"""
import os, json, re, sys, argparse

CONTENT_TOP = {"lines", "asked", "target", "report", "speaker", "occasion", "source_line", "deviations", "reference_note"}
CONTENT_VOICE = {"file", "video", "start", "end", "fade_out", "cut_note"}   # fade_out is content only when a cut needs it; see below
EXEMPT = {"endcard.note"}
TOL = 0.05

ap = argparse.ArgumentParser()
ap.add_argument("ref"); ap.add_argument("new"); ap.add_argument("--long-group")
a = ap.parse_args()
R = json.load(open(a.ref)); N = json.load(open(a.new))
dev = N.get("deviations", {}) or {}
used_dev = set()
fails, notes = [], []

def need(path, what):
    if path in dev and str(dev[path]).strip():
        used_dev.add(path); notes.append(f"justified  {path}: {what}  -- {dev[path]}")
    else:
        fails.append(f"UNJUSTIFIED {path}: {what}")

def walk(r, n, path):
    if path in EXEMPT: return
    if isinstance(r, dict) and isinstance(n, dict):
        for k in sorted(set(r) | set(n)):
            p = f"{path}.{k}" if path else k
            if k not in n: need(p, "missing (reference has it)")
            elif k not in r: need(p, f"added: {json.dumps(n[k])[:80]}")
            else: walk(r[k], n[k], p)
    elif r != n:
        need(path, f"{json.dumps(r)[:60]} -> {json.dumps(n)[:60]}")

# 1. structure
for k in sorted(set(R) | set(N)):
    if k in CONTENT_TOP: continue
    if k == "voice":
        rv, nv = R.get("voice", {}), N.get("voice", {})
        for vk in sorted(set(rv) | set(nv)):
            if vk in CONTENT_VOICE - {"fade_out"}: continue
            if vk == "fade_out":
                if nv.get("fade_out", 0.15) != rv.get("fade_out", 0.15) and "voice.fade_out" not in dev:
                    notes.append(f"note       voice.fade_out {rv.get('fade_out')} -> {nv.get('fade_out', 'default 0.15')} (set by the cut; list it in deviations if it is not a cut_spec fade)")
                continue
            walk(rv.get(vk), nv.get(vk), f"voice.{vk}") if vk in rv and vk in nv else need(f"voice.{vk}", "added" if vk in nv else "missing")
        continue
    if k not in N: need(k, "missing"); continue
    if k not in R: need(k, f"added: {json.dumps(N[k])[:80]}"); continue
    walk(R[k], N[k], k)
ref_line_keys = set().union(*(set(l) for l in R["lines"]))
new_line_keys = set().union(*(set(l) for l in N["lines"]))
for k in sorted(new_line_keys - ref_line_keys): need(f"lines[].{k}", "line key the reference does not carry")
for k in sorted({"at", "until", "speaker", "text"} - new_line_keys): fails.append(f"MISSING     lines[].{k}")
for k in sorted(set(R["report"]) ^ set(N["report"])):
    need(f"report.{k}", "added" if k in N["report"] else "missing")

# 2. sources
if not str(N.get("target", {}).get("source", "")).strip(): fails.append("NO SOURCE   target.source must name the file the 'made smaller' text came from")
if not N.get("report", {}).get("run"): fails.append("NO SOURCE   report.run must name the files every card number came from")
if not str(N.get("voice", {}).get("cut_note", "")).strip(): fails.append("NO SOURCE   voice.cut_note must give the hearing in/out times")

# 3. speaker labels
ref_style = all(re.fullmatch(r"[A-Z][\w.'’-]*(?: [A-Z][\w.'’-]*)+", l["speaker"]) and not re.match(r"(Sen|Rep|Mr|Ms|Mrs|Dr)\.? ", l["speaker"]) for l in R["lines"])
for sp in sorted({l["speaker"] for l in N["lines"]}):
    bad = re.search(r"[()]|^(Sen|Senator|Rep|Mr|Ms|Mrs|Dr)\.? ", sp)
    if ref_style and bad: fails.append(f"LABEL       speaker {sp!r} does not match the reference's plain-name style (e.g. {R['lines'][0]['speaker']!r})")

# 4. window
v0, v1 = N["voice"]["start"], N["voice"]["end"]
lo, hi = 0.0, (v1 - v0) + TOL      # line times are clip time measured from voice.start in every spec built so far
for i, l in enumerate(N["lines"]):
    if l["at"] < lo - TOL or l["until"] > hi + 2.0:
        fails.append(f"WINDOW      line {i} at {l['at']}..{l['until']} outside 0..{round(hi, 2)} ({l['text'][:50]!r})")
    t = l.get("tag")
    if t and t.get("words") and t["words"].lower() not in l["text"].lower():
        fails.append(f"TAG         line {i} tag words {t['words']!r} are not in its text")
texts = [l["text"] for l in N["lines"]]
hot = N["report"].get("hottest", {}).get("text")
if hot and hot not in texts: fails.append(f"WINDOW      report.hottest.text is not a line in this Short: {hot[:60]!r}")
fa = N.get("target", {}).get("from_at")
if N.get("target", {}).get("scope") == "answer":
    notes.append("window     target.scope 'answer': the label reads the whole answer, and every line passed the window check above")
elif fa is None: need("target.from_at", "no time given for the line the 'made smaller' text came from (cannot prove it is inside the window)")
elif not (lo - TOL <= fa <= hi): fails.append(f"WINDOW      target.from_at {fa} is outside the Short's window 0..{round(hi, 2)}")

# 5. long-form trace
if a.long_group:
    sys.path.insert(0, os.environ.get("LONG_RENDER_DIR", "/Users/maxsheahan/litmus-shorts-work/huang-long/render")); import report_cards
    D = report_cards.data(a.long_group); V = D["v"]; rp = N["report"]
    for name, got, want in (("style", rp.get("style"), D["style"]), ("heat", rp.get("heat"), V["score"]), ("band", rp.get("band"), V["band"])):
        if got != want: fails.append(f"TRACE       report.{name} {got!r} != report_cards.data({a.long_group}) {want!r}")
    dims = {d[0]: d[2] for d in rp.get("dims", [])}
    for k, want in V["dims"].items():
        if dims.get(k) != want: fails.append(f"TRACE       report.dims.{k} {dims.get(k)!r} != long-form card {want!r} (verdict file {V.get('_file')})")
    tagged = {}
    for l in N["lines"]:
        t = l.get("tag")
        if t and t.get("kind") == "move": tagged[t["label"]] = tagged.get(t["label"], 0) + 1
    shown = {m["label"]: m["n"] for m in rp.get("moves", [])}
    if shown != tagged: fails.append(f"TRACE       report.moves {shown} != move tags on the Short's lines {tagged}")
    notes.append(f"trace      long-form {a.long_group}: style/heat/band/dims checked against report_cards.data (verdict {V.get('_file')})")

for p in sorted(set(dev) - used_dev - {"voice.fade_out"}):
    notes.append(f"unused     deviations[{p!r}] (nothing differs there; remove it)")
print(f"spec_diff: {a.new} against {a.ref}")
for n in notes: print("  " + n)
for f in fails: print("  " + f)
print(("FAIL" if fails else "PASS") + f": {len(fails)} unjustified or failing, {len(used_dev)} justified")
sys.exit(1 if fails else 0)
