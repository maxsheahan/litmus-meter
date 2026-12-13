#!/usr/bin/env python3
"""Build the data for the deep-dive story video (cards/story-deepdive.html) from the paper's own reading of the story.

Max 2026-12-12: "Every deep dive needs a video that covers it. Not just gotcha formats." Walter Cronkite (the news told
straight) and John Oliver (one story, in depth) as references, showing the spin and heat.

Two inputs:
  story.json  one entry of the built snapshot's `stories` (the deep dive the paper picked): outlets, heat per report,
              markers, played-down read. Everything about HOW outlets told it comes from here, mechanically, verbatim.
  brief.json  the few lines a person or the run writes (the straight telling): kicker, headline, people (name + photo),
              facts [{big, text}], next {big, text, why}, optional two_marks {A: [...], B: [...]}, optional played_think /
              played_know (a shorter wording of the paper's own played-down pair, same facts).

Gates (exit 1, nothing written): every number in a fact, the next line and the headline appears in the story's own
event statement or assessment; every person's last name appears there; every quoted line, headline and marked word is
verbatim from the story; no fact says "accurate", "calibrated" or "unproven". Names, never jobs; no numbering.

Usage: python3 story_data.py story.json brief.json out.json
"""
import json, re, sys

BANNED = ("accurate", "calibrated", "unproven")


SHORT = {"Washington Examiner": "Wash. Examiner", "Wall Street Journal": "WSJ", "The Washington Post": "Washington Post",
         "Washington Free Beacon": "Free Beacon", "Christian Science Monitor": "CS Monitor"}


def outlet(name):
    n = re.split(r"\s+[—–-]\s+", name)[0].strip()
    return SHORT.get(n, n)


def is_opinion(m):
    h = (m.get("howItWasTold") or "").lower()
    return h.startswith("opinion") or " opinion column" in h[:60] or h.startswith("column") or h.startswith("editorial")


def numbers(s):
    return re.findall(r"\d+(?:[.,]\d+)?", s)


def words(s):
    return len(s.split())


