#!/usr/bin/env python3
"""Step 1 of the headlines video: check production.json before anything is voiced or rendered. No model calls.

Usage: python3 check_production.py <production.json> [--page <page.html>] [--private <litmus-private>]
  Without --page only the file's own rules run (shape, title words, sign-off, rulings, cue syntax); with it, every
  word that must come from the page is checked against the page's own data (window.__DD / window.__STORY):
  the title count against the outlets in the package, each card's headline and heat against the report, each
  highlight phrase and quote word for word, each fact row's count against the line that says it.
Exit 0 prints "check_production: PASS"; exit 1 lists every problem.

Rules come from Max (2026-12-15/16; the fixed title form retired 2026-12-18 for the spine hook, title.lines): legacy title form ONE <NOUN>. <COUNT> HEADLINES. with the count = outlets in the final
package; the narrator always ends on a voiced sign-off saying litmusreport.com; every highlighted phrase is the page's
own words; the fixed closing beat (pull quote, payoff in title type, voiced sign-off, loop to the title).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from ruling_lint import load_rulings, GLOBAL, norm as rnorm  # noqa: E402
import facts_block  # noqa: E402  (Max 2026-12-17: every video leads with "Just the facts")
import polish  # noqa: E402
import footage, lively  # noqa: E402  (Max 2026-12-23: footage through the middle, an open question)

WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}
CUE = re.compile(r"^(?:(?P<seg>[A-Za-z]\w*):)?(?P<w>start|end|vs|[^#\s]+?)(?:#(?P<n>\d+))?(?P<off>[+-]\d*\.?\d+)?$")
MAX_CHARS = 1500  # voice budget per episode (story_vo.py's cap)


def num_word(n):
    if n < 20: return WORDS[n]
    if n < 100: return TENS[n - n % 10] + ("" if n % 10 == 0 else "-" + WORDS[n % 10])
    return str(n)


def norm(s):
    s = str(s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("[", "").replace("]", "").replace("*", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def page_data(html):
    """The Deep Dive page's own data, as embedded by litmus-private scripts/deep-dive-standalone.mjs."""
    m = re.search(r"window\.__DD=(.*?);window\.__STORY=(.*?);</script>", html, re.S)
    if not m:
        raise ValueError("page has no window.__DD / window.__STORY data (build it with deep-dive-standalone.mjs)")
    return json.loads(m.group(1)), json.loads(m.group(2))


def outlet(name):
    return name.split(" — ")[0].strip()


def cue_ok(c):
    return isinstance(c, str) and CUE.match(c.strip()) is not None


HOOK_FROM = "2026-12-18"  # Max 2026-12-18: the title is the spine hook, not "One <noun>. <count> headlines."


def hook_lines(t):
    """The title lines when valid (2-3 lines, 3-16 characters each, no quotes or markup), else []. The last line is drawn in orange."""
    L = t.get("lines")
    if not (isinstance(L, list) and 2 <= len(L) <= 3 and all(isinstance(x, str) and re.fullmatch(r"[^*_\"]{3,16}", x.strip()) for x in L)): return []
    return [x.strip() for x in L]


def hook_problems(prod, dd=None):
    """[errors] hook then facts (Max 2026-12-18: every Deep Dive video opens on the spine hook, Just the facts right after it): the
    title names a person of the page's spine (dd.spine.people, else any who-is name in justFacts)."""
    if str(prod.get("date", "")) < HOOK_FROM: return []
    lines = hook_lines(prod.get("title", {}))
    if not lines: return []
    people = [str(x) for x in ((dd or {}).get("spine", {}) or {}).get("people", [])]
    if not people: people = [str(w.get("name", "")) for w in (((dd or {}).get("justFacts") or {}).get("who") or [])]
    last = [p.split()[-1].lower() for p in people if p.strip()]
    if last and not any(re.search(r"\b" + re.escape(l) + r"\b", " ".join(lines).lower()) for l in last):
        return [f'the title hook names none of the page\'s people ({", ".join(people)}): the hook is the spine, e.g. "Massie got voted out."']
    return []


PLAIN_FROM = "2026-12-19"  # Max 2026-12-18 on the Massie video: "too opaque ... I kept on saying the bill ... I don't think we mentioned Epstein files or overrode veto. It just said his bill."
VAGUE = re.compile(r"\b(?:the|his|her|their|this|that)\s+(?:bill|law|measure|legislation)\b", re.I)
VAGUE_MAX = 2


