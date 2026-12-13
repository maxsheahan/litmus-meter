#!/usr/bin/env python3
"""Pre-upload gate: everything the video, its title, thumbnail and social post say must match the page it sits on.

Max 2026-12-12: "we're deleting too much". A video that disagreed with its page (1 of 7 vs the page's 15 of 38) had to
be replaced after it was public. This check runs BEFORE upload so a video never has to be pulled.

Checks, against the story as the built site carries it (story.json, with sagaRead when the story is in a saga):
  - played-down count: the card label, the thumbnail tally (if it has one), the social line and the narration all say the page's count
    (sagaRead when present, else underplayRead), the narration in words ("fifteen of thirty-eight");
  - outlets: the number of outlet dots = story.outletCount; the narration's outlet count, when it gives one, is the same;
  - heat: calmest and hottest on the card, thumbnail and social line = story phMin / phMax (to one decimal);
  - title: starts "Daily Deep Dive: ", at most 90 characters, and the thumbnail headline words are in it;
  - thumbnail heat dots = the card's outlet heats.
Usage: python3 page_match.py <run dir>   (reads story.json data.json thumb.json package.json vo/lines.json); exit 1 lists
every mismatch.
"""
import json, os, re, sys

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    return str(n)


def page_count(story):
    r = story.get("sagaRead") if (story.get("sagaRead") or {}).get("judged") else story.get("underplayRead") or {}
    return (r.get("playedDown"), r.get("judged")) if r.get("judged") else None


def check(story, data, thumb, pkg, lines):
    errs = []
    f1 = lambda x: f"{float(x):.1f}"
    lo, hi = f1(story["phMin"]), f1(story["phMax"])
    said = " ".join(x["text"] for x in lines).lower()
    social = pkg.get("social_text", "")
    pc = page_count(story)
    if pc and pc[0]:
        n, m = pc
        if not (data.get("played") or {}).get("label", "").startswith(f"{n} OF {m} "):
            errs.append(f"card played-down label {(data.get('played') or {}).get('label')!r} is not the page's {n} of {m}")
        if thumb.get("tally") is not None and f"{n} of {m}" not in re.sub(r"[_*]", "", thumb["tally"]):
            errs.append(f"thumbnail tally {thumb.get('tally')!r} is not the page's {n} of {m}")
        if f"{n} of {m}" not in social:
            errs.append(f"social line does not say the page's {n} of {m}")
        if f"{words(n)} of {words(m)}" not in said:
            errs.append(f"narration does not say {words(n)} of {words(m)} (the page's count)")
    elif data.get("played"):
        errs.append("the card shows a played-down pair but the page has no played-down count")
    oc = story.get("outletCount")
    if oc and len(data["outlets"]) != oc:
        errs.append(f"card shows {len(data['outlets'])} outlets, the page says {oc}")
    mo = re.search(r"\b(" + "|".join(ONES[2:] + TENS[2:]) + r")[\w-]* outlets\b", said)
    if mo and oc and not said.count(f"{words(oc)} outlets"):
        errs.append(f"narration says {mo.group(0)!r}, the page says {oc} outlets")
    heats = [o["heat"] for o in data["outlets"]]
    if (f1(min(heats)), f1(max(heats))) != (lo, hi):
        errs.append(f"card heat {f1(min(heats))}-{f1(max(heats))} is not the page's {lo}-{hi}")
    if f"{lo} to {hi}" not in social:
        errs.append(f"social line does not say heat {lo} to {hi}")
    if thumb.get("heat") is not None:  # the 12-12 layout; the 12-13 one-face layout has no heat lane
        td = sorted(f1(x) for x in (thumb.get("heat") or {}).get("dots", []))
        if td != sorted(f1(x) for x in heats):
            errs.append("thumbnail heat dots are not the card's outlet heats")
    t = pkg.get("title", "")
    if not t.startswith("Daily Deep Dive: ") or len(t) > 90:
        errs.append(f"title {t!r} must start 'Daily Deep Dive: ' and be at most 90 characters")
    hw = re.sub(r"[_*]", "", thumb.get("headline", "")).lower()
    if hw and hw not in t.lower():
        errs.append(f"thumbnail headline {hw!r} is not in the title")
    for p in thumb.get("panels") or []:  # the thumbnail's face must be someone the title names
        if p.get("name") and p["name"].lower() not in t.lower():
            errs.append(f"thumbnail name {p['name']!r} is not in the title")
    if not social.startswith(t):
        errs.append("social line 1 is not the title")
    return errs


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: page_match.py <run dir>")
    d = sys.argv[1]
    j = lambda p: json.load(open(os.path.join(d, p)))
    errs = check(j("story.json"), j("data.json"), j("thumb.json"), j("package.json"), j("vo/lines.json"))
    if errs:
        print("PAGE MISMATCH (do not upload):\n  " + "\n  ".join(errs)); sys.exit(1)
    print("page_match: PASS")


if __name__ == "__main__":
    main()
