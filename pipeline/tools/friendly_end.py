#!/usr/bin/env python3
"""Data for the friendly-interview end screen (pipeline/cards/end-friendly.html).

Usage: friendly_end.py <spec.json> <standing.json> <host-dial-1.json> [<host-dial-2.json> ...] --music <variant.mp3> --out <end-data.json>
                       [--host-quote "<the host's line, word for word>"] [--hot "<word(s) in it>"] [--next "<what the host did next>"] [--bg <last.jpg>]
                       --host-pronoun she|he [--standing-sub "<line under the count>"]

--host-pronoun is REQUIRED, no default (2026-12-19: Theo Von, a male host, was labelled "she" because the default was "she"; Massie lesson 11).
--standing-sub replaces the default "<host> asked nothing about this one". Every line on the card says only what is on tape (lesson 12):
never "moved on without checking" or "did not follow up" unless the host's next words show it.
The standing file may hold several groups (standing-merged.json, lesson 14): counts and rows are summed across them.
The foot line follows the claim type (lesson 13): numbers on the card -> "not whether the numbers are true"; none -> "not whether the claims are true".

Max 2026-12-13: friendly interviews, "where the host agrees with the interviewer" (cable shows), join the combative
clips. Nobody pushes back, so the end screen spotlights (1) the claims the host LEFT STANDING (F1 reading, standing.py) and
(2) how the question itself was asked: the meter's own call on the host's line, majority of the host dial runs. It never
scores anything and never says a claim is false. GATE (exit 1): no claim left standing (then this is not a friendly-format
Short: use did-they-answer), a host quote not found in the host's lines, a hot word not in the quote, a host call that is
not a majority of the runs."""
import base64, json, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from focus_end import music_grid

CALL = {"overplaying": "Played it up", "downplaying": "Played it down", "straight": "Straight"}


def opt(argv, name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9%' ]", " ", (s or "").lower().replace("’", "'"))).strip()


def host_call(runs, quote):
    """the meter's call on the host line that matches quote, by majority of runs; None without a majority"""
    calls, heats = [], []
    for r in runs:
        for v in (r.get("lines") or r).values():
            if isinstance(v, dict) and norm(v.get("text")) == norm(quote) and v.get("status") == "scored":
                calls.append(v.get("dial")); heats.append(v.get("score", 0))
    if not calls:
        return None, 0, 0
    c, n = Counter(calls).most_common(1)[0]
    return (c if n * 2 > len(runs) else None), n, round(sum(heats) / len(heats), 1)


NUM = re.compile(r"\d")
FOOT_NUMBERS = "LITMUS reads the words on screen, not whether the numbers are true."
FOOT_CLAIMS = "LITMUS reads the words on screen, not whether the claims are true."


def merge_standing(standing):
    """Lesson 14: one standing group per exchange is not guaranteed; a merged file (several groups) is summed into one."""
    return dict(claims=sum(g["claims"] for g in standing), left_standing=sum(g["left_standing"] for g in standing),
                lines=[l for g in standing for l in g["lines"]])


def foot_for(rows):
    """Lesson 13 (Massie 12-19): a foot about 'numbers' on a claim with no numbers overstated what the card shows."""
    return FOOT_NUMBERS if any(NUM.search(r["words"]) for r in rows) else FOOT_CLAIMS


def build(spec, standing, runs, quote, hot, nxt, grid, bg=None, pronoun=None, standing_sub=""):
    g = merge_standing(standing)
    if not g["left_standing"]:
        raise SystemExit("friendly_end: no claim left standing; this Short is not the friendly format")
    host = next(l["speaker"] for l in spec["lines"] if not l.get("id"))
    guest = spec["speaker"]
    host_lines = " ".join(l["text"] for l in spec["lines"] if l["speaker"] == host)
    if norm(quote) not in norm(host_lines):
        raise SystemExit("friendly_end: host quote not found in the host's lines")
    if hot and norm(hot) not in norm(quote):
        raise SystemExit("friendly_end: hot words not in the host quote")
    if pronoun not in ("she", "he"):
        raise SystemExit("friendly_end: --host-pronoun she|he is required (no default: a guessed pronoun mislabelled Theo Von 2026-12-19)")
    c, n, heat = host_call(runs, quote)
    if not c:
        raise SystemExit("friendly_end: no majority call on the host's line")
    heads = [l for l in spec["lines"] if l.get("call") and l["speaker"] == guest]
    up = sum(1 for l in heads if l["call"] == "overplaying"); down = sum(1 for l in heads if l["call"] == "downplaying")
    last = guest.split()[-1]
    if up or down:
        side, k = ("played it up", up) if up >= down else ("played it down", down)
        gl = "%s's answer: <b>%d of %d</b> claims %s" % (last, k, len(heads), side)
    else:
        gl = "%s's answer: <b>%d of %d</b> claims straight" % (last, len(heads), len(heads))
    rows = [dict(words=l["words"], stamp="No follow-up") for l in g["lines"] if l["left_standing"]]
    end = spec.get("endcard") or {}
    return dict(card="end-friendly.html", host=host, guest=guest, claims=g["claims"], standing=g["left_standing"], rows=rows,
                next=nxt, foot=foot_for(rows),
                host_quote=quote, host_hot=hot, host_call=CALL[c], host_runs="%d of %d runs" % (n, len(runs)), host_heat=heat,
                guest_line=gl, end=dict(lead=end.get("lead", "Read the full story"), url=end.get("url", "litmusreport.com")),
                source=spec.get("source_line", ""), order=["L", "Q"], beat={"t0": grid[0], "h": grid[1]}, bg=bg,
                host_pronoun=pronoun, standing_sub=standing_sub or "%s asked nothing about this one" % host)


def main(argv):
    pos = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1].startswith("--"))]
    if len(pos) < 3 or "--music" not in argv or "--out" not in argv:
        print(__doc__); return 2
    spec, standing = json.load(open(pos[0])), json.load(open(pos[1]))
    runs = [json.load(open(p)) for p in pos[2:]]
    bg = opt(argv, "--bg")
    if bg:
        bg = "data:image/jpeg;base64," + base64.b64encode(open(bg, "rb").read()).decode()
    d = build(spec, standing, runs, opt(argv, "--host-quote", ""), opt(argv, "--hot", ""), opt(argv, "--next", ""), music_grid(opt(argv, "--music")), bg,
              opt(argv, "--host-pronoun"), opt(argv, "--standing-sub", ""))
    json.dump(d, open(opt(argv, "--out"), "w"), indent=1, ensure_ascii=False)
    print("friendly_end: %d of %d left standing; host %s (%s); beat t0 %.3f h %.4f" % (d["standing"], d["claims"], d["host_call"], d["host_runs"], d["beat"]["t0"], d["beat"]["h"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