def plain_event_problems(prod):
    """[errors] say what happened, plainly (Max 2026-12-18): production.json carries "event": {"terms": [the plain names of what
    happened, e.g. "veto override", "Epstein files"], "why": "<why it matters, e.g. overriding a veto takes two thirds of both
    chambers>"}. Every term is spoken in the hook or the facts beat, the why is spoken in the facts beat, and the voice lines say
    "the bill" / "his bill" (or law, measure) at most twice in all: name the thing instead."""
    if str(prod.get("date", "")) < PLAIN_FROM: return []
    ev = prod.get("event") or {}
    terms = [str(t).strip() for t in (ev.get("terms") or []) if str(t).strip()]
    why = str(ev.get("why", "")).strip()
    if not terms or not why:
        return ['no "event" block: add {"terms": [the plain names of what happened, e.g. "veto override", "Epstein files"], "why": "<why it matters>"} and say them in the hook and the facts beat']
    beats = {b.get("id"): b for b in prod.get("beats", [])}
    def norm(x): return re.sub(r"[^a-z0-9 ]+", " ", str(x).lower().replace("’", "'"))
    early = norm(beats.get("b0", {}).get("line", "") + " " + beats.get("facts", {}).get("line", ""))
    out = [f'the hook and the facts beat never say "{t}": name what happened in plain words before any headline' for t in terms if norm(t).strip() not in early]
    if norm(why).strip() not in norm(beats.get("facts", {}).get("line", "")):
        out.append(f'the facts beat never says why it matters ("{why}"): say it in the facts line, word for word')
    lines = [b.get("line", "") for b in prod.get("beats", [])] + [str((prod.get("signoff") or {}).get("line", ""))]
    lines = [l for l, b in zip(lines, prod.get("beats", []) + [{}]) if not b.get("bite")]  # a speaker's own words are theirs
    n = sum(len(VAGUE.findall(l)) for l in lines)
    if n > VAGUE_MAX:
        out.append(f'the voice says "the bill" / "his bill" {n} times (at most {VAGUE_MAX}): name it ("the Epstein files bill", "the veto override")')
    return out


BALANCE_FROM = "2026-12-19"
HOT = 3.5   # a headline card at or above this heat is a "hot" card
LEFT, RIGHT = {"left", "center-left"}, {"right", "center-right"}
OUTLETS_REL = os.path.join("scripts", "inhouse", "curated", "outlets.json")


def _okey(n):
    n = str(n).split(" — ")[0].strip().lower()
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"^the\s+", "", n))


def load_leans(private=None):
    """{outlet key: lean} from litmus-private's curated outlets.json (each outlet's AllSides lean). Looks in --private,
    $LITMUS_PRIVATE, ~/litmus-private and the clones beside this repo; None when none is found (the check then fails)."""
    cands = [private, os.environ.get("LITMUS_PRIVATE"), os.path.expanduser("~/litmus-private"),
             os.path.join(HERE, "..", "..", "..", "litmus-private"), "/home/user/litmus-private", "/tmp/lp"]
    for c in cands:
        f = c and os.path.join(c, OUTLETS_REL)
        if f and os.path.exists(f): break
    else:
        return None
    out = {}
    def walk(v):
        if isinstance(v, dict):
            if v.get("lean"):
                for n in [v.get("name"), v.get("key")] + [x.get("name") for x in v.get("feeds", []) if isinstance(x, dict)]:
                    if n: out[_okey(n)] = v["lean"]
            for x in v.values(): walk(x)
        elif isinstance(v, list):
            for x in v: walk(x)
    walk(json.load(open(f)))
    return out


def balance_problems(prod, story, leans):
    """[errors] Max 2026-12-18 (all three hot Massie cards leaned left until PR 262): when the video shows two or more hot
    headline cards (heat >= HOT), they include one from each side (left / center-left and right / center-right), unless the
    page has no hot report from the missing side. The same holds for the thumbnail's cards. Leans come from outlets.json."""
    if str(prod.get("date", "")) < BALANCE_FROM: return []
    if leans is None: return [f"cannot check left/right balance: no litmus-private {OUTLETS_REL} found (pass --private <litmus-private>)"]
    side = lambda o: "L" if leans.get(_okey(o)) in LEFT else "R" if leans.get(_okey(o)) in RIGHT else None
    hot_on_page = {"L": [], "R": []}
    for m in story.get("members", []):
        s = side(outlet(m.get("outletName", "")))
        if s and m.get("composite") is not None and float(m["composite"]) >= HOT and outlet(m["outletName"]) not in hot_on_page[s]:
            hot_on_page[s].append(outlet(m["outletName"]))
    G = prod.get("graphics", {})
    shown = {it.get("g") for b in prod.get("beats", [])[1:] for it in b.get("show", [])}
    sets = [("headline cards", [G[k]["card"] for k in G if k in shown and G[k].get("card")]),
            ("thumbnail cards", prod.get("thumbnail", {}).get("cards", []))]
    out = []
    for label, cards in sets:
        hot = [c for c in cards if float(c.get("heat", 0)) >= HOT]
        if len(hot) < 2: continue
        sides = {side(c["outlet"]) for c in hot}
        for s, name in (("L", "left"), ("R", "right")):
            if s not in sides and hot_on_page[s]:
                out.append(f'{label}: the hot cards ({", ".join(c["outlet"] for c in hot)}) have no {name}-leaning outlet, but the page has hot {name}-leaning reports ({", ".join(hot_on_page[s][:4])}): swap one in')
    return out


