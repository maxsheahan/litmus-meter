#!/usr/bin/env python3
"""The "Just the facts" block (Max, 2026-12-17: lead with plain facts and background before any headline or spin;
"any video from here on out gets it"). One home for the rule; every funnel imports it:
  - the Deep Dive page carries `justFacts` in its data file (litmus-private deepDiveSkill.ts justFactsProblems runs the SAME
    rules; its BANNED list is a copy of this one, and headlines check_production re-validates the page's block here, so a
    page that slipped past the TS gate still stops the video)
  - headlines videos: check_production.py (page has the block, the first beat after the opening shows it word for word)
  - Shorts, interview Shorts, countdowns: check_short.py item 38 (spec.justFacts, on screen in the opening)

Shape: {"who": [{"name", "line", "source"}], "facts": [{"text", "source"}]}
  who    one flat line per named person: office, what the office does, a documented fact about them; a source URL
  facts  3-5 verifiable lines on the page / headlines video; 1-2 on a Short; each with a source URL
Neutral by construction: no evaluative words (BANNED), no question or exclamation, every line <= LINE_MAX characters,
every line sourced to a primary document (https URL). The exempt list holds the only pieces made before the rule.
"""
import json, re, sys

FACTS_FROM = "2026-12-17"          # effective the moment it merged (Max: "from here on out"); exemptions below
BLOCK_MIN, BLOCK_MAX = 3, 5        # facts on a Deep Dive page or headlines video
SHORT_MIN, SHORT_MAX = 1, 2        # facts on a Short's intro card
LINE_MAX = 200
SHORT_LINE_MAX = 140               # an intro card is read in 2-3 seconds
BANNED = ("slams blasts destroys destroyed rips torches eviscerates explosive shocking stunning outrageous bombshell "
          "disastrous corrupt lied lies liar scandal scandalous controversial radical extremist far-right far-left "
          "left-wing right-wing woke fake false-flag shameful disgraceful incredible unbelievable historic massive "
          "huge crisis chaos").split()
# the in-progress pieces made before the rule: the 12-17 veto Deep Dive and its video, the four Warren Shorts
EXEMPT_DEEP_DIVE_SLUGS = ("epstein-files-transparency-act-ii-becomes-law-e9v4tm",)
EXEMPT_SHORT_PATTERNS = (r"veto", r"warren.*(axios|bessent|cbs|state|cantor)", r"(axios|bessent|cbs|cantor).*warren")
URL = re.compile(r"^https://[^\s/]+\.[^\s/]+/\S*$")


def _lines(b):
    return [w.get("line", "") for w in b.get("who", [])] + [f.get("text", "") for f in b.get("facts", [])]


def card_lines(b):
    """The block's lines in the order they are shown: who-is lines first, then the facts."""
    return _lines(b)


def validate(b, short=False):
    """Plain-sentence problems; empty = the block meets the rule."""
    out = []
    if not isinstance(b, dict): return ["justFacts is missing: every piece leads with the facts block (who is who, what happened, each with a source)"]
    who, facts = b.get("who") or [], b.get("facts") or []
    lo, hi = (SHORT_MIN, SHORT_MAX) if short else (BLOCK_MIN, BLOCK_MAX)
    if not who: out.append("justFacts: no who-is line (one flat line per named person: office, what it does, one documented fact)")
    if not lo <= len(facts) <= hi: out.append(f"justFacts: {len(facts)} fact lines (needs {lo}-{hi})")
    for i, w in enumerate(who):
        if not str(w.get("name", "")).strip(): out.append(f"justFacts: who-is line {i + 1} names no one")
        elif str(w["name"]).lower() not in str(w.get("line", "")).lower(): out.append(f'justFacts: the who-is line for {w["name"]} does not name them')
    for label, rows, key in (("who-is", who, "line"), ("fact", facts, "text")):
        for i, r in enumerate(rows):
            t = str(r.get(key, "")).strip()
            if not t: out.append(f"justFacts: {label} line {i + 1} is empty"); continue
            
            cap = SHORT_LINE_MAX if short else LINE_MAX
            if len(t) > cap: out.append(f'justFacts: {label} line is {len(t)} characters (max {cap}): "{t[:40]}..."')
            if "?" in t or "!" in t: out.append(f'justFacts: {label} line is a question or an exclamation, not a fact: "{t[:50]}"')
            bad = sorted({w for w in re.findall(r"[a-z][a-z-]*", t.lower()) if w in BANNED or any(len(b) >= 6 and w.startswith(b) for b in BANNED)})
            if bad: out.append(f'justFacts: {label} line uses spin words {bad}: "{t[:50]}"')
            if not URL.match(str(r.get("source", ""))): out.append(f'justFacts: {label} line has no https source: "{t[:50]}"')
    return out


def short_row(spec, names, norm_words):
    """(status, [messages]) for check_short item 38: spec.justFacts valid and shown word for word on the opening card
    (spec.opening top / bottom / facts). status is PASS, FAIL or N/A (the exempt pieces made before the rule)."""
    if exempt_short(*names): return "N/A", ["a piece made before the rule (EXEMPT_SHORT_PATTERNS)"]
    probs = validate(spec.get("justFacts"), short=True)
    if probs: return "FAIL", probs
    op = spec.get("opening") or {}
    shown = " ".join(norm_words(re.sub(r"<[^>]+>", " ", " ".join([op.get("top", ""), op.get("bottom", ""), op.get("facts", "")]))))
    miss = [ln for ln in card_lines(spec["justFacts"]) if " ".join(norm_words(ln)) not in shown]
    if miss: return "FAIL", ["the opening card (opening.top / bottom / facts) does not show these lines word for word: " + "; ".join(m[:60] for m in miss)]
    return "PASS", [f'justFacts: {len(spec["justFacts"]["who"])} who-is line(s), {len(spec["justFacts"]["facts"])} fact(s), each sourced, all on the opening card word for word']


def applies_page(date, slug=""):
    return str(date) >= FACTS_FROM and slug not in EXEMPT_DEEP_DIVE_SLUGS


def exempt_short(*names):
    s = " ".join(str(n).lower() for n in names)
    return any(re.search(p, s) for p in EXEMPT_SHORT_PATTERNS)


def norm(s):
    s = str(s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip().lower()


if __name__ == "__main__":
    b = json.load(open(sys.argv[1])); p = validate(b.get("justFacts", b), short="--short" in sys.argv)
    print("\n".join(p) or "facts_block: PASS"); sys.exit(1 if p else 0)
