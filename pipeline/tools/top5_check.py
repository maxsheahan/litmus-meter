"""Gate for the weekly top 5 Short (format added 2026-12-20, Max: "this is a new format, so we're going to have to add
it to our plugin suite and add lessons and one-shots and anti-patterns").

Usage: python3 top5_check.py <production.json>   (exit 1 and one line per problem when it fails)

production.json (pipeline/top5/ref-2026-12-20/production.json is the worked example):
  total_s, cold_open {end}, open {text, at, end}, close {text, at, end},
  slots[5] {n, name {text, at, end}, clip {at, dur, last_word, captions[[a,b,text]]},
            cards {at, end}, voice {text, at, end},
            cards_list[3] {outlet, lean, heat, title, read_quotes[], marks[{p, k: hot|cool}]}}
Every rule below came from a cut Max rejected on 2026-12-20; the message quotes him.
"""
import json, re, sys

SHORTS_MAX_S = 180.0          # YouTube Shorts limit: a longer file is a regular video
NUM = {5: "five", 4: "four", 3: "three", 2: "two", 1: "one"}
HOT = 2.5                     # heat at or above this is a hot card
GAP_S = 2.0                   # longest stretch with no voice and no clip audio (cards over music)
LEFT = {"left", "center-left"}
RIGHT = {"right", "center-right"}


def norm(t):
    return re.sub(r"\s+", " ", t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).lower()


def check(p):
    E = []
    if p["total_s"] >= SHORTS_MAX_S:
        E.append(f"runs {p['total_s']:.1f} s: a Short must be under {SHORTS_MAX_S:.0f} s (cut lines, never speed up)")
    co = p["cold_open"]["end"]
    if not (co - 0.01 <= p["open"]["at"] <= co + 1.5):
        E.append(f"narrator must come in right after the cold open (Max 12-20: \"the narrator needs to come in right at the top\"); open line at {p['open']['at']:.1f} s, cold open ends {co:.1f} s")
    if "top five" not in p["open"]["text"].lower():
        E.append("open line must say this is the week's top five")
    events = [(0.0, co), (p["open"]["at"], p["open"]["end"]), (p["close"]["at"], p["close"]["end"])]
    ns = [s["n"] for s in p["slots"]]
    if ns != [5, 4, 3, 2, 1]:
        E.append(f"slots must count down 5..1, got {ns}")
    for s in p["slots"]:
        n, nm, cl, vo = s["n"], s["name"], s["clip"], s["voice"]
        if not re.match(rf"^(and )?number {NUM.get(n, n)}\b", nm["text"].strip().lower()):
            E.append(f"No. {n}: the narrator names the story first, starting \"Number {NUM.get(n, n)}:\" (Max 12-20: \"He has to name it\")")
        if len(nm["text"].split()) < 5:
            E.append(f"No. {n}: the name line must say who and what, not just the number")
        if not nm["end"] <= cl["at"] + 0.05:
            E.append(f"No. {n}: the name line must finish before the clip starts")
        if cl["last_word"] + 0.2 > cl["dur"]:
            E.append(f"No. {n}: clip ends {cl['dur'] - cl['last_word']:.2f} s after the last word; keep 0.2 s or more (Max 12-20: \"we cut off Trump ... at the end\")")
        if cl["captions"] and cl["captions"][-1][1] + 0.01 < cl["last_word"]:
            E.append(f"No. {n}: captions end before the last spoken word")
        events += [(nm["at"], nm["end"]), (cl["at"], cl["at"] + cl["dur"]), (vo["at"], vo["end"])]
        cards = s["cards_list"]
        marked = [c for c in cards if any(m["k"] == "hot" for m in c.get("marks", []))]
        if not any(c["lean"] in LEFT for c in marked) or not any(c["lean"] in RIGHT for c in marked):
            E.append(f"No. {n}: needs a marked hot headline from the left AND one from the right (the hottest each side has)")
        for c in cards:
            t = c["title"]
            for m in c.get("marks", []):
                if m["p"] not in t:
                    E.append(f"No. {n} {c['outlet']}: mark \"{m['p']}\" is not in the headline word for word")
                if m["k"] == "hot" and not any(m["p"].lower() in q.lower() for q in c.get("read_quotes", [])):
                    E.append(f"No. {n} {c['outlet']}: hot mark \"{m['p']}\" is not quoted by the page's own read (marks are the read's, never ours)")
                if m["k"] == "cool":
                    i = t.find(m["p"])
                    before, after = t[max(0, i - 1):i], t[i + len(m["p"]):i + len(m["p"]) + 1]
                    if not (before in "'‘\"“" and before and after in "'’\"”" and after):
                        E.append(f"No. {n} {c['outlet']}: teal mark \"{m['p']}\" must be words the headline puts in quotes")
            if c["heat"] >= HOT and not any(m["k"] == "hot" for m in c.get("marks", [])):
                E.append(f"No. {n} {c['outlet']}: hot headline (heat {c['heat']}) has no hot marks (Max 12-20: \"the hot headlines don't have hot text there\")")
            if any(m["k"] == "hot" for m in c.get("marks", [])):
                if not any(norm(m["p"]) in norm(vo["text"]) for m in c.get("marks", []) if m["k"] == "hot"):
                    E.append(f"No. {n} {c['outlet']}: the narrator must read the marked hot words aloud")
        if not re.search(r"\b(left out|kept)\b", vo["text"]):
            E.append(f"No. {n}: the voice must say what the played-down reports left out")
    if "litmus report dot com" not in p["close"]["text"].lower() or "follow" not in p["close"]["text"].lower():
        E.append("close must say litmus report dot com and ask viewers to follow")
    ev = sorted(events)
    cur = ev[0][1]
    for a, b in ev[1:]:
        if a - cur > GAP_S:
            E.append(f"{a - cur:.1f} s with no voice or clip at {cur:.1f} s: cards over music alone failed (Max 12-20: \"it doesn't work as is\")")
        cur = max(cur, b)
    return E


if __name__ == "__main__":
    errs = check(json.load(open(sys.argv[1])))
    for e in errs:
        print("FAIL", e)
    print("top5_check:", "PASS" if not errs else f"{len(errs)} problem(s)")
    sys.exit(1 if errs else 0)
