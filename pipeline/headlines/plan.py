#!/usr/bin/env python3
"""Steps 5-6 of the headlines video: put every beat on the theme's 91 BPM grid, resolve every cue to the word it lands
on, and add the fixed closing beat and the voiced sign-off. Pure arithmetic: no model calls, no browser.

Usage: python3 plan.py <production.json> <work-dir>
  reads  <work-dir>/vo/voice.json (voice.py) and <work-dir>/assets/meta.json (capture.mjs)
  writes <work-dir>/timeline.json (everything the stage draws, in seconds and frame pixels)
         <work-dir>/info.json     (segment starts and voice starts, for the mix)

Grid (Max 2026-12-16, standing): beat 0.661 s; the music plays alone for TWO beats (1.32 s) and the first word lands
on a beat; every later segment starts on a beat, its voice 0.3 s in, and holds until its line is read plus 0.5 s.
The file ends 1.0 to 2.5 s after the sign-off's last word, on a beat.
Cue: "[seg:]word[#n][+/-seconds]" = the n-th word (from 0) in that segment's line that starts with `word`;
"start" / "end" = the segment's first / the next segment's first beat; "vs" = its first voiced word.
"""
import json, math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import facts_block  # noqa: E402
import footage  # noqa: E402

BT, B0 = 0.661, 0.465
FIRST_LEAD, LEAD, GAP = 2 * BT, 0.3, 0.5
TAIL = (1.0, 2.5)
TAIL_AIM = 1.5  # ceil to the next beat after last word + 1.5 s: the tail lands in 1.5..2.16 s
BITE_GAP = 0.08          # a sound clip starts on the beat and the next beat follows its last word this soon
FPS = 30
FRAME_W, X0, STACK = 800, 60, (270, 1310)  # graphics 800 wide inside the safe box; captions own y 1330-1490
CUE = re.compile(r"^(?:(?P<seg>[A-Za-z]\w*):)?(?P<w>[^#\s]+?)(?:#(?P<n>\d+))?(?P<off>[+-]\d*\.?\d+)?$")


class PlanError(Exception):
    pass


def wnorm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def grid(voice):
    """Segment starts on the beat grid from the voiced durations."""
    segs, k = {}, 0
    order = [s["seg"] for s in voice["segs"]]
    for i, s in enumerate(voice["segs"]):
        lead, gap = (0.0, BITE_GAP) if s.get("bite") else (FIRST_LEAD if i == 0 else LEAD, GAP)
        start = round(k * BT, 3)
        segs[s["seg"]] = {"start": start, "vs": round(start + lead, 3), "secs": s["secs"], "iv": s["iv"], "beats_at": k}
        k += math.ceil((lead + s["secs"] + gap) / BT)
    last = segs[order[-1]]
    end = last["vs"] + last["secs"]
    total_beats = math.ceil((end + TAIL_AIM) / BT)
    total = round(total_beats * BT, 3)
    if not TAIL[0] - 1e-6 <= total - end <= TAIL[1]:
        raise PlanError(f"tail {total - end:.2f} s outside {TAIL}")
    for i, sid in enumerate(order):
        segs[sid]["end"] = segs[order[i + 1]]["start"] if i + 1 < len(order) else total
    return segs, order, total, total_beats


def words(seg):
    out = []
    for a, b, txt in seg["iv"]:
        ws = txt.split()
        L = sum(len(w) + 1 for w in ws)
        acc = 0
        for w in ws:
            out.append({"w": w, "t": seg["vs"] + a + (b - a) * acc / L, "e": seg["vs"] + a + (b - a) * (acc + len(w) + 1) / L})
            acc += len(w) + 1
    return out


