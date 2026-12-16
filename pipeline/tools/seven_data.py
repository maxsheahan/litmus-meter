#!/usr/bin/env python3
"""Build the data for a ONE <EVENT>. SEVEN HEADLINES. video (cards/seven-headlines.html) from the paper's own reading.

Franchise (Max 2026-12-15, after the Dec 12 shutdown video "how 7 outlets told the shutdown deal", which he named
"ONE VOTE. SEVEN HEADLINES."): one event, seven outlets' own headlines, verbatim, each with the LITMUS heat of that
report, calmest first so the video builds to the hottest, then the spread on one scale.

Two inputs:
  story.json  one entry of the built snapshot's `stories`: members with outletName, title, composite, sourceLean,
              howItWasTold. Headlines and heat come from here only, verbatim and mechanically.
  brief.json  {"noun": "vote"            the event in one word: ONE VOTE. / SAME VOTE.
               "event": "..."            one plain sentence of what happened (numbers must be in the story's own text)
               "marks": {"<outlet>": ["words in that outlet's headline to underline"]}
               "sum": "..."              optional closing line under the spread (same number gate)
               "pick": optional, exactly seven: ["<outlet>", ...] or [{"outlet": "...", "title": "<start of that report's
                                         headline>"}] (use titles when the story holds more than one development)
               "arc": [beats, see prompts/seven-headlines.md]
               "beats": {"h3": 8}, "tail": 2.0}

Selection: news reports only, never opinion (Max 2026-12-15); one report per outlet (its hottest); seven outlets exactly. With more
than seven and no "pick", keep the calmest and the hottest, then fill by spreading across heat and lean.
Gates (exit 1, nothing written): fewer than seven scored outlets; a marked word not verbatim in its headline; a number
in event/sum not in the story's event statement or assessment; a heat gap under 1.0 between the calmest
and the hottest (Max 2026-12-15: a narrow gap usually means too few articles); "accurate", "calibrated" or "unproven" anywhere in
the brief; numbering; a headline longer than 26 words (it will not fit one card).

Usage: python3 seven_data.py story.json brief.json out.json
"""
import json, re, sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from story_data import outlet, is_opinion, numbers, BANNED  # noqa: E402

N = 7
MIN_GAP = 1.0  # hottest minus calmest (Max 2026-12-15)
WORD = {"vote": "VOTE", "ruling": "RULING", "speech": "SPEECH", "hearing": "HEARING", "report": "REPORT"}


def opinion(m):
    # story_data.is_opinion plus "A signed column ..." (12-15: an Examiner Washington Secrets column read as news there)
    h = (m.get("howItWasTold") or "").lower()[:60]
    return is_opinion(m) or " column" in h or "opinion" in h


def pick_seven(by, want, members=None):
    if want and isinstance(want[0], dict):
        # exact reports: one development per episode, so name each outlet's report by the start of its headline
        out, miss = [], []
        for w in want:
            m = next((m for m in members if outlet(m["outletName"]) == w["outlet"] and m["title"].startswith(w["title"])), None)
            (out.append(m) if m else miss.append(w))
        return out, miss
    if want:
        miss = [w for w in want if w not in by]
        return [by[w] for w in want if w in by], miss
    items = sorted(by.values(), key=lambda m: m["composite"])
    if len(items) <= N:
        return items, []
    keep = [items[0], items[-1]]
    rest = items[1:-1]
    while len(keep) < N:
        leans = {k.get("sourceLean") for k in keep}
        heats = [k["composite"] for k in keep]
        best = max(rest, key=lambda m: (min(abs(m["composite"] - h) for h in heats) + (0.6 if m.get("sourceLean") not in leans else 0)))
        keep.append(best)
        rest.remove(best)
    return sorted(keep, key=lambda m: m["composite"]), []