PAIRS_FROM = "2026-12-24"
CALM = 2.0  # a card at or below this heat is shown as a calm example (dd30_gate.CALM)
# Mirror of litmus-private litmus-client/src/components/deepdive/deepDiveSkill.ts cardPairProblems (same words, same stems).
ALARM = re.compile(r"\b(?:weapons?|bomb\w*|missiles?|nuclear|nukes?|wars?|warfare|kill\w*|dead|deadly|deaths?|dies|died|murder\w*|assassinat\w*|"
                   r"attack\w*|(?:air)?strikes?|terror\w*|massacre\w*|genocide|shoot\w*|shot|rap(?:e|ed|es|ist)|tortur\w*|hostages?|sabotag\w*|explosions?|"
                   r"invasions?|invad\w*)\b", re.I)


def stems(text):
    """The words of 4+ letters, endings dropped, so "thwarted" and "thwart" are one word."""
    out = set()
    for w in re.findall(r"[a-z]+", re.sub(r"['\u2018\u2019]s?\b", " ", str(text).lower())):
        if len(w) >= 4: out.add(re.sub(r"(?:ing|ed|es|s|e)$", "", w))
    return out


def pair_problems(prod, story):
    """[errors] Max 2026-12-23: "it makes us look pretty silly when you say Axios runs cool": The Blaze ran hot with "thwarted"
    underlined beside a calm Axios card, "agreed to thwart Iran's chemical weapons program". So (1) a word marked on one card
    never sits unmarked in another card on screen, and (2) a calm example is not about weapons, war or killing while the page
    has a calm report that is not. A word in a fifth of the page's headlines (at least 4) is the topic, not a loaded word."""
    if str(prod.get("date", "")) < PAIRS_FROM: return []
    reports = [(str(m.get("title", "")), m.get("composite"), outlet(m.get("outletName", ""))) for m in story.get("members", [])]
    seen = [stems(t) for t, _, _ in reports]
    topic = {w for w in set().union(*seen) if sum(w in s for s in seen) >= max(4, len(seen) / 5)}
    G = prod.get("graphics", {})
    marks, shown = {}, []
    for b in prod.get("beats", [])[1:]:
        for it in b.get("show", []):
            k = it.get("g")
            if not G.get(k, {}).get("card"): continue
            if k not in shown: shown.append(k)
            marks.setdefault(k, set()).update(*[stems(h["p"]) for h in it.get("hl", []) if h.get("p")])
    sets = [("headline cards", [(G[k]["card"], marks[k]) for k in shown]),
            ("thumbnail cards", [(c, set()) for c in prod.get("thumbnail", {}).get("cards", [])])]
    out = []
    for label, cards in sets:
        cards = [(c, (m | stems(" ".join(re.findall(r"\*([^*]+)\*", c["headline"])))) - topic) for c, m in cards]
        flagged = set().union(*[m for _, m in cards])
        ok = [(h, o, t) for t, h, o in reports if h is not None and float(h) <= CALM and not ALARM.search(t) and not stems(t) & flagged]
        pick = "; ".join(f'{o} {h} "{t}"' for h, o, t in sorted(ok, key=lambda x: float(x[0]))[:4])
        for a, ma in cards:
            for b, mb in cards:
                both = (ma - mb) & stems(b["headline"])
                if a is not b and both:
                    out.append(f'{label}: "{", ".join(sorted(both))}" is marked as loaded on {a["outlet"]} ({a["heat"]}) but sits unmarked in {b["outlet"]} ({b["heat"]}): '
                               "mark other words or swap a card" + (f". Calm reports that fit: {pick}" if pick else ""))
        for c, _ in cards:
            hit = ALARM.search(c["headline"])
            if float(c.get("heat", 5)) <= CALM and hit and ok:
                out.append(f'{label}: {c["outlet"]} ({c["heat"]}) is a calm example about "{hit.group(0)}": use a calm headline a viewer hears as calm: {pick}')
    return out


THUMB_HOOK = re.compile(r"^One story\. (\d+) reports\.$")


def thumb_franchise_problems(prod, dd=None, story=None):
    """[errors] Max 2026-12-18 1:29 PM ("this is a franchise, our one headline, many reads"): the thumbnail is the spine hook on
    top (title.lines) with the franchise strip "One story. N reports." under the cards, N = the reports on the page."""
    if str(prod.get("date", "")) < BALANCE_FROM: return []
    hk = str(prod.get("thumbnail", {}).get("hook", "")).strip()
    m = THUMB_HOOK.match(hk)
    if not m: return [f'thumbnail.hook must be the franchise strip "One story. N reports." (got "{hk}")']
    if dd is not None and story is not None:
        ok = {len(dd.get("MX", [])), len(story.get("members", []))} - {0}
        if ok and int(m.group(1)) not in ok: return [f'thumbnail.hook says {m.group(1)} reports but the page has {" or ".join(str(x) for x in sorted(ok))}']
    return []