def resolve(cue, sid, segs):
    m = CUE.match(str(cue).strip())
    if not m:
        raise PlanError(f"bad cue {cue!r}")
    seg = segs.get(m["seg"] or sid)
    if seg is None:
        raise PlanError(f"cue {cue!r}: no segment {m['seg']}")
    off = float(m["off"] or 0)
    w = m["w"]
    if w == "start": return round(seg["start"] + off, 3)
    if w == "end": return round(seg["end"] + off, 3)
    if w == "vs": return round(seg["vs"] + off, 3)
    n, k = int(m["n"] or 0), 0
    for x in words(seg):
        if wnorm(x["w"]).startswith(wnorm(w)):
            if k == n: return round(x["t"] + off, 3)
            k += 1
    raise PlanError(f"cue {cue!r} in {m['seg'] or sid}: no word starting with {w!r} (#{n})")


def on_beat(t):
    """The theme's beat nearest t: a cut to or from silent footage lands on it."""
    return round(B0 + round((t - B0) / BT) * BT, 3)


def clip_item(name, prod, k, tin, tout, start=0.0, bite=False):
    s = prod["footage"][name]
    return {"kind": "clip", "name": name, "dir": "footage/%02d-%s" % (k, re.sub(r"[^A-Za-z0-9]+", "-", name)), "tin": tin, "tout": tout, "from": start,
            "n": math.ceil((tout - tin) * FPS) + 1, **({"photo": True} if footage.is_photo(s) else {}), "label": s["label"], "source": s["source"], "bite": bite, "fx": "none", "center": False}


def graphic(name, prod, meta):
    """The PNG to draw, its crop and its size in frame px; rects come back scaled the same way."""
    g = prod["graphics"][name]
    base = g.get("of") or name
    m = meta.get(base)
    if m is None:
        raise PlanError(f"graphic {base} was not captured")
    sc = FRAME_W / m["w"]
    y0, y1 = 0.0, float(m["h"])
    if g.get("of"):
        a, b = g["rows"]
        kids = m["kids"]
        if a >= len(kids) or (b is not None and b >= len(kids)):
            raise PlanError(f"graphic {name}: rows {g['rows']} but {base} has {len(kids)} children")
        y0 = 0.0 if a == 0 else kids[a]["y"] - 14
        y1 = y1 if b is None else kids[b]["y"] - 14
    return {"base": base, "m": m, "sc": sc, "y0": y0, "y1": y1}


def scaled(r, G):
    return {"x": round(r["x"] * G["sc"], 1), "y": round((r["y"] - G["y0"]) * G["sc"], 1), "w": round(r["w"] * G["sc"], 1), "h": round(r["h"] * G["sc"], 1)}


def norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("‘", "'")).strip().lower()


def hook_info(prod):
    """When the thumbnail's hook strip lands in the opening (same formula as stage.html: after the last card, 0.4 beat on)."""
    th = prod.get("thumbnail", {})
    if not th.get("hook"): return {}
    k = 2.5 + 0.5 * (len(th.get("cards", [])) - 1) + 0.4
    return {"hook_in": round(B0 + k * BT - 0.02, 3), "hook_text": th["hook"]}


