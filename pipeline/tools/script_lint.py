#!/usr/bin/env python3
"""Anti-pattern gate for the deep-dive narration (vo/lines.json) and brief, run BEFORE voicing.

Max 2026-12-13 on the Vance G20 video: "it says up next Doral, and then the video just ends ... It seemed like the video
was going to talk about [Doral] next, and it never did." The closing line opened with "Next," so it sounded like a
promise of more, then the sign-off came. These checks stop that class of script:

  1. No promise without a payoff: no line teases more ("next,", "up next", "coming up", "stay with us", "later",
     "we'll", "let's", "more on that"). The closing beat opens "What comes next:" and is the only place "next" appears.
  2. Every line a complete sentence: ends with . ? or !, at least 5 words (the sign-off excepted).
  3. Every person introduced: each brief person has `who` (their title, e.g. "Vice President"), and the first line that
     names them says it.
  4. Loaded terms explained: a term from LOADED that the narration uses must be in brief `terms` [{"word", "means"}],
     and its `means` must be read in the same line or the next one (Max 2026-12-13: the "movement" the hot outlet
     attacked was its boogeyman; that context matters).
  5. The closing beat pays off: s5 says next.text's subject and reads next.why; it names no place the narration has not
     already named, unless next.why explains it.
Usage: python3 script_lint.py <brief.json> <lines.json>; exit 1 lists every problem.
"""
import json, re, sys

TEASE = re.compile(r"(^\s*next\b|\bup next\b|\bcoming up\b|\bstay with us\b|\bstay tuned\b|\blater\b|\bwe'll\b|\blet's\b|\bmore on that\b|\bafter the break\b)", re.I)
LOADED = ("globalism", "globalist", "socialism", "woke", "elites", "the movement", "radical left", "far right", "far left",
          "deep state", "open borders", "regime", "amnesty", "mob")


def lint(brief, lines):
    errs = []
    by = {x["seg"]: x["text"] for x in lines}
    for x in lines:
        seg, t = x["seg"], x["text"].strip()
        if seg == "s6":
            continue
        body = t
        if seg == "s5":
            if t.startswith("What comes next:"):
                body = t[len("What comes next:"):]
            else:
                errs.append("s5: open with 'What comes next:' (a label, not a promise of more video)")
        m = TEASE.search(body)
        if m:
            errs.append(f"{seg}: {m.group(0).strip()!r} promises something the video never shows")
        if not re.search(r"[.?!][\"”’)]?$", t):
            errs.append(f"{seg}: not a complete sentence (no final period)")
        if len(t.split()) < 5:
            errs.append(f"{seg}: too short to be a sentence ({t!r})")
    said = [(x["seg"], x["text"]) for x in lines]
    for p in brief.get("people", []):
        who = (p.get("who") or "").strip()
        last = p["name"].split()[-1]
        if not who:
            errs.append(f"person {p['name']}: add 'who' (their title or role, e.g. 'Vice President')")
            continue
        first = next(((s, t) for s, t in said if re.search(rf"\b{re.escape(last)}\b", t)), None)
        if first and who.lower() not in first[1].lower():
            errs.append(f"{first[0]}: first mention of {p['name']} must say who they are ({who!r})")
    terms = {t["word"].lower(): t["means"] for t in brief.get("terms", [])}
    seen = set()
    for i, (s, t) in enumerate(said):
        for w in LOADED:
            if w not in seen and re.search(rf"\b{re.escape(w)}\b", t, re.I):
                seen.add(w)
                if w not in terms:
                    errs.append(f"{s}: {w!r} is a loaded term: add it to brief terms with what it means here")
                else:
                    near = " ".join(x for _, x in said[max(0, i - 1):i + 2]).lower() + " " + (by.get("sw") or "").lower()
                    if terms[w].lower().rstrip(".") not in near:
                        errs.append(f"{s}: {w!r} used without its meaning read in this line or the next")
    if brief.get("loaded_word") and "sw" not in by:
        errs.append("sw: the loaded-word beat needs its line (the word, what it means, how the outlets used it)")
    nx = brief.get("next") or {}
    s5 = by.get("s5", "")
    why = (nx.get("why") or "").strip().rstrip(".")
    if why and why.lower() not in s5.lower():
        errs.append("s5: read next.why aloud, word for word")
    before = " ".join(t for s, t in said if s not in ("s5", "s6"))
    for place in re.findall(r"\bin ([A-Z][a-z]+(?: [A-Z][a-z]+)?)", s5):
        if place not in before and place not in why:
            errs.append(f"s5: {place!r} is new at the end; say why it matters or leave it out")
    return errs


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: script_lint.py <brief.json> <lines.json>")
    errs = lint(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    if errs:
        print("SCRIPT LINT FAILED:\n  " + "\n  ".join(errs)); sys.exit(1)
    print("script_lint: PASS")


if __name__ == "__main__":
    main()
