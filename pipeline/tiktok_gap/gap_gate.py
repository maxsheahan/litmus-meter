#!/usr/bin/env python3
"""The checks on a "What TikTok left out" video before it renders. gap_build.py runs them; nothing renders until they pass.

  gap_gate.py <gap.json>     exit 0 = pass, 1 = the problems, one per line
"""
import datetime as dt, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiktok_count as C  # noqa: E402

TYPES = ("number", "tally", "card", "ask")
OVERCLAIM = re.compile(r"\b(nobody|no one|no-one|every feed|most feeds|all of tiktok|entire feed)\b", re.I)
ON_THIS = re.compile(r"\b(?:on|about|covering) this\b|\bfound (?:on|about) (?:that|it)\b", re.I)
MOST = 6      # a nightly video has no one to weigh a thin count, so most of the ten must be about the claim itself
REPEAT_DAYS = 14
DONE = "/mnt/project-files/tiktok-gap"   # finished videos, one folder each: <date>-<slug>/ with cut-1080.mp4, gap.json, count.json
ONLY_IF = 3   # more than 3 of 10 giving the fact means TikTok did not leave it out


def norm(t):
    return " ".join(re.findall(r"[a-z0-9$%,.']+", C.plain(t))).strip(" .,")


def count_errors(c, texts_dir):
    e, rows = [], c["rows"][:C.READ_N]
    if len(rows) < C.TOP:
        return [f"count: only {len(rows)} TikToks; a top 10 needs 10"]
    if [r["views"] for r in rows] != sorted((r["views"] for r in rows), reverse=True):
        e.append("count: rows are not in order of views")
    if not c.get("fact_forms"):
        e.append("count: run `tiktok_count.py read` first")
    for i, r in enumerate(rows, 1):
        w = f"count: No. {i} ({r['account']})"
        p = os.path.join(texts_dir, r["id"] + ".txt")
        if not os.path.exists(p):
            e.append(f"{w} was not read (no {p})"); continue
        rd = r.get("read") or {}
        if rd.get("said") in (None, "none") and not r.get("silent"):
            e.append(f'{w}: nothing heard; read it another way, or set "silent": "<how you know nobody speaks>"')
        if not rd.get("screen"):
            e.append(f"{w}: the on-screen text was not read")
        if not isinstance(r.get("says"), bool):
            e.append(f'{w}: "says" is not filled in; read texts/{r["id"]}.txt in full'); continue
        if r["says"] and (not r.get("quote") or norm(r["quote"]) not in norm(open(p).read())):
            e.append(f"{w}: says it, but its quote is not word for word in its text")
        if not r["says"] and r.get("hit") and not r.get("why_not"):
            e.append(f'{w}: its text has {r["hit"]} but "says" is false; give "why_not"')
    for r in c.get("check") or []:
        if r["views"] >= rows[C.TOP - 1]["views"] and not r.get("why_out"):
            e.append(f'count: {r["account"]} {r["id"]} ({r["views"]:,} views) would make the top 10; `tiktok_count.py keep` it or give "why_out"')
    if not e and C.tally(c)["n"] > ONLY_IF:
        e.append(f"count: {C.tally(c)['n']} of 10 gave the fact, so TikTok did not leave it out. Pick another fact or story.")
    return e


def claim_errors(g, c, texts_dir):
    """12-26, food stamps: "the ten TikToks we found on this", and one of the ten was about the order. The words follow the count."""
    e, off = [], []
    if not str(c.get("claim", "")).strip():
        e.append('count: "claim" is empty: name the exact thing the clip\'s claim is about ("Trump\'s food stamp fraud order")')
    for i, r in enumerate(c["rows"][:C.TOP], 1):
        w, p = f"count: No. {i} ({r['account']})", os.path.join(texts_dir, r["id"] + ".txt")
        if not isinstance(r.get("on_claim"), bool):
            e.append(f'{w}: "on_claim" is not filled in: is it about the claim itself, or only the wider story?')
        elif not r["on_claim"]:
            off.append(r)
            if not str(r.get("about", "")).strip():
                e.append(f'{w}: not on the claim, so say what it is "about"')
        elif not norm(r.get("claim_quote", "")) or not os.path.exists(p) or norm(r["claim_quote"]) not in norm(open(p).read()):
            e.append(f'{w}: "on_claim" is true, but its "claim_quote" is not word for word in its text')
    if e or not off:
        return e
    if len(off) == C.TOP:
        return ["count: none of the 10 is about the claim, so they cannot have left its fact out. Pick another fact or story."]
    n, covers = C.on_claim(c), norm(c.get("covers", ""))
    if not covers:
        return [f'count: only {n} of the 10 are on the claim: put what all ten cover in "covers" ("the farm bill and food stamps")']
    tallies = [s for s in g.get("scenes") or [] if s.get("type") == "tally"]
    for where, t in [("the tally line", str(s.get("line", ""))) for s in tallies] + [("the caption", str((g.get("caption") or {}).get("text", "")))]:
        if covers not in norm(t):
            e.append(f'{where} must say what the ten cover ("{c["covers"]}"): only {n} of the 10 are on the claim')
    for t in (f"{s.get('line', '')} {s.get('text', '')}" for s in tallies):
        if ON_THIS.search(t):
            e.append(f'the tally says "{ON_THIS.search(t).group(0)}", and only {n} of the 10 are on the claim')
    return e