def signoff_cues(segs):
    """The sign-off card's cues: start, "The full story" tag, the URL slam, the "dot com" underline, and, when the sign-off
    voices the follow ask (Max 12-19: "always ask viewers to follow"), "follow" (the line slams in) and "facts" (the word
    slams and underlines), so the outro keeps moving to the loop (the 12-19 survivor cut sat still 4.4 s without them)."""
    so = segs["signoff"]
    W = words(so)
    ws = [wnorm(x["w"]) for x in W]
    # 12-20: a sign-off with a tagline before the URL ("Some headlines are facts ... Litmus shows you which is which.
    # litmus report dot com. Follow Litmus for the facts.") slammed the URL on the tagline's "Litmus" and underlined the
    # tagline's "facts" before the follow line existed. The URL lands on the "litmus" that is followed by "report"; "facts"
    # is the one after "follow". Lines without a tagline resolve exactly as before.
    def nth(word, after=-1):
        hits = [i for i, w in enumerate(ws) if w.startswith(word) and i > after]
        return hits[0] if hits else None
    ui = next((i for i, w in enumerate(ws) if w.startswith("litmus") and (w.startswith("litmusreport") or (i + 1 < len(ws) and ws[i + 1].startswith("report")))), None)
    if ui is None and nth("litmus") is None:
        # 12-21 dd30: the 30-second cut voices only its question; the card's tag, URL and underline land after the last word
        last = round(W[-1]["e"], 3)
        return {"start": so["start"], "tag": round(so["vs"], 3), "url": round(last + 0.1, 3), "dot": round(last + 0.4, 3), "lead_end": last}
    url = round(W[ui]["t"] - 0.05, 3) if ui is not None else resolve("litmus-0.05", "signoff", segs)
    sign = {"start": so["start"], "tag": resolve("the-0.05", "signoff", segs), "url": url, "dot": resolve("dot", "signoff", segs)}
    if ui and any(x["w"].endswith((".", "?", "!")) for x in W[:ui]):  # a whole tagline before the URL: captioned (captions_signoff_lead)
        sign["lead_end"] = round(W[ui - 1]["e"], 3)
    fi = nth("follow")
    if fi is not None:
        sign["follow"] = round(W[fi]["t"] - 0.05, 3)
        ki = nth("facts", fi)
        if ki is not None: sign["facts"] = round(W[ki]["t"], 3)
    return sign


def captions_signoff_lead(segs, sign):
    """The sign-off's words before the URL, captioned like every other voiced line, so a tagline is read on screen and the
    outro card is not a still frame while it is voiced (12-20: 4.8 s frozen, 11.8 s sparse). [] when the URL comes first."""
    end = sign.get("lead_end")
    if not end: return []
    ws = [x for x in words(segs["signoff"]) if x["t"] < end]
    return [{"a": round(ws[0]["t"], 3), "b": round(ws[-1]["e"], 3), "t": " ".join(x["w"] for x in ws),
             "w": [[x["w"], round(x["t"], 3), round(x["e"], 3)] for x in ws]}] if ws else []


def captions(segs, order, payoff_t):
    """One run per voiced line, every word with its spoken time, until the payoff's hard cut. stage.html pages each run
    into two-line pages measured in the real box (line 1 fills, then line 2, the page turns only when the next word would
    not fit) and shows each word when it is spoken: the dash2 caption rule (Max 12-17, "just have 2 lines... when it fills
    up, you go to the next line"), applied to the Deep Dive narrator 12-19 ("I thought we had better subtitles earlier").
    Punctuation stays (the 12-17 punctuation rule); the old 4-word all-caps chunks stripped it."""
    caps = []
    for sid in order[1:-1]:
        ws = [x for x in words(segs[sid]) if x["t"] < payoff_t - 0.1]
        if ws:
            caps.append({"a": round(ws[0]["t"], 3), "b": round(ws[-1]["e"], 3), "t": " ".join(x["w"] for x in ws),
                         "w": [[x["w"], round(x["t"], 3), round(x["e"], 3)] for x in ws]})
    return caps