def build(story, brief):
    errs = []
    src = " ".join([story.get("eventStatement") or "", (story.get("assessment") or {}).get("text") or ""])
    src_n = set(n.replace(",", "") for n in numbers(src))
    members = [m for m in story["members"] if isinstance(m.get("composite"), (int, float))]
    if len(members) < 3:
        errs.append(f"only {len(members)} scored reports; a deep-dive video needs at least 3")

    def check_text(label, s):
        for n in numbers(s):
            if n.replace(",", "") not in src_n:
                errs.append(f"{label}: number {n!r} is not in the story's event statement or assessment")
        low = s.lower()
        for w in BANNED:
            if w in low:
                errs.append(f"{label}: uses {w!r}")
        if re.match(r"^\s*(#?\d+[.)]|no\.\s*\d)", s):
            errs.append(f"{label}: numbered (Max 2026-12-10: no numbering outside countdowns)")

    check_text("headline", brief["headline"])
    for i, f in enumerate(brief["facts"]):
        check_text(f"fact {i+1}", f["big"] + " " + f["text"])
    check_text("next", brief["next"]["big"] + " " + brief["next"]["text"])
    # Max 2026-12-13 ("Why are we talking about Doral?"): the closing beat must say why the next event matters to THIS
    # story, not only where and when, and in present or future tense.
    why = (brief["next"].get("why") or "").strip()
    if not why:
        errs.append("next.why: say why what comes next matters to this story (one plain sentence, at most 16 words)")
    else:
        check_text("next.why", why)
        if len(why.split()) > 16:
            errs.append("next.why: at most 16 words")
    for k, v in (("next", brief["next"]["text"]), ("next.why", why)):
        if re.search(r"\bwas (set|expected|scheduled|due|slated) to\b", v, re.I):
            errs.append(f"{k}: say what comes next in the present or future tense, not 'was set to'")
    # Max 2026-12-13 ("a tighter, cleaner, more intentional video"): when the clip or the loaded word already carries
    # what he said, one fact is enough; never repeat on a fact card what the voice just said
    lo = 1 if (brief.get("quote") or brief.get("loaded_word")) else 2
    if not lo <= len(brief["facts"]) <= 4:
        errs.append(f"facts: {lo} to 4 facts")
    for p in brief.get("people", []):
        last = p["name"].split()[-1]
        if last not in src:
            errs.append(f"person {p['name']!r}: not named in the story")

    # how each outlet told it (one dot per outlet: its hottest report)
    by = {}
    for m in members:
        k = outlet(m["outletName"])
        if k not in by or m["composite"] > by[k]["composite"]:
            by[k] = m
    outlets = [{"name": k, "heat": round(float(m["composite"]), 1), "lean": m.get("sourceLean")} for k, m in by.items()]

    # hottest line: the hottest report's strongest marker, a whole sentence of at most 22 words when one exists
    hot_m = max(members, key=lambda m: m["composite"])
    mk = (hot_m.get("excerpt") or {}).get("markers") or []
    hot_line = None
    if mk:
        def rank(x):
            t = x["text"].strip()
            return (x.get("intensity") or 0, t[-1:] in ".!?", -abs(words(t) - 10) if words(t) <= 22 else -99)
        best = max(mk, key=rank)
        hot_line = best["text"].strip()
    if not hot_line:
        hot_line = hot_m["title"]
    hot = {"outlet": outlet(hot_m["outletName"]), "heat": round(float(hot_m["composite"]), 1), "line": hot_line, "opinion": is_opinion(hot_m),
           "note": next((f"\u201c{t['word']}\u201d = {t['means']}" for t in brief.get("terms", []) if t["word"].lower() in hot_line.lower()), None)}

    # two headlines: the hottest and calmest NEWS report (opinion pieces are already in the heat lanes)
    news = [m for m in members if not is_opinion(m)] or members
    a = max(news, key=lambda m: m["composite"])
    bb = min(news, key=lambda m: m["composite"])
    marks = brief.get("two_marks") or {}
    for k, m in (("A", a), ("B", bb)):
        for w in marks.get(k, []):
            if w not in m["title"]:
                errs.append(f"two_marks {k}: {w!r} is not in the headline {m['title']!r}")
    two = {"label": "SAME STORY, TWO HEADLINES",
           "a": {"outlet": outlet(a["outletName"]), "heat": round(float(a["composite"]), 1), "title": a["title"], "mark": marks.get("A", [])},
           "b": {"outlet": outlet(bb["outletName"]), "heat": round(float(bb["composite"]), 1), "title": bb["title"], "mark": marks.get("B", [])}}
    if a is bb:
        errs.append("two headlines: only one news report")

    # played down: the paper's own pair (readersEye), with the count
    played = None
    ur = story.get("underplayRead") or {}
    re_ = story.get("readersEye")
    if re_ and ur.get("playedDown"):
        n_pd, n_j = ur.get("playedDown"), ur.get("judged")
        # The page counts a saga's developments together (litmus-client lib/underplayRead.ts autoRead), so when the run
        # hands over the saga's summed read the video shows the same count as the page it sits on.
        sr = story.get("sagaRead")
        if sr and sr.get("judged"):
            n_pd, n_j = sr.get("playedDown"), sr.get("judged")
        pd_m = next((m for m in story["members"] if m.get("articleId") == re_.get("articleId")), None)
        how = ((pd_m or {}).get("underplay") or {}).get("how") or []
        think = (f"“{brief['played_think'].strip()}”" if brief.get("played_think")
                 else f"“{how[0]}”" if how else re_["think"])
        if brief.get("played_think") and how and brief["played_think"].strip("“”\" ") not in how[0]:
            # a shorter wording is allowed, but it must be words from the report itself
            errs.append("played_think: must be words quoted from the report's own played-down line (underplay.how)")
        know = brief.get("played_know") or re_["know"]
        check_text("played_know", know)
        played = {"label": f"{n_pd} OF {n_j} REPORTS PLAYED IT DOWN" if n_j else "PLAYED DOWN",
                  "from": outlet(re_["outlet"]), "think": think, "knowFrom": re_["knowFrom"], "know": know,
                  "photo": brief.get("played_photo")}

    # footage of the person saying the line (Max 2026-12-13: "Footage when it exists ... never wait on footage")
    quote = None
    q = brief.get("quote")
    if q:
        if q.get("text", "").lower().strip(" .") not in src.lower():
            errs.append("quote.text: the caption must be words the story itself quotes (eventStatement or assessment)")
        for k in ("who", "source", "clip", "secs", "crop"):
            if not q.get(k):
                errs.append(f"quote.{k}: missing")
        if q.get("secs") and not 5 <= float(q["secs"]) <= 16:
            errs.append("quote.secs: 5 to 16 seconds")
        quote = {k: q.get(k) for k in ("text", "who", "source", "clip", "secs", "crop", "label")}

    # the loaded word (Max 2026-12-13): its meaning from the brief, how each outlet used it from loaded_word.py (Part A)
    loaded = None
    lw = brief.get("loaded_word")
    if lw:
        w = lw.get("word", "")
        means = next((t["means"] for t in brief.get("terms", []) if t["word"].lower() == w.lower()), None)
        rec = next((x for x in (story.get("loaded") or {}).get("words", []) if x["word"].lower() in w.lower()), None)
        if not means:
            errs.append(f"loaded_word {w!r}: add it to brief terms with what it means")
        if not rec:
            errs.append(f"loaded_word {w!r}: story has no loaded_word.py reading for it (Part A step 1)")
        if means and rec:
            by = lw.get("by", "")
            labels = [("own voice", "Wrote it as fact"), ("attributed", f"Credited it to {by.split()[-1]}" if by else "Credited it to the speaker"),
                      ("quoted", "Put it in quotes"), ("absent", "Not in what we scored")]
            rows = []
            for use, label in labels:
                outs = [outlet(x["outlet"]) for x in rec["outlets"] if x["use"] == use]
                if outs:
                    rows.append({"use": use, "label": label, "outlets": outs})
            if not any(r["use"] != "absent" for r in rows):
                errs.append(f"loaded_word {w!r}: no outlet used it; leave the beat out")
            loaded = {"word": w, "means": means[0].upper() + means[1:], "by": by, "rows": rows}

    data = {"format": "deep-dive", "slug": story["slug"], "kicker": brief.get("kicker") or "The story",
            "headline": brief["headline"], "people": brief.get("people", []), "facts": brief["facts"],
            "outlets": outlets, "hot": hot, "two": two, "played": played, "next": brief["next"], "loaded": loaded, "quote": quote, "bg": brief.get("bg"),
            "beats": brief.get("beats") or {}, "tail": brief.get("tail", 2.0)}
    return data, errs


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    story = json.load(open(sys.argv[1]))
    brief = json.load(open(sys.argv[2]))
    data, errs = build(story, brief)
    if errs:
        print(json.dumps({"ok": False, "errors": errs}, indent=1))
        sys.exit(1)
    json.dump(data, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"ok": True, "outlets": len(data["outlets"]), "hot": data["hot"], "played": bool(data["played"])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