def facts_beat(prod, expected=None):
    """[errors] the "Just the facts" beat (Max 2026-12-17: "any video from here on out gets it"): the first beat after the title is
    id "facts", it shows the block as quote cards that stay up (an out cue each), and, with the page, the lines are the page's
    justFacts word for word and in order. Exempt: the pieces made before the rule (facts_block.EXEMPT_SHORT_PATTERNS)."""
    if str(prod.get("date", "")) < facts_block.FACTS_FROM or facts_block.exempt_short(prod.get("id", "")): return []
    beats = [b for b in prod.get("beats", []) if not b.get("bite")]  # a sound clip may play between the hook and the facts (12-23)
    if len(beats) < 2 or beats[1].get("id") != "facts":
        return ['no "Just the facts" beat: the beat right after the title card has id "facts" and shows the page\'s justFacts (who is who, 3-5 facts) before any headline']
    errs = []
    shown = [it for it in beats[1].get("show", []) if "quote" in it]
    for it in shown:
        if "out" not in it: errs.append(f'facts beat: quote card "{str(it["quote"])[:30]}" has no out cue; it must stay up long enough to read (rubric dwell)')
    if expected is not None:
        got = [norm(it["quote"]) for it in shown]
        want = [norm(x) for x in facts_block.card_lines(expected)]
        hf = norm(lively.held(prod))  # the one fact that answers the open question waits for the answer beat (12-23)
        if hf:
            if hf not in [norm(f.get("text", "")) for f in expected.get("facts", [])]: errs.append("loop.held_fact is not one of the page's facts, word for word")
            want = [w for w in want if w != hf]
        if got != want: errs.append(f"facts beat: the cards read {got} but the page's justFacts lines are {want}: word for word, who-is lines first, then the facts")
    elif len(shown) < 2: errs.append("facts beat: shows fewer than 2 quote cards")
    if expected is not None and str(prod.get("date", "")) >= polish.POLISH_FROM and int(beats[1].get("who", 1)) != len(expected.get("who", [])):
        errs.append(f'facts beat: "who" is {beats[1].get("who", 1)} but the page names {len(expected.get("who", []))} who-is lines: set who so the dark card labels them')
    return errs


ACRONYM_FROM = "2026-12-19"
# Max 2026-12-19: "the robot pronounced AP oddly. So can we just say Associated Press? And generally, if it's kind of
# confusing acronym, just say the name." Only these may be voiced as letters; any other all-caps word in a voiced line fails.
SPOKEN_ACRONYMS = {"BBC", "CBS", "CNN", "NBC", "ABC", "FBI", "DOJ", "US", "TV"}
SAY_THE_NAME = {"AP": "the Associated Press", "MSNBC": "MS NOW", "WSJ": "The Wall Street Journal", "NYT": "The New York Times",
                "NPR": "National Public Radio", "AG": "attorney general", "GOP": "Republicans", "SCOTUS": "the Supreme Court",
                "DHS": "Homeland Security", "ICE": "Immigration and Customs Enforcement", "OMB": "the budget office"}


GLOSSARY_REL = os.path.join("glossary", "washington.json")
# A voiced acronym: 2 to 6 capitals standing alone; a plural "s", a possessive or a number may follow ("CRs", "AP's", "FY2027").
ACRONYM = re.compile(r"(?<![A-Za-z0-9])([A-Z]{2,6})(?=s?(?![A-Za-z]))")


def load_glossary_names(private=None):
    """{acronym: spoken name} from litmus-private glossary/washington.json (Max 12-19: Washington jargon such as "CR" is said
    as its name, "continuing resolution"). Same search as load_leans; {} when no clone is found (the acronym still fails, the
    message just cannot name it)."""
    cands = [private, os.environ.get("LITMUS_PRIVATE"), os.path.expanduser("~/litmus-private"),
             os.path.join(HERE, "..", "..", "..", "litmus-private"), "/home/user/litmus-private", "/tmp/lp"]
    for c in cands:
        f = c and os.path.join(c, GLOSSARY_REL)
        if f and os.path.exists(f):
            out = {}
            for t in json.load(open(f)).get("terms", []):
                for a in t.get("acronyms", []):
                    out[a] = t.get("spoken") or t.get("term")
            return out
    return {}


def acronym_problems(prod, private=None):
    """[errors] Every voiced line (title, beats, sign-off) says a name, not an acronym, unless the acronym is one
    everyone hears as a name (SPOKEN_ACRONYMS). Possessives, plurals and numbers count: "AP's", "CRs", "FY2027".
    Names come from SAY_THE_NAME and the Washington glossary in litmus-private."""
    if str(prod.get("date", "")) < ACRONYM_FROM: return []
    names = {**load_glossary_names(private), **SAY_THE_NAME}
    lines = [(f"beat {b.get('id')}", b.get("line", "")) for b in prod.get("beats", []) if not b.get("bite")] + [("signoff", prod.get("signoff", {}).get("line", ""))]
    out = []
    for where, text in lines:
        for a in ACRONYM.findall(text):
            if a in SPOKEN_ACRONYMS or a == "LITMUS": continue
            out.append(f'{where} voices the acronym "{a}": say the name' + (f' ("{names[a]}")' if a in names else "") + " (Max 12-19)")
    return out


