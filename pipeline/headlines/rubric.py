#!/usr/bin/env python3
"""Deterministic rubric checks for the headlines video (Max, 2026-12-17: quotes flashed past, end screens looked sparse,
the cut read as Shorts not TikTok, the hot-to-cold numbers were missing). Pure functions over production.json and
timeline.json, run by plan.py before anything renders; checks.py adds the pixel checks (density, format) on the file.
The graded rubric these enforce part of is plugins/litmus/skills/headlines-video/rubric.md.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))

SAFE = (60, 860, 270, 1500)             # TikTok safe box x0, x1, y0, y1 (tiktok-safe-zone.md, 2026-12-16)
CAPTION_Y = (1330, 1490)
WPS, PAD, FLOOR = 4.0, 0.7, 1.6         # a quote is up for words/4 + 0.7 s, never under 1.6 s
MIN_FONT = 28                             # px in the 1080x1920 frame: no captured text smaller than this
OUTRO_MIN, OPENING_MIN = 3.0, 1.3       # seconds
MAX_SECS = 90.0                         # Max 12-17: "if 60 seconds is too short, we can push it to 90" (G20 v4 shipped at 70 s)
HEAT_SPREAD, MIN_CARDS = 1.5, 3
BAND_WORDS = re.compile(r"\b(played (it )?(down|up)|plays? (it )?(down|up)|running hot|runs? hot|calm|straight|grounded|hyperbolic|hottest|coolest|heat)\b", re.I)


def words(html):
    return len(re.sub(r"<[^>]+>", " ", html or "").replace("*", " ").split())


def dwell_need(n_words):
    return round(max(FLOOR, n_words / WPS + PAD), 2)


def length_waived(tl, secs):
    w = tl.get("length_waiver") or {}
    return bool(w.get("by") == "Max" and str(w.get("words", "")).strip() and float(w.get("max_secs", 0)) >= secs)


def length_problems(tl):
    """Over 90 s fails unless Max's own quoted words waive it for this cut, with a ceiling in seconds at or above the length (lesson 2026-12-17)."""
    return [] if tl["total"] <= MAX_SECS or length_waived(tl, tl["total"]) else [f"{tl['total']:.1f} s is over the {MAX_SECS:.0f} s TikTok limit"]


def lint_timeline(tl):
    """Failures for the finished plan: quotes on screen long enough, intro and outro present, graphics inside the box."""
    fails = []
    if tl.get("facts_required") and next((b["id"] for b in tl["beats"] if not any(i.get("bite") for i in b["items"])), "") != "facts":
        fails.append('no "Just the facts" beat first after the title card (Max 2026-12-17): who is who and 3-5 sourced facts before any headline')
    def quote(label, html, tin, tout):
        need = dwell_need(words(html))
        if tout - tin < need - 1e-6:
            fails.append(f"{label} {html[:40]!r} is on screen {tout - tin:.2f} s, needs {need} s ({words(html)} words at {WPS}/s + {PAD} s, floor {FLOOR} s)")
    for b in tl["beats"]:
        for it in b["items"]:
            if it["kind"] in ("quote", "pull", "strip", "stat"):
                hid = sum(max(0.0, min(it["tout"], c["tout"]) - max(it["tin"], c["tin"])) for c in b["items"] if c["kind"] == "clip")  # time under footage is not reading time
                quote(f"{b['id']} {it['kind']}", it["html"] + " " + it.get("label", ""), it["tin"], it["tout"] - hid)
            if it["kind"] == "img":
                if it.get("minfont") is not None and it["minfont"] < MIN_FONT:  # Max 2026-12-17: drab captures; small text is rebuilt as a chip
                    fails.append(f"{b['id']} graphic {it['name']} has text {it['minfont']:.0f} px tall in the frame (minimum {MIN_FONT} px): rebuild it as a stat or quote chip")
                if it.get("h") is not None and it["h"] > SAFE[3] - SAFE[2]:  # Massie 12-18: a fact-row capture drew 2000+ px tall
                    fails.append(f"{b['id']} graphic {it['name']} is {it['h']:.0f} px tall, taller than the safe box ({SAFE[3] - SAFE[2]} px): show the count as strips plus one page quote, or capture fewer rows (rows [first, end])")
                x0 = tl["x0"]
                if x0 < SAFE[0] or x0 + it["w"] > SAFE[1]:
                    fails.append(f"{b['id']} graphic {it['name']} spans x {x0}-{x0 + it['w']}, outside the TikTok safe box {SAFE[0]}-{SAFE[1]}")
    if tl.get("echo"):
        e = tl["echo"]; quote("echo", e["html"], e["tin"], e["tout"])
    # intro: the opening hold (thumbnail design) must exist; outro: payoff in title type + voiced sign-off card with room to land
    op = tl["opening"]
    if op.get("hook_text"):  # Max 12-17: the opener's hook strip was up 0.3 s; it is read like any quote
        quote("opening hook", op["hook_text"], op["hook_in"], op["end"])
    if tl["opening"]["end"] < OPENING_MIN:
        fails.append(f"no intro: the title hold is {tl['opening']['end']:.2f} s (needs >= {OPENING_MIN})")
    p = tl.get("payoff")
    if not p or len(p["lines"]) < 2:
        fails.append("no payoff screen (2+ lines in title type) before the sign-off")
    if not tl.get("echo") and not any(i["kind"] == "pull" for b in tl["beats"] for i in b["items"]):
        fails.append("the closing has neither a pull quote nor an echo quote")
    outro = tl["total"] - tl["signoff"]["start"]
    if outro < OUTRO_MIN:
        fails.append(f"outro card is {outro:.2f} s (needs >= {OUTRO_MIN}) so the sign-off cannot land")
    fails += length_problems(tl)
    import polish  # Max 2026-12-18: polish gates (crisp captures, no flashing, hook beat); bound to productions from 12-18
    fails += polish.timeline_problems(tl)
    return fails


def lint_production(prod):
    """(fails, warnings) from the production file: the hot-to-cold numbers must be on screen, in a minute."""
    fails, warns = [], []
    shown = {i.get("g") for b in prod["beats"] for i in b.get("show", [])}
    heats = [g["card"]["heat"] for n, g in prod["graphics"].items() if g.get("card") and n in shown]
    if len(heats) < MIN_CARDS:
        fails.append(f"only {len(heats)} headline cards with a heat number on screen (needs >= {MIN_CARDS}: hottest, calmest and one between)")
    elif max(heats) - min(heats) < HEAT_SPREAD:
        fails.append(f"the cards' heat runs {min(heats)}-{max(heats)}, a spread under {HEAT_SPREAD}: show the hottest and the calmest")
    import punct  # Max 2026-12-17: accurate punctuation (periods, question marks) on everything a video says or shows
    for b in prod["beats"]:
        fails += punct.line_problems(b["line"], f"beat {b.get('id', '?')} line")
    if prod.get("signoff"):
        fails += punct.line_problems(prod["signoff"]["line"], "signoff line")
    text = " ".join(b["line"] for b in prod["beats"]) + " " + " ".join(i.get("strip", "") for b in prod["beats"] for i in b.get("show", []))
    if not BAND_WORDS.search(text):
        warns.append("no band word voiced or on screen (played down / played up / running hot / calm): the hot-to-cold read is missing")
    return fails, warns