def build(story, brief):
    errs = []
    src = " ".join([story.get("eventStatement") or "", (story.get("assessment") or {}).get("text") or ""])
    src_n = {n.replace(",", "") for n in numbers(src)}
    for k in ("event", "sum"):
        s = brief.get(k) or ""
        for n in numbers(s):
            if n.replace(",", "") not in src_n:
                errs.append(f"{k}: number {n!r} is not in the story's event statement or assessment")
    blob = json.dumps(brief).lower()
    for w in BANNED:
        if w in blob:
            errs.append(f"brief uses {w!r}")
    if re.match(r"^\s*(#?\d+[.)]|no\.\s*\d)", brief.get("event", "")):
        errs.append("event: numbered (no numbering outside countdowns)")
    if not brief.get("event"):
        errs.append("event: one plain sentence of what happened")
    noun = (brief.get("noun") or "").strip().upper()
    if not noun or " " in noun:
        errs.append("noun: one word for the event (vote, ruling, speech...)")

    # News reports only (Max 2026-12-15 card): an opinion column is built to run hot, so ending on one makes the news
    # look calm by comparison. Opinion, editorial and column pieces never count toward the seven.
    members = [m for m in story["members"] if isinstance(m.get("composite"), (int, float)) and m.get("title") and not opinion(m)]
    by = {}
    for m in members:
        k = outlet(m["outletName"])
        if k not in by or m["composite"] > by[k]["composite"]:
            by[k] = m
    if len(by) < N:
        errs.append(f"only {len(by)} outlets with a scored news headline (opinion excluded); Seven Headlines needs seven")
        return None, errs
    chosen, miss = pick_seven(by, brief.get("pick"), members)
    if miss:
        errs.append(f"pick: not in the story: {miss}")
    if len(chosen) != N:
        errs.append(f"pick: {len(chosen)} outlets, needs exactly {N}")
    chosen = sorted(chosen, key=lambda m: m["composite"])
    marks = brief.get("marks") or {}
    heads = []
    for m in chosen:
        o = outlet(m["outletName"])
        t = m["title"].strip()
        if len(t.split()) > 26:
            errs.append(f"{o}: headline over 26 words")
        mk = marks.get(o, [])
        for w in mk:
            if w not in t:
                errs.append(f"marks {o}: {w!r} is not in the headline {t!r}")
        heads.append({"outlet": o, "lean": m.get("sourceLean"), "heat": round(float(m["composite"]), 1), "title": t,
                      "mark": mk, "articleId": m.get("articleId"), "url": m.get("url")})
    for o in marks:
        if o not in [h["outlet"] for h in heads]:
            errs.append(f"marks: {o!r} is not one of the seven")
    # Max 2026-12-15: "Check that there is gap in heat. If not I imagine you don't have enough articles." A narrow spread
    # usually means the reading is thin (too few reports fetched), not that the coverage was calm: widen the fetch first.
    if heads and round(heads[-1]["heat"] - heads[0]["heat"], 1) < MIN_GAP:
        errs.append(f"heat gap {heads[0]['heat']} to {heads[-1]['heat']} is under {MIN_GAP}: fetch more reports (wider outlets, "
                    f"opinion) before calling the coverage calm, or pick another story")
    # The arc (Max 2026-12-15, John Oliver): beats the brief writes, every outlet named must be one of the seven, every
    # one of the seven shown at least once, "below" lines verbatim from that report's own text, plain text number-gated.
    arc = brief.get("arc") or []
    names = {h["outlet"]: h for h in heads}
    texts = {outlet(m["outletName"]): " ".join((m.get("excerpt") or {}).get("paragraphs") or []) + " " +
             " ".join(x.get("text", "") for x in ((m.get("excerpt") or {}).get("markers") or [])) + " " +
             (m.get("howItWasTold") or "") for m in chosen}  # the reader's quotes are gated verbatim by the converter
    shown = set()
    KINDS = {"event", "group", "only", "below", "picture"}
    if not arc:
        errs.append("arc: write the beats (event, group, only, below, picture); see prompts/seven-headlines.md")
    for i, b in enumerate(arc):
        k = b.get("kind")
        if k not in KINDS:
            errs.append(f"arc {i}: kind must be one of {sorted(KINDS)}")
            continue
        if not b.get("label"):
            errs.append(f"arc {i}: label (the tag line at the top)")
        outs = b.get("outlets") or ([b["outlet"]] if b.get("outlet") else [])
        for o in outs:
            if o not in names:
                errs.append(f"arc {i}: {o!r} is not one of the seven")
            shown.add(o)
        if k in ("only", "below") and len(outs) != 1:
            errs.append(f"arc {i}: {k} names exactly one outlet")
        if k == "group" and not 2 <= len(outs) <= 4:
            errs.append(f"arc {i}: a group shows 2 to 4 headlines")
        if k == "only" and not b.get("think"):
            errs.append(f"arc {i}: only needs 'think' (what that headline alone leaves you thinking)")
        if k == "below":
            for line in b.get("lines") or []:
                if line not in texts.get(outs[0] if outs else "", ""):
                    errs.append(f"arc {i}: {line!r} is not in {outs[0] if outs else '?'}'s report text")
            if not b.get("lines"):
                errs.append(f"arc {i}: below needs 'lines' quoted from the report")
        for f in ("label", "think", "text", "big"):
            for n in numbers(b.get(f) or ""):
                if n.replace(",", "") not in src_n and not any(n in h["title"] or n in texts.get(h["outlet"], "") for h in heads):
                    errs.append(f"arc {i}.{f}: number {n!r} is in neither the story nor the seven reports")
    if brief.get("photo") and not brief.get("photo_credit"):
        errs.append("photo_credit: name the public-domain source (a place or object, never a person)")
    missing = [h["outlet"] for h in heads if h["outlet"] not in shown]
    if arc and missing:
        errs.append(f"arc: every one of the seven is shown at least once; missing {missing}")
    data = {"format": "seven-headlines", "slug": story.get("slug"), "one": f"ONE {noun}.", "noun": noun,
            "label": f"ONE {noun}. SEVEN HEADLINES.", "event": brief.get("event", ""), "sum": brief.get("sum", ""),
            "heads": heads, "arc": arc, "photo": brief.get("photo"), "photoCredit": brief.get("photo_credit"), "beats": brief.get("beats") or {}, "tail": brief.get("tail", 2.0)}
    return data, errs


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    data, errs = build(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    if errs:
        print(json.dumps({"ok": False, "errors": errs}, indent=1))
        sys.exit(1)
    json.dump(data, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"ok": True, "heads": [(h["outlet"], h["heat"]) for h in data["heads"]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