def check(prod, page_html=None, base=".", private=None):
    errs, warns = [], []
    E = errs.append
    for k in ("id", "date", "title", "graphics", "beats", "closing", "signoff", "thumbnail", "tiktok_caption"):
        if k not in prod: E(f"missing {k}")
    if errs: return errs, warns
    t = prod["title"]
    legacy = str(prod.get("date", "")) < HOOK_FROM
    if "lines" in t or not legacy:
        # Max 2026-12-18: the title is per story and follows the spine; the fixed "One <noun>. <count> headlines." is retired.
        title_lines = hook_lines(t)
        if not title_lines: E('title.lines: 2 or 3 short lines of the spine hook that name the person (["Massie got voted out.", "His bill beat Trump."])')
        noun = count = ""
    else:
        noun, count = str(t.get("noun", "")).strip(), str(t.get("count", "")).strip()
        title_lines = [f"One {noun}.", count, "Headlines."]
        if not re.fullmatch(r"[A-Za-z0-9]{2,9}", noun): E("title.noun: one word, 2 to 9 letters or digits (G20, DINNER)")
        if not re.fullmatch(r"[A-Za-z-]{3,14}", count): E("title.count: the outlet count as a word (Thirteen)")
    beats = prod["beats"]
    ids = [b.get("id") for b in beats]
    if len(set(ids)) != len(ids): E("beat ids must be unique")
    want_title = " ".join(title_lines)
    said = lambda x: norm(x).replace(",", "")  # a comma is a breath in the anchor's read, not a different title (dd30 12-21)
    if not beats or said(beats[0].get("line", "")) != said(want_title):
        E(f'the first beat says the title and nothing else: "{want_title}"')
    if beats and beats[0].get("show"): E("the first beat is the title card (the thumbnail design); it takes no show list")
    so = prod["signoff"]
    if not str(so.get("line", "")).strip(): E("signoff.line is required: the narrator always ends on a voiced sign-off (Max 2026-12-16)")
    elif "litmus report dot com" not in norm(so["line"]) and not facts_block.is_dd30(prod):
        # the 30-second cut ends on its question; the sign-off card still prints litmusreport.com (hard 30 s cap, Max 12-21)
        E('signoff.line must say the site the way the anchor reads it: "litmus report dot com"')
    errs += acronym_problems(prod, private)
    chars = sum(len(b.get("line", "")) for b in beats if not b.get("bite")) + len(so.get("line", ""))
    if chars > MAX_CHARS: E(f"voice lines total {chars} characters, over the {MAX_CHARS} budget")
    G = prod["graphics"]
    for name, g in G.items():
        if g.get("of"):
            if g["of"] not in G or G[g["of"]].get("of"): E(f"graphic {name}: of={g['of']} must name a captured graphic")
            r = g.get("rows")
            if not (isinstance(r, list) and len(r) == 2 and isinstance(r[0], int)): E(f"graphic {name}: rows [first_child, end_child|null]")
            continue
        if not g.get("section"): E(f"graphic {name}: section (the page's ?only= name) missing")
        kinds = [k for k in ("select", "card", "clip", "factrow") if g.get(k)]
        if len(kinds) != 1: E(f"graphic {name}: exactly one of select / card / clip / factrow")
        if g.get("card"):
            c = g["card"]
            if not (1 <= float(c.get("heat", 0)) <= 5): E(f"graphic {name}: card heat 1.0 to 5.0 (the report's score)")
            if not str(c.get("outlet", "")).strip() or not str(c.get("headline", "")).strip(): E(f"graphic {name}: card needs outlet and headline")
    used = set()
    for b in beats[1:]:
        if not str(b.get("line", "")).strip(): E(f"beat {b.get('id')}: line missing")
        for it in b.get("show", []):
            kinds = [k for k in ("g", "strip", "quote", "stat", "v") if k in it]
            if len(kinds) != 1: E(f"beat {b['id']}: each show item is one of g / strip / quote / stat / v: {it}"); continue
            if it.get("g") and it["g"] not in G: E(f"beat {b['id']}: graphic {it['g']} is not in graphics")
            if it.get("g"): used.add(it["g"])
            for key in ("in", "out", "fill", "count"):
                if key in it and not cue_ok(it[key]): E(f"beat {b['id']}: bad cue {key}={it[key]!r}")
            if "in" not in it: E(f"beat {b['id']}: show item needs in: {it}")
            for h in it.get("hl", []):
                if not cue_ok(h.get("on")): E(f"beat {b['id']}: highlight needs a cue (on): {h}")
                if h.get("kind") not in ("u", "box", "ring"): E(f"beat {b['id']}: highlight kind u / box / ring: {h}")
                if not (h.get("p") or h.get("chip")): E(f"beat {b['id']}: highlight needs p (phrase) or chip: {h}")
            if it.get("g") and G.get(it["g"], {}).get("factrow") and not it.get("fill"): E(f"beat {b['id']}: fact row {it['g']} needs fill (the word the count is said on)")
    for name in G:
        if name not in used and not any(G[o].get("of") == name for o in G if o in used): warns.append(f"graphic {name} is captured but never shown")
    if not facts_block.is_dd30(prod):  # the 30-second cut has no facts beat; its terms are in the title and payoff
        errs += facts_beat(prod)
        errs += plain_event_problems(prod)
    errs += footage.problems(prod) + lively.production_problems(prod)
    errs += hook_problems(prod)
    errs += thumb_franchise_problems(prod)
    cl = prod["closing"]
    if cl.get("beat") not in ids[1:]: E("closing.beat must name a content beat")
    elif cl["beat"] != ids[-1]: E("closing.beat must be the last beat before the sign-off")
    pay = cl.get("payoff", {})
    if not (isinstance(pay.get("lines"), list) and 1 <= len(pay["lines"]) <= 4): E("closing.payoff.lines: 1 to 4 lines in title type")
    if not cue_ok(pay.get("in")): E("closing.payoff.in: the cue the hard cut lands on")
    for k in ("pull_quote", "echo"):
        if k in cl and (not str(cl[k].get("text", "")).strip() or not cue_ok(cl[k].get("in"))): E(f"closing.{k}: text and in")
    errs += check_played_down(prod, beats)
    tc = prod.get("tiktok_caption") or {}
    tx, tags = str(tc.get("text", "")).strip(), tc.get("hashtags", [])
    if not 20 <= len(tx) <= 2000: E("tiktok_caption.text is required (20-2000 characters): the hook line Max pastes into TikTok")
    if "litmusreport.com" not in tx: E("tiktok_caption.text must carry litmusreport.com")
    if not (isinstance(tags, list) and 3 <= len(tags) <= 5 and all(re.fullmatch(r"#\w+", str(h)) for h in tags)): E("tiktok_caption.hashtags: 3 to 5 hashtags like #Trump (TikTok takes about 5)")
    th = prod["thumbnail"].get("cards", [])
    if not 1 <= len(th) <= 3: E("thumbnail.cards: 1 to 3 cards")
    # wording rulings: the standing ones and the episode's
    rp = [GLOBAL] + ([os.path.join(base, prod["rulings"])] if prod.get("rulings") else [])
    banned = load_rulings(rp)
    strings = []
    def walk(v, path):
        if isinstance(v, str): strings.append((path, v))
        elif isinstance(v, dict): [walk(x, f"{path}.{k}") for k, x in v.items()]
        elif isinstance(v, list): [walk(x, f"{path}[{i}]") for i, x in enumerate(v)]
    walk({k: v for k, v in prod.items() if k not in ("rulings", "page")}, "")
    for path, s in strings:
        for r in banned:
            if rnorm(r["phrase"]) in rnorm(s): E(f'ruling: {path} says "{r["phrase"]}" ({r.get("why", "")})')
    if page_html is not None:
        errs += check_page(prod, page_html, warns, private)
    return errs, warns