def build(prod, voice, meta):
    segs, order, total, total_beats = grid(voice)
    beats, clips = [], 0
    closing = prod["closing"]
    payoff_t = resolve(closing["payoff"]["in"], closing["beat"], segs)
    for b in prod["beats"][1:]:
        sid, S = b["id"], segs[b["id"]]
        items = []
        if b.get("bite"):
            clips += 1; items.append(clip_item(b["bite"], prod, clips, S["start"], S["end"], bite=True))
        for it in b.get("show", []):
            tin = resolve(it["in"], sid, segs)
            tout = resolve(it.get("out", "end"), sid, segs)
            if sid == closing["beat"]:
                tout = min(tout, payoff_t if it.get("v") else payoff_t - 0.05)  # footage runs right up to the hard cut
                if tin >= payoff_t - 0.05:  # Massie 12-18: a cue naming a word after the payoff word
                    raise PlanError(f"beat {sid}: item {it} enters at {tin} s, after the payoff cut at {payoff_t} s: in the closing beat every cue must name a word spoken before the payoff word ({closing['payoff']['in']})")
            if it.get("v"):  # a beat's own edges and the payoff's hard cut stay put: snapping them left the frame empty (12-23 test build)
                tin = tin if tin == S["start"] else on_beat(tin)
                tout = tout if tout == S["end"] or (sid == closing["beat"] and tout > payoff_t - 0.06) else on_beat(tout)
            if tout <= tin:
                raise PlanError(f"beat {sid}: item {it} leaves before it enters ({tin} >= {tout})")
            if it.get("v"):
                clips += 1; items.append(clip_item(it["v"], prod, clips, tin, tout, float(it.get("from", 0))) | ({"kind": "band"} if it.get("band") else {})); continue
            o = {"tin": tin, "tout": tout, "fx": it.get("fx", "up"), "center": bool(it.get("center"))}
            if it.get("g"):
                G = graphic(it["g"], prod, meta)
                o.update(kind="img", name=it["g"], src=G["base"] + ".png", w=FRAME_W, h=round((G["y1"] - G["y0"]) * G["sc"], 1),
                         crop=round(G["y0"] * G["sc"], 1), hls=[], minfont=G["m"].get("minfont"), src_w=G["m"].get("w"))
                for h in it.get("hl", []):
                    t = resolve(h["on"], sid, segs)
                    if h.get("chip"):
                        ch = [c for c in G["m"].get("chips", []) if norm(c["t"]).startswith(norm(h["chip"]))]
                        if not ch: raise PlanError(f"beat {sid}: no chip {h['chip']!r} on {it['g']}")
                        rects = [ch[0]]
                    else:
                        rects = G["m"]["phrases"].get(h["p"]) or []
                        rects = [r for r in rects if r["y"] >= G["y0"] - 2 and r["y"] + r["h"] <= G["y1"] + 2]
                        if not rects: raise PlanError(f"beat {sid}: phrase {h['p']!r} not on {it['g']}")
                    for k, r in enumerate(rects):
                        o["hls"].append({"kind": h["kind"], **scaled(r, G), "t": round(t + 0.18 * k, 3)})
                if G["m"].get("N") is not None:
                    fill = resolve(it["fill"], sid, segs)
                    cnt = resolve(it.get("count", it["fill"]), sid, segs)
                    o["fact"] = {"lit": G["base"] + ".1.png", "n": G["m"]["n"], "N": G["m"]["N"], "fill": fill, "count": cnt,
                                 "bar": scaled(G["m"]["bar"], G), "cnt": scaled(G["m"]["count"], G),
                                 "chips": [scaled(c, G) for c in G["m"]["chips"]], "full_w": FRAME_W}
            elif it.get("strip"):
                o.update(kind="strip", html=it["strip"])
            elif it.get("quote"):
                o.update(kind="quote", html=it["quote"], cite=it.get("cite", ""))
            elif it.get("stat"):
                o.update(kind="stat", html=it["stat"], label=it.get("label", ""))
            items.append(o)
        if sid == closing["beat"] and closing.get("pull_quote"):
            pq = closing["pull_quote"]
            pq_t = resolve(pq["in"], sid, segs)
            if pq_t >= payoff_t - 0.05:
                raise PlanError(f"closing.pull_quote.in {pq['in']!r} lands at {pq_t} s, after the payoff cut at {payoff_t} s: name a word spoken before the payoff word")
            items.append({"kind": "pull", "html": pq["text"], "cite": pq.get("cite", ""), "tin": pq_t,
                          "tout": payoff_t - 0.05, "fx": "up", "center": False})
        beats.append({"id": sid, "start": S["start"], "end": S["end"], "items": items, **({"who": int(b.get("who", 1))} if sid == "facts" else {})})
    ends = [it["tout"] for b in beats for it in b["items"] if it["kind"] == "clip"]
    for b in beats:  # coming out of footage is a hard cut: a card that faded in there left blank frames (12-23 test build)
        for it in b["items"]:
            if it["kind"] not in ("clip", "band") and any(abs(it["tin"] - z) < 0.12 for z in ends): it["fx"] = "none"
    so = segs["signoff"]
    pay = {"lines": closing["payoff"]["lines"], "hot": closing["payoff"].get("hot", len(closing["payoff"]["lines"]) - 1), "tin": payoff_t, "tout": so["start"]}  # hard cut to the sign-off, whose mark is already on in that frame (stage.html): no empty frame and no payoff under the LITMUS mark (12-23)
    echo = None
    if closing.get("echo"):
        e = closing["echo"]
        echo = {"html": e["text"], "cite": e.get("cite", ""), "tin": resolve(e["in"], closing["beat"], segs), "tout": so["start"]}
    sign = signoff_cues(segs)
    caps = captions(segs, order, payoff_t) + captions_signoff_lead(segs, sign)
    first = order[1]
    return {
        "total": total, "beats_total": total_beats, "bt": BT, "b0": B0, "stack": STACK, "x0": X0, "w": FRAME_W,
        "opening": {"end": segs[first]["start"], "thumb_t": round(segs[first]["start"] - 0.3, 3), **hook_info(prod)},
        "segs": {k: {x: v[x] for x in ("start", "vs", "end", "secs", "beats_at")} for k, v in segs.items()},
        "beats": beats, "facts_required": bool(str(prod.get("date", "")) >= facts_block.FACTS_FROM and not facts_block.exempt_short(prod.get("id", "")) and not facts_block.is_dd30(prod)), "length_waiver": prod.get("length_waiver"), "polish_required": bool(str(prod.get("date", "")) >= "2026-12-18"), "payoff": pay, "echo": echo, "signoff": sign, "captions": caps,
        "captions_from": segs[first]["start"],
    }


