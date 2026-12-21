#!/usr/bin/env python3
"""The "Just the facts" block (Max, 2026-12-17: lead with plain facts and background before any headline or spin;
"any video from here on out gets it"). One home for the rule; every funnel imports it:
  - the Deep Dive page carries `justFacts` in its data file (litmus-private deepDiveSkill.ts justFactsProblems runs the SAME
    rules; its BANNED list is a copy of this one, and headlines check_production re-validates the page's block here, so a
    page that slipped past the TS gate still stops the video)
  - headlines videos: check_production.py (page has the block, the first beat after the opening shows it word for word)
  - Shorts, interview Shorts, countdowns: check_short.py item 38 (spec.justFacts valid) and check_spotlight.py S8 (the card is drawn
    in the finished file for its whole dwell; intro_render.mjs draws it after the intro's last hit)

Shape: {"who": [{"name", "line", "source"}], "facts": [{"text", "source"}], "tests": [{"claim", "fact", "noSource"?}]}  (tests: pages and headlines videos only)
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
# A fact line that says nobody gives the number (Max 2026-12-17): the honest line when no report counts the thing that tests a claim.
NO_SOURCE = re.compile(r"\bno (report|outlet|source|article)\b", re.I)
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
    if not short: out += claim_tests(b)
    return out


def claim_tests(b):
    """Max 2026-12-17: any fact that tests a stated reason or claim in the story belongs in the block, even a small number ("every
    fact's important, not just the big ones"). b["tests"] = [{"claim", "fact": index into facts, "noSource": bool}]: the stated
    reason(s) the story turns on, each tied to the fact line that tests it. If no report gives the number, that fact line says so
    ("No report we read counts ...") and the entry is marked noSource. A page or headlines video with no tests entry fails."""
    facts, tests = b.get("facts") or [], b.get("tests") or []
    if not tests: return ["justFacts: no tests entry: name the stated reason or claim the story turns on and the fact line that tests it (or a fact line saying no report gives the number, with noSource)"]
    out = []
    for t in tests:
        claim, i = str(t.get("claim", "")).strip(), t.get("fact")
        if not claim: out.append("justFacts: a tests entry names no claim")
        elif not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < len(facts): out.append(f'justFacts: the tests entry for "{claim[:40]}" points at no fact line (fact: {i})')
        elif bool(NO_SOURCE.search(str(facts[i].get("text", "")))) != bool(t.get("noSource")):
            out.append(f'justFacts: the tests entry for "{claim[:40]}" ' + ("is marked noSource but its fact line does not say no report gives the number" if t.get("noSource") else "points at a fact line that says no report gives the number, so mark it noSource"))
    return out


COMPLETE_FROM = "2026-12-18"       # the completeness rubric below binds pages dated from here (the 12-17 veto page is graded by it, not failed)
CARRIED_BY = 3                     # a fact-map entry carried by this many reports must be in the block or omitted with a reason
OMIT_WHY_MIN = 15                  # characters: "not important" is not a reason
NUM = re.compile(r"\d[\d,.]*\d|\d")


def _nums(s):
    return {n.rstrip(".,") for n in NUM.findall(re.sub(r"<[^>]+>", " ", str(s)))}


def _line(b, ref):
    kind, _, i = str(ref).partition(":")
    rows = {"who": [w.get("line", "") for w in b.get("who") or []], "facts": [f.get("text", "") for f in b.get("facts") or []]}.get(kind)
    return rows[int(i)] if rows is not None and i.isdigit() and int(i) < len(rows) else None


def completeness(page):
    """Max 2026-12-17 ("every fact's important, not just the big ones"): the block must carry what the story's own fact map and its
    BREAKING line carry. page = the Deep Dive data file. Returns [(rule, problem)]; empty = complete.
      K1 every number in the page's BREAKING/latest line is in the block (a block that says "would have become law" after the override fails)
      K2 every fact-map entry carried by CARRIED_BY+ reports has justFacts.covers[id] = {"line": "facts:N"|"who:N"} (that line holds every
         number of the entry) or {"omit": reason of OMIT_WHY_MIN+ characters}; an entry with no number is covered by any named line.
      K3 covers names only ids that exist (no padding)"""
    b = page.get("justFacts") or {}
    out = []
    html = str(page.get("bodyHtml", ""))
    m = re.search(r'class="dd-breaking"[^>]*>.*?</span>(.*?)</p>', html, re.S)
    breaking = (m.group(1) if m else "") + " " + str((page.get("latest") or {}).get("text", ""))
    have = _nums(" ".join(_lines(b)))
    for n in sorted(_nums(breaking) - have):
        out.append(("K1", f'the BREAKING line carries the number {n} and the block does not: the block states the latest outcome, not the day-old one'))
    fmap, mx, covers = page.get("facts") or [], page.get("MX") or [], b.get("covers") or {}
    if not isinstance(fmap, list): fmap = []
    ids = {f.get("id") for f in fmap}
    for k in covers:
        if k not in ids: out.append(("K3", f'covers names "{k}", which is not in the fact map'))
    for f in fmap:
        fid = f.get("id")
        n = sum(1 for r in mx if (r.get("facts") or {}).get(fid))
        if n < CARRIED_BY: continue
        c = covers.get(fid)
        if not c: out.append(("K2", f'"{fid}" ({f.get("label", "")}) is in {n} reports and the block neither covers it nor omits it with a reason')); continue
        if "omit" in c:
            if len(str(c["omit"]).strip()) < OMIT_WHY_MIN: out.append(("K2", f'"{fid}" is omitted without a reason of {OMIT_WHY_MIN}+ characters'))
            continue
        line = _line(b, c.get("line"))
        if line is None: out.append(("K2", f'"{fid}" points at {c.get("line")}, which is not a line of the block')); continue
        miss = sorted(_nums(f.get("text", "")) - _nums(line))
        if miss: out.append(("K2", f'"{fid}" ({f.get("label", "")}) says {", ".join(miss)} and the line it points at does not'))
    return out


def grade(page):
    """The rubric as a table for a review reply: (row, PASS|FAIL, evidence). Same rules the gates run."""
    b = page.get("justFacts")
    base = validate(b) if isinstance(b, dict) else ["justFacts is missing"]
    comp = completeness(page) if isinstance(b, dict) else []
    rows = [("R1 shape: who-is line per person, 3-5 sourced facts, no spin, <=200 chars", base)]
    tests = [x for x in base if "tests entry" in x or "noSource" in x]
    rows += [("R2 every stated reason has the fact that tests it (or a marked no-source line)", tests)]
    for rule, label in (("K1", "R3 the latest outcome is in the block"), ("K2", "R4 every fact in 3+ reports is in the block or omitted with a reason"), ("K3", "R5 covers names real fact ids")):
        rows.append((label, [m for r, m in comp if r == rule]))
    return [(r, "PASS" if not p else "FAIL", "; ".join(p) or "ok") for r, p in rows]


FADE = 0.2                          # the card fades in over 0.2 s; the dwell is counted after it
BEAT = 0.661                        # the Straight bed's beat (91 BPM grid; the intro's hits are cut to it)
SHORT_WPS, SHORT_PAD, SHORT_FLOOR = 5.0, 0.7, 2.0   # a two-line Short card is read at 5 words/s (the headlines quote rule is 4/s)


def words(s):
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", str(s))))


def short_dwell(b):
    """Seconds the Short's facts card must stay up: its words / 5 + 0.7 s, never under 2.0 s (intro_render.mjs holds the same)."""
    return round(max(SHORT_FLOOR, sum(words(x) for x in card_lines(b)) / SHORT_WPS + SHORT_PAD), 2)


def short_hold(b):
    """The card's hold: fade-in + dwell, in whole beats, so every later hit stays on the bed's beat grid (check_spotlight S4/S5 read the same)."""
    import math
    return round(math.ceil((short_dwell(b) + FADE) / BEAT - 1e-9) * BEAT, 3)


def short_row(spec, names, norm_words=None):
    """(status, [messages]) for check_short item 38: spec.justFacts is valid. Whether the card is DRAWN, and for how long, is
    check_spotlight S8 on the finished file. status is PASS, FAIL or N/A (the exempt pieces made before the rule)."""
    if exempt_short(*names): return "N/A", ["a piece made before the rule (EXEMPT_SHORT_PATTERNS)"]
    probs = validate(spec.get("justFacts"), short=True)
    if probs: return "FAIL", probs
    return "PASS", [f'justFacts: {len(spec["justFacts"]["who"])} who-is line(s), {len(spec["justFacts"]["facts"])} fact(s), each sourced; the card holds {short_hold(spec["justFacts"])} s (check_spotlight S8 measures it drawn)']


def applies_page(date, slug=""):
    return str(date) >= FACTS_FROM and slug not in EXEMPT_DEEP_DIVE_SLUGS


DD30_ID = re.compile(r"\bdd30\b|-dd30-")  # the Deep Dive's 30-second cut (deep-dive-30s.md): eight beats, no facts beat


def is_dd30(prod):
    """The 30-second cut (pipeline/prompts/deep-dive-30s.md): its eight beats replace the full video's facts beat and spine
    question (the voiced title IS the question). production.json says "format": "dd30" (or carries dd30 in its id)."""
    return str((prod or {}).get("format", "")) == "dd30" or bool(DD30_ID.search(str((prod or {}).get("id", ""))))


def exempt_short(*names):
    s = " ".join(str(n).lower() for n in names)
    return any(re.search(p, s) for p in EXEMPT_SHORT_PATTERNS)


def norm(s):
    s = str(s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip().lower()


if __name__ == "__main__":
    if "--grade" in sys.argv:
        g = grade(json.load(open(sys.argv[sys.argv.index("--grade") + 1])))
        print("\n".join(f"{st}  {r}  | {ev}" for r, st, ev in g)); sys.exit(1 if any(x[1] == "FAIL" for x in g) else 0)
    b = json.load(open(sys.argv[1])); p = validate(b.get("justFacts", b), short="--short" in sys.argv)
    print("\n".join(p) or "facts_block: PASS"); sys.exit(1 if p else 0)