def check_played_down(prod, beats):
    """The played-down count (Max 2026-12-17, "why no played-down line"): the video says what the page says, so the
    production must voice AND show "N of M played it down"; check_page then proves the page carries the same count."""
    pd = prod.get("played_down")
    if not isinstance(pd, dict): return ["played_down is required: {\"n\": 14, \"of\": 31} (or {\"waived\": reason} for a page that has none; a waiver fails against a live page)"]
    if pd.get("waived"): return []
    n, m = pd.get("n"), pd.get("of")
    # 0 is a real count (12-20 Massie/Melania page: "0 of 25 reports played something down"); check_page still holds it to the page
    if not (isinstance(n, int) and isinstance(m, int) and 0 <= n <= m and m > 0): return ["played_down needs integers n and of, 0 <= n <= of, of > 0"]
    errs = []
    said = [b for b in beats[1:] if re.search(rf"\b({num_word(n)}|{n})\b", norm(b.get("line", ""))) and re.search(rf"\b({num_word(m)}|{m})\b", norm(b.get("line", ""))) and re.search(r"played (it |something )?down", norm(b.get("line", "")))]
    if not said: errs.append(f'no beat voices the played-down count: a line must say "{num_word(n)} of {num_word(m)}" and "played it down" or "played something down"')
    else:
        shown = any(re.search(rf"\b{n} of {m}\b", norm(i.get("strip", "") or i.get("quote", ""))) for b in said for i in b.get("show", []))
        shown = shown or any(G.get("factrow") and i.get("g") == k for b in said for i in b.get("show", []) for k, G in prod["graphics"].items() if G.get("factrow") and re.search(rf"\b{n}\b", norm(G["factrow"].get("label", ""))))
        if not shown: errs.append(f'the beat that voices "{n} of {m} played it down" must also show it: a strip or quote reading "{n} of {m} ..."')
    return errs


def rendered_text(html):
    """The page's text after its own script filled the {{tokens}} (headless Chromium, the same engine the capture uses)."""
    import subprocess, tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as t: t.write(html)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "await p.goto('file://'+process.argv[1]);await p.waitForTimeout(800);console.log(await p.evaluate(()=>document.body.innerText));await b.close()})()")
    r = subprocess.run(["node", "-e", js, t.name], capture_output=True, text=True, timeout=60)
    return r.stdout if r.returncode == 0 else ""