def _faces(prod, work):
    """People's portraits for the facts card: each cropped square (top-weighted) to 300 px under <work>/assets/faces."""
    from PIL import Image
    out, d = [], os.path.join(work, "assets", "faces")
    for p in prod.get("people", []):
        if not os.path.exists(p.get("photo", "")): continue
        os.makedirs(d, exist_ok=True)
        im = Image.open(p["photo"]).convert("RGB"); w, h = im.size; s = min(w, h)
        im = im.crop(((w - s) // 2, 0, (w - s) // 2 + s, s)).resize((300, 300))
        fn = p["name"].split()[-1].lower() + ".jpg"; im.save(os.path.join(d, fn), quality=90)
        out.append({"name": p["name"], "src": "faces/" + fn})
    return out


def main():
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(2)
    prod = json.load(open(sys.argv[1])); work = sys.argv[2]
    voice = json.load(open(os.path.join(work, "vo", "voice.json")))
    meta = json.load(open(os.path.join(work, "assets", "meta.json")))
    try:
        tl = build(prod, voice, meta)
        tl["faces"] = _faces(prod, work)
    except PlanError as e:
        sys.exit(f"plan: {e}")
    import rubric
    pf, warns = rubric.lint_production(prod)
    import polish
    import lively  # Max 2026-12-23: open question, footage through the middle, a new picture for nearly every line
    fails = pf + rubric.lint_timeline(tl) + polish.spine_problems(prod, tl) + lively.timeline_problems(prod, tl)
    for w in warns: print("plan: warning: " + w)
    if fails:
        sys.exit("plan: rubric checks failed (rubric.md):\n  " + "\n  ".join(fails))
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), indent=1)
    info = {"segments": [{"id": k, "start": v["start"], "vs": v["vs"]} for k, v in tl["segs"].items()], "total": tl["total"], **({"mix": "lively"} if lively.applies(prod) else {})}
    if lively.fallback_line(prod): print("plan: " + lively.fallback_line(prod))
    json.dump(info, open(os.path.join(work, "info.json"), "w"), indent=1)
    print(json.dumps({"total": tl["total"], "beats": tl["beats_total"], "seg_beats": {k: v["beats_at"] for k, v in tl["segs"].items()}}))


if __name__ == "__main__":
    main()