def finished(root=None):
    """[(folder name, gap, count)] of the videos already made."""
    out = []
    for d in sorted(glob.glob(os.path.join(root or os.environ.get("LITMUS_GAP_DONE") or DONE, "*"))):
        if all(os.path.exists(os.path.join(d, f)) for f in ("cut-1080.mp4", "gap.json", "count.json")):
            out.append((os.path.basename(d), json.load(open(os.path.join(d, "gap.json"))), C.load(d)))
    return out


def rejected():
    """Quotes Max has turned down (rejected_quotes.txt), so no video shows, reads or captions one again."""
    return [l.split("|")[0].strip() for l in open(os.path.join(HERE, "rejected_quotes.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")]


def words_shown(g):
    """Every word of gap.json that reaches the video, the caption or the cover."""
    def walk(v):
        return " ".join(map(walk, v.values() if isinstance(v, dict) else v)) if isinstance(v, (dict, list)) else str(v)
    return norm(walk({k: g.get(k) or "" for k in ("clip", "missing", "hook", "scenes", "caption", "cover")}))


def nightly_errors(g, c, done):
    """The scheduled run (Max 12-29) builds with no one reading the script first, so a thin or repeated story is refused here."""
    e, n = [], C.on_claim(c)
    if n < MOST:
        e.append(f"nightly: only {n} of the 10 are about the claim itself; at least {MOST} must be. Pick another story, or make no video tonight.")
    try:
        day = dt.date.fromisoformat(str(g.get("date", "")))
    except ValueError:
        return e + ['nightly: "date" must be today, YYYY-MM-DD']
    for name, og, oc in done:
        try:
            age = (day - dt.date.fromisoformat(str(og.get("date", "")))).days
        except ValueError:
            continue
        same = [k for k, a, b in (("story", c.get("topic"), oc.get("topic")), ("claim", c.get("claim"), oc.get("claim")),
                                  ("source quote", (g.get("missing") or {}).get("quote"), (og.get("missing") or {}).get("quote"))) if a and b and norm(a) == norm(b)]
        if 0 < age <= REPEAT_DAYS and same:
            e.append(f"nightly: the same {same[0]} as {name}. Pick another story.")
        elif age == 0 and name != f"{day}-{g.get('slug', '')}":
            e.append(f"nightly: tonight already has a video, {name}")
    return e


def errors(g, c, base):
    texts = os.path.join(base, "texts")
    e = count_errors(c, texts) + claim_errors(g, c, texts)
    if g.get("held") is True and not str(g.get("script_ok", "")).strip():
        e += nightly_errors(g, c, finished())
    shown = re.sub(r"[^a-z0-9 ]", "", words_shown(g))
    e += [f'Max turned this quote down: "{q}". Use another, or cut the scene.' for q in rejected() if re.sub(r"[^a-z0-9 ]", "", norm(q)) in shown]
    clip, miss, sc = g.get("clip") or {}, g.get("missing") or {}, g.get("scenes") or []
    for k in ("fact", "condition", "source", "url", "quote"):
        if not str(miss.get(k, "")).strip():
            e.append(f"missing.{k} is empty: the left-out fact needs its condition, its primary source and the source's own words")
    if miss.get("url") and re.search(r"tiktok\.com|litmus", miss["url"]):
        e.append("missing.url must be the primary source, not TikTok or our own page")
    for k in ("speaker", "said", "source"):
        if not str(clip.get(k, "")).strip():
            e.append(f"clip.{k} is empty: the video opens on a named person saying the line")
    if not 1.5 <= float(clip.get("secs", 0)) <= 8:
        e.append("clip.secs must be 1.5 to 8")
    h = g.get("hook") or {}
    if norm(h.get("big", "")) != norm(miss.get("fact", "")) or not h.get("big"):
        e.append("hook.big must be missing.fact: the fact is on screen from the first frame (12-22 took 12 s and stopped at 133 views)")
    if norm(miss.get("condition", "")) not in norm(" ".join(str(h.get(k, "")) for k in ("side", "below"))):
        e.append("the hook must carry missing.condition")
    if not clip.get("speaker", "?").split()[-1].lower() in str(h.get("top", "")).lower():
        e.append("hook.top must name the speaker")
    q = re.findall(r"[\u201c\"]([^\u201d\"]+)[\u201d\"]", h.get("top", ""))
    if any(norm(x) not in norm(clip.get("said", "")) for x in q):
        e.append("hook.top quotes words that are not in clip.said")
    types = [s.get("type") for s in sc]
    if any(t not in TYPES for t in types):
        e.append(f"scene types are {', '.join(TYPES)}")
    if types.count("tally") != 1 or types[-1:] != ["ask"] or types[:1] != ["number"]:
        e.append("scenes: the fact first (number), one tally, and the question last (ask)")
    for i, s in enumerate(sc):
        l = str(s.get("line", "")).strip()
        if not l or l[-1] not in ".?!":
            e.append(f"scene {i + 1}: its spoken line must be there and end in . ? or !")
        if OVERCLAIM.search(l + " " + str(s.get("text", ""))):
            e.append(f"scene {i + 1}: claims more than ten TikToks can show ({OVERCLAIM.search(l + ' ' + str(s.get('text', ''))).group(0)})")
        if s.get("type") == "tally" and "we found" not in l.lower():
            e.append('the tally line must say "the ten most-viewed TikToks we found"')
        if s.get("type") in ("number", "card") and not s.get("source"):
            e.append(f"scene {i + 1}: names no source on screen")
        d = s.get("doc")
        if d and not (d.get("quote") and (d.get("pdf") or d.get("url") or d.get("card"))):
            e.append(f"scene {i + 1}: doc needs a quote and one of pdf, url or card")
    if sc and sc[-1].get("type") == "ask" and not sc[-1].get("line", "").strip().endswith("?"):
        e.append("the last line is a question")
    n = sum(len(str(s.get("line", "")).split()) for s in sc)
    if n > 78:
        e.append(f"the anchor reads {n} words; 78 is the most that fits under 35 s")
    cap = g.get("caption") or {}
    text, tags = str(cap.get("text", "")), cap.get("hashtags") or []
    if "litmusreport.com" not in text or not 3 <= len(tags) <= 5:
        e.append("caption: needs litmusreport.com and 3 to 5 hashtags")
    if clip.get("speaker", "?") not in text:
        e.append("caption: names the speaker in full")
    quotes = [x for x in re.findall(r"[\u201c\"]([^\u201d\"]+)[\u201d\"]", text) if len(x.split()) >= 3]
    said = [x for x in quotes if norm(x) in norm(clip.get("said", ""))]
    if not said or any(norm(x) not in norm(miss.get("quote", "")) for x in quotes if x not in said):
        e.append("caption: needs the speaker's own words (3 or more) from clip.said; any other quotation must be word for word from missing.quote")
    if OVERCLAIM.search(text):
        e.append("caption: claims more than ten TikToks can show")
    cv = g.get("cover") or {}
    if cv.get("tag") != "What TikTok left out" or not cv.get("missing"):
        e.append('cover: needs the tag "What TikTok left out" and the missing fact (pipeline/examples/tiktok-cover.md)')
    if norm(cv.get("said", "")) and norm(clip.get("said", "")) not in norm(cv["said"]) and norm(cv["said"]) not in norm(clip.get("said", "")):
        e.append("cover: said is not the line in the clip")
    return e


def main():
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    e = errors(json.load(open(sys.argv[1])), C.load(base), base)
    print("\n".join("FAIL " + x for x in e) if e else "gate: pass")
    sys.exit(1 if e else 0)


if __name__ == "__main__":
    main()