def page_played_down(dd, html="", story=None):
    """(n, of) the page carries: dd.playedDown {n, of}, else 'N of M ... played it down' (or 'played something down', the
    veto page's wording) in the page body or the rendered page text."""
    pd = dd.get("playedDown")
    if isinstance(pd, dict) and isinstance(pd.get("n"), int) and isinstance(pd.get("of"), int): return pd["n"], pd["of"]
    # the gap may not hold another "N of M": the 12-22 page's left-out chart ends "... 11 of 18 No other bidders 12 of 18"
    # right before "7 of 18 reports played something down", and the leftmost match read 11 of 18
    pat = r"(\d+)\s+of\s+(\d+)(?:(?!\d+\s+of\s+\d+)[^.<]){0,60}played (?:it |something )?down"
    mm = re.search(pat, re.sub(r"<[^>]+>", " ", dd.get("bodyHtml", "")), re.I) or re.search(pat, re.sub(r"<[^>]+>", " ", html), re.I)
    if mm: return int(mm.group(1)), int(mm.group(2))
    # the veto page writes "{{PLAYED_DOWN}} of {{PLAYED_JUDGED}} reports played something down", filled when the page
    # renders: read the count the way a reader sees it, from the rendered page text
    if "{{PLAYED_DOWN}}" in html:
        mm = re.search(pat, rendered_text(html), re.I)
        if mm: return int(mm.group(1)), int(mm.group(2))
    return None


APPROVAL_FROM = "2026-12-18"  # the Deep Dive skill's first day (litmus-private deepDiveSkill.ts DEEP_DIVE_SKILL_FROM)


def page_approval(dd):
    """[error] when the page has no recorded yes from Max (Max 2026-12-16: Deep Dive first, his approval second, video
    third). The Deep Dive skill writes dd.approval {by, at, words} when he says yes; pages before the skill predate it."""
    if str(dd.get("date", "")) < APPROVAL_FROM: return []
    # Max 2026-12-19 (card: "Yes, build early, held"): the scheduled 6:30 AM build runs before his yes, under
    # LITMUS_SCHEDULED_HELD=1; upload_youtube.py then refuses anything but a held upload, so nothing goes public unapproved.
    if os.environ.get("LITMUS_SCHEDULED_HELD") == "1": return []
    a = dd.get("approval")
    if not isinstance(a, dict) or a.get("by") != "Max" or not str(a.get("words", "")).strip() or not a.get("at"):
        return ["the Deep Dive has no recorded approval from Max (dd.approval {by: \"Max\", at, words}): no video builds before his yes"]
    return []


COUNT_FROM = "2026-12-19"
_NUM = {num_word(i): i for i in range(100)}
_COUNT = re.compile(r"\b(\d+|[a-z]+(?:-[a-z]+)?) of (\d+|[a-z]+(?:-[a-z]+)?)\b")


def _as_int(w):
    return int(w) if w.isdigit() else _NUM.get(w)


def count_problems(prod, page_text):
    """[errors] Max 2026-12-18 ("what we say on the screen matches what's on the screen"): every "N of M" count the video
    shows in a strip or says in a voice line (M 10 or more) is a count the page itself prints, as "N of M" in its rendered
    text. A count the page does not carry is a recount: copy the page's number or fix the page first."""
    if str(prod.get("date", "")) < COUNT_FROM: return []
    have = {(int(a), int(b)) for a, b in re.findall(r"\b(\d+) of (\d+)\b", norm(page_text))}
    out = []
    said = [(f"beat {b.get('id')} strip", it["strip"]) for b in prod.get("beats", [])[1:] for it in b.get("show", []) if it.get("strip")]
    said += [(f"beat {b.get('id')} line", b.get("line", "")) for b in prod.get("beats", [])[1:]]
    for where, text in said:
        for a, b in _COUNT.findall(norm(text)):
            n, m = _as_int(a), _as_int(b)
            if n is None or m is None or m < 10 or n > m: continue
            if (n, m) not in have:
                out.append(f'{where} says "{n} of {m}" but the page never prints "{n} of {m}": copy the page\'s count, never recount')
    return out


def page_blob(dd, story, shown=""):
    """The page's words for the word-for-word checks: its data (\\" unescaped, so a line that carries a quotation such as
    the 12-20 justFacts 'Massie said: "maybe ..."' matches) plus its rendered text, because the page's own script fills
    {{count:x}} tokens and "5 of 25 say what the files already released hold" exists only there (12-20 spine A)."""
    return norm(json.dumps([dd, story], ensure_ascii=False).replace('\\"', '"')) + " " + norm(shown or "")


