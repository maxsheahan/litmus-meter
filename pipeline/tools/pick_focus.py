#!/usr/bin/env python3
"""Pick which meter reading a Short's intro and end screens spotlight.

Usage: pick_focus.py <format> <spec.json> [<spec.json> ...] [--write]

Max, 2026-12-10: "we want the full dashboard on every video, but we get to decide which of that we focus the attention to
at the beginning and the end", and "if we can like highlight both or many things too". Map approved 2026-12-10 ("Yeah,
that sounds about right"). The whole dashboard is drawn either way; this only chooses the spotlight.

It never scores anything. Every number comes from a built kind A spec: answer_row / card.columns[].answers (ducked N of
asked), lines[].call and lines[].heat (the answerer's head lines), report.heat / appeals / moves / fallacies, target.smaller.

One spec: each reading's strength is how much of the answer it covers. Several specs (a lineup: same-question, echo,
then-vs-now, head-to-head, countdown): the story is the DIFFERENCE, so strength is the spread between the people.
strength x the format's weight = score. The top score leads; up to two more are spotlighted if they reach half the
lead's score. Floors keep a dead reading off the headline: heat counts only from Mixed Signals (2.5) up, or across a
lineup only with a full band (1.0) of spread; trust or emotion must lean a third of the lines (facts is the default);
a move must tag a quarter of the lines.

focus.calm = {heat, hottest} when one cool answer (heat under 2.0) leads with ducked, played it down or what got smaller:
the lead beat pairs it with "Sounded calm, <heat> of 5". Otherwise null.

--write adds spec.focus = {format, lead, also, calm, why, scores} to each spec file in place. Exit 0, or 1 with the problem."""
import json, sys

READINGS = ("ducked", "down", "up", "heat", "target", "appeal", "moves")   # also the fixed tie order after the weight
NAME = {"ducked": "Ducked the question", "down": "Played it down", "up": "Played it up", "heat": "Heat",
        "target": "What got smaller", "appeal": "What he leaned on", "moves": "Rhetorical move"}
# format -> weight per reading. 1.0 = the format's natural lead. Names: the Scout's tags plus compile_spec's formats.
WEIGHT = {
    "did-they-answer": {"ducked": 1.0, "down": .8, "up": .8, "target": .6, "heat": .5, "moves": .5, "appeal": .4},
    "pivot":           {"target": 1.0, "down": .9, "ducked": .8, "moves": .7, "up": .6, "heat": .4, "appeal": .4},
    "head-to-head":    {"heat": .9, "down": .9, "up": .9, "ducked": .8, "appeal": .7, "moves": .5, "target": .4},
    # Max's guess (2026-12-10, "same question, many answers might be like a heat one"): heat is its lead when the spread is real
    "same-question":   {"heat": 1.0, "down": .9, "up": .9, "ducked": .9, "appeal": .7, "moves": .5, "target": .3},
    "echo":            {"heat": 1.0, "up": .9, "appeal": .8, "moves": .7, "down": .5, "ducked": .3, "target": .3},
    "then-vs-now":     {"down": .9, "up": .9, "heat": .9, "ducked": .8, "appeal": .7, "target": .4, "moves": .4},
    "countdown":       {"heat": 1.0, "up": .8, "down": .8, "ducked": .8, "appeal": .5, "moves": .5, "target": .3},
}
LINEUP = {"head-to-head", "same-question", "echo", "then-vs-now", "countdown"}
HEAT_FLOOR, HEAT_SPREAD = 2.5, 1.0
PICK_MIN, ALSO_SHARE, ALSO_MAX = .25, .5, 2
# The calm pairing (Max, 2026-12-10, "heat... is one of our main features in the meter"; picked "Calm pairing plus a heat
# hunt"): a cool answer that ducked or played it down says how calm it sounded on the lead beat ("Sounded calm, 1.3 of 5").
CALM_BELOW, CALM_LEADS = 2.0, ("ducked", "down", "target")


def read(spec):
    """the numbers one spec already carries, for its answerer"""
    spk = spec["speaker"]
    r = spec.get("report") or {}
    r = (r.get("speakers") or {}).get(spk, r)
    heads = [l for l in spec.get("lines") or [] if l.get("call") and not l.get("cont") and l.get("speaker") == spk]
    if not heads:
        raise ValueError("%s: no scored head line by the answerer" % spk)
    col = next((c for c in (spec.get("card") or {}).get("columns") or [] if c.get("speaker") == spk), {})
    ans = col.get("answers") or {}
    ap = r.get("appeals") or {}
    lean = max(("trust", "emotion"), key=lambda k: ap.get(k, 0))
    moves = [(m["label"], m.get("n", 1)) for m in r.get("moves") or []] + [(f, 1) for f in r.get("fallacies") or []]
    move = max(moves, key=lambda m: m[1]) if moves else None
    return dict(name=spk, n=len(heads), asked=ans.get("asked") or 0,
                ducked=ans.get("ducked", (spec.get("answer_row") or {}).get("ducked", 0)),
                down=sum(h["call"] == "downplaying" for h in heads), up=sum(h["call"] == "overplaying" for h in heads),
                heat=float(r.get("heat", 1.0)), hot=max(float(h.get("heat", 1.0)) for h in heads),
                lean=lean, lean_share=ap.get(lean, 0) / (sum(ap.values()) or 1), move=move,
                target=((spec.get("target") or {}).get("smaller") or None))