def check_page(prod, html, warns, private=None):
    errs = []
    E = errs.append
    dd, story = page_data(html)
    # unescape \" so a page line that carries a quotation (12-20 justFacts: Massie said: "maybe ...") can match word for word
    shown = rendered_text(html)
    blob = page_blob(dd, story, shown)
    members = story.get("members", [])
    pp, pd = page_played_down(dd, html, story), prod.get("played_down", {})
    if pp is None: E("the page carries no played-down count (dd.playedDown {n, of} or 'N of M ... played it down' in the body): fix the Deep Dive page, never the video; the run stops here")
    elif pd.get("waived"): E(f"played_down is waived but the page carries {pp[0]} of {pp[1]}: use it")
    elif (pd.get("n"), pd.get("of")) != pp: E(f"played_down {pd.get('n')} of {pd.get('of')} but the page says {pp[0]} of {pp[1]}")
    errs += page_approval(dd)
    if str(prod.get("date", "")) >= facts_block.FACTS_FROM and not facts_block.exempt_short(prod.get("id", "")):
        jf = dd.get("justFacts")
        errs += [e for e in facts_block.validate(jf)]
        errs += [e for e in facts_beat(prod, jf if isinstance(jf, dict) else None) if e.startswith(("facts beat: the cards read", "facts beat: \"who\"", "loop.held_fact"))]
    errs += hook_problems(prod, dd)
    errs += [e for e in thumb_franchise_problems(prod, dd, story) if "reports but the page has" in e]
    errs += balance_problems(prod, story, load_leans(private))
    errs += pair_problems(prod, story)
    if str(prod.get("date", "")) >= COUNT_FROM:
        errs += count_problems(prod, shown or re.sub(r"<[^>]+>", " ", html))
    errs += polish.people_problems(prod, dd)  # Max 2026-12-18: every person named on screen has a face and a name card
    names = {x["name"] for x in dd.get("MX", [])} or {outlet(m["outletName"]) for m in members}
    if "count" in prod["title"]:  # legacy title only
        want = num_word(len(names))
        if norm(prod["title"]["count"]) != want:
            E(f'title.count says {prod["title"]["count"]}, the package has {len(names)} outlets ("{want}")')
    titles = {norm(m["title"]): m for m in members}
    for name, g in prod["graphics"].items():
        c = g.get("card")
        if not c: continue
        m = titles.get(norm(c["headline"]))
        if not m: E(f'graphic {name}: headline is not a report on the page, word for word: "{c["headline"]}"'); continue
        if outlet(m["outletName"]) != c["outlet"] and outlet(m["outletName"]).replace("The ", "") != c["outlet"].replace("The ", ""):
            E(f'graphic {name}: outlet {c["outlet"]} but the report is {m["outletName"]}')
        if m.get("composite") is not None and abs(float(m["composite"]) - float(c["heat"])) > 0.05:
            E(f'graphic {name}: heat {c["heat"]} but the report scores {m["composite"]}')
    for c in prod["thumbnail"].get("cards", []):
        m = titles.get(norm(c["headline"]))
        if not m: E(f'thumbnail card: headline is not a report on the page: "{c["headline"]}"')
        elif m.get("composite") is not None and abs(float(m["composite"]) - float(c["heat"])) > 0.05:
            E(f'thumbnail card {c["outlet"]}: heat {c["heat"]} but the report scores {m["composite"]}')
    G = prod["graphics"]
    for b in prod["beats"][1:]:
        for it in b.get("show", []):
            for h in it.get("hl", []):
                if h.get("p") and norm(h["p"]) not in blob: E(f'beat {b["id"]}: highlight "{h["p"]}" is not on the page word for word')
            if it.get("quote") and norm(it["quote"]) not in blob: E(f'beat {b["id"]}: quote is not on the page word for word: "{it["quote"]}"')
            if it.get("stat") and (norm(it["stat"]) not in blob or (it.get("label") and norm(it["label"]) not in blob)): E(f'beat {b["id"]}: stat chip words are not on the page word for word: "{it["stat"]}" / "{it.get("label", "")}"')
            fr = G.get(it.get("g"), {}).get("factrow")
            if fr:
                ids = {f["label"]: f["id"] for f in dd.get("facts", [])}
                miss = [r for r in fr["rows"] if r not in ids]
                if miss: E(f"beat {b['id']}: fact rows not on the page: {miss}"); continue
                mx = dd.get("MX", [])
                n = sum(1 for x in mx if all(x["facts"].get(ids[r]) for r in fr["rows"]))
                line = norm(b["line"])
                for k in (n, len(mx)):
                    if not re.search(rf"\b({re.escape(num_word(k))}|{k})\b", line):
                        E(f'beat {b["id"]}: the fact row counts {n} of {len(mx)}; the line must say "{num_word(k)}"')
            if G.get(it.get("g"), {}).get("set_html"):
                warns.append(f'graphic {it["g"]}: set_html replaces the page\'s own text on screen; the page should say the same')
    cl = prod["closing"]
    for k in ("pull_quote", "echo"):
        if k in cl and norm(cl[k]["text"].rstrip(".")) not in blob: E(f'closing.{k} is not on the page word for word: "{cl[k]["text"]}"')
    return errs


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    p = sys.argv[1]
    prod = json.load(open(p))
    html = None
    if "--page" in sys.argv:
        html = open(sys.argv[sys.argv.index("--page") + 1], encoding="utf-8").read()
    priv = sys.argv[sys.argv.index("--private") + 1] if "--private" in sys.argv else None
    errs, warns = check(prod, html, os.path.dirname(os.path.abspath(p)), priv)
    for w in warns: print("warning:", w)
    if errs:
        print("check_production: FAIL\n  " + "\n  ".join(errs)); sys.exit(1)
    print("check_production: PASS")


if __name__ == "__main__":
    main()