def strength_one(v):
    """0..1 per reading for one answer"""
    return {
        "ducked": v["ducked"] / v["asked"] if v["asked"] else 0.0,
        "down": v["down"] / v["n"],
        "up": v["up"] / v["n"],
        # the answer's heat, or its hottest line half a point down; 0 below the floor, 1 at Hyperbolic
        "heat": max(0.0, min(1.0, (max(v["heat"], v["hot"] - .5) - (HEAT_FLOOR - .5)) / 2.0)) if max(v["heat"], v["hot"] - .5) >= HEAT_FLOOR else 0.0,
        "target": .7 if v["target"] and v["down"] else 0.0,
        "appeal": v["lean_share"] if v["lean_share"] >= 1 / 3 else 0.0,
        "moves": min(1.0, v["move"][1] / v["n"]) if v["move"] and v["move"][1] / v["n"] >= .25 else 0.0,
    }


def strength_lineup(vs):
    """0..1 per reading across a lineup: the spread between the people; heat needs a full band of spread"""
    per = [strength_one(v) for v in vs]
    out = {k: max(p[k] for p in per) - min(p[k] for p in per) for k in READINGS}
    # a speaker with no duck reading (asked 0) is unknown, not "answered": leave them out of the duck spread
    read_d = [p["ducked"] for p, v in zip(per, vs) if v["asked"]]
    out["ducked"] = max(read_d) - min(read_d) if len(read_d) > 1 else 0.0
    hs = [v["heat"] for v in vs]
    spread = max(hs) - min(hs)
    out["heat"] = min(1.0, spread / 1.5) if spread >= HEAT_SPREAD else 0.0
    return out


def pick(fmt, vs):
    """{format, lead, also, why, scores} for one Short"""
    if fmt not in WEIGHT:
        raise ValueError("format %r is not one of %s" % (fmt, sorted(WEIGHT)))
    if not vs:
        raise ValueError("no specs")
    lineup = fmt in LINEUP and len(vs) > 1
    st = strength_lineup(vs) if lineup else strength_one(vs[0])
    w = WEIGHT[fmt]
    scores = {k: round(st[k] * w[k], 3) for k in READINGS}
    order = sorted(READINGS, key=lambda k: (-scores[k], -w[k], READINGS.index(k)))
    lead = order[0]
    if scores[lead] < PICK_MIN:   # nothing clears its floor: the call is always on screen, so it leads
        lead = "up" if sum(v["up"] for v in vs) > sum(v["down"] for v in vs) else "down"
        also = []
    else:
        also = [k for k in order[1:] if scores[k] >= PICK_MIN and scores[k] >= ALSO_SHARE * scores[lead]][:ALSO_MAX]
    calm = None
    if not lineup and lead in CALM_LEADS and vs[0]["heat"] < CALM_BELOW:
        calm = {"heat": vs[0]["heat"], "hottest": vs[0]["hot"]}
    return {"format": fmt, "lead": lead, "also": also, "calm": calm, "why": why(lead, vs, lineup),
            "scores": {k: scores[k] for k in order}}


def why(k, vs, lineup):
    """one plain line naming the numbers behind the lead"""
    def one(v):
        return {"ducked": "ducked %d of %d" % (v["ducked"], v["asked"]) if v["asked"] else "no duck reading", "down": "played it down %d of %d" % (v["down"], v["n"]),
                "up": "played it up %d of %d" % (v["up"], v["n"]), "heat": "heat %.1f" % v["heat"],
                "target": "made smaller: %s" % v["target"], "appeal": "leaned on %s %d%%" % (v["lean"], round(v["lean_share"] * 100)),
                "moves": "%s x%d" % v["move"] if v["move"] else "no move"}[k]
    return "; ".join("%s %s" % (v["name"], one(v)) for v in vs) if lineup else one(vs[0])


def main(argv):
    args = [a for a in argv if a != "--write"]
    if len(args) < 2:
        print(__doc__.split("\n\n")[1]); return 1
    fmt, paths = args[0], args[1:]
    try:
        specs = [json.load(open(p)) for p in paths]
        vs = [read(s) for s in specs]
        focus = pick(fmt, vs)
    except (OSError, ValueError, KeyError) as e:
        print("pick_focus: %s" % e, file=sys.stderr); return 1
    print("%s: lead %s; also %s" % (fmt, NAME[focus["lead"]], ", ".join(NAME[k] for k in focus["also"]) or "none"))
    print("  why: %s" % focus["why"])
    if focus["calm"]:
        print("  calm pairing: sounded calm, %.1f of 5 heat" % focus["calm"]["heat"])
    print("  scores: %s" % ", ".join("%s %.2f" % (NAME[k], s) for k, s in focus["scores"].items()))
    if "--write" in argv:
        for p, s in zip(paths, specs):
            s["focus"] = focus
            with open(p, "w") as f:
                json.dump(s, f, indent=1, ensure_ascii=False)
        print("  wrote focus into %d spec%s" % (len(paths), "" if len(paths) == 1 else "s"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
