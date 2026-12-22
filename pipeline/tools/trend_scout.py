#!/usr/bin/env python3
"""trend_scout.py: the hourly trend scout's code (Max 2026-12-21: "an always-on bot that's looking at [what's trending and
underserved], and if it finds something that's in our wheelhouse, it makes a 30-second video for it"; "Yeah, build it").

The task prompt is pipeline/prompts/trend-scout.md. The model judges; this file measures and gates.

  python3 pipeline/tools/trend_scout.py quiet                       exit 3 outside 7 AM to 9 PM Pacific, else 0
  python3 pipeline/tools/trend_scout.py scan --out scan.json        trending now (Google Trends US, X US via trends24,
                                                                    TikTok Creative Center), kept to the LITMUS wheelhouse;
                                                                    prints "CANDIDATES n" or "NO CANDIDATES"
  python3 pipeline/tools/trend_scout.py coverage "<topic>" --tags a,b --out cov.json
                                                                    reports in the last 24 h (Google News), outlet leans
                                                                    (litmus-private outlets.json), TikTok videos per tag
  python3 pipeline/tools/trend_scout.py gate pick.json --coverage cov.json [--recent recent.txt]
                                                                    exit 0 only if the pick may be sent to Max

Sources measured from the cloud box 2026-12-21 08:55 PT: Google Trends RSS (trends.google.com/trending/rss?geo=US) 200 with
news headlines per trend; trends24.in/united-states 200 (X trends, newest hourly card first); Google News RSS search 200
with each report's outlet; TikTok Creative Center: logged out it shows only its top 3 US hashtags, and its list API answers
40101 "no permission"; tiktok.com/tag/<name> counts load only inside a real browser (pipeline/tools/tiktok_tag.mjs).
Every scan records which sources answered, so a dead source shows up in the run, not weeks later.

PHASE (Max 2026-12-21, approved rollout): the first week the scout only SENDS PICKS. It builds no video. MODE flips to
"build" only on Max's word, and nothing ever posts or uploads without it.
"""
import argparse, datetime as dt, html, json, os, re, subprocess, sys, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

MODE = "picks"          # "picks" until Max OKs the picks; then "build" (30-second cut, held). Never "post".
PT = ZoneInfo("America/Los_Angeles")
QUIET_START, QUIET_END = 7, 21   # runs 7:00 AM through the 9 PM hour, Pacific (Max's "7 AM to 9 PM" news day)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
HERE = os.path.dirname(os.path.abspath(__file__))

GOOGLE_TRENDS = "https://trends.google.com/trending/rss?geo=US"
TRENDS24 = "https://trends24.in/united-states/"
GNEWS = "https://news.google.com/rss/search?q={q}+when:1d&hl=en-US&gl=US&ceid=US:en"

# The wheelhouse (Max, LITMUS rules 10 and 11): known people, real political heat, coverage that differs by outlet.
# A trend is a candidate only if its own words or its news headlines are about government and power.
POLITICAL = re.compile(r"\b(" + "|".join([
    r"trump", r"vance", r"biden", r"harris", r"obama", r"pelosi", r"schumer", r"jeffries", r"thune", r"mike johnson",
    r"speaker johnson", r"ocasio-cortez", r"\baoc", r"newsom", r"desantis", r"hochul", r"mamdani", r"massie",
    r"greene", r"hegseth", r"rubio", r"bondi", r"kash patel", r"rfk", r"kennedy", r"musk", r"doge", r"epstein",
    r"maxwell", r"netanyahu", r"putin", r"zelensky", r"maduro", r"d[ií]az-canel", r"blanche", r"leavitt", r"noem",
    r"president", r"white house", r"congress", r"senate", r"senator", r"house speaker", r"lawmakers?", r"gop",
    r"republicans?", r"democrats?", r"governor", r"supreme court", r"justice department", r"\bdoj\b", r"\bfbi\b",
    r"\bice\b", r"immigration", r"deport\w*", r"tariffs?", r"shutdown", r"impeach\w*", r"indict\w*", r"lawsuit",
    r"judge", r"pardon\w*", r"veto", r"election", r"campaign", r"administration", r"pentagon", r"military strike",
    r"sanctions?", r"cabinet", r"attorney general", r"secretary of", r"press secretary", r"bill\b", r"legislation",
]) + r")", re.I)
# Trends that read political only by accident (a team, a game, a show) are dropped first.
NOT_NEWS = re.compile(r"\b(vs\.?|nfl|nba|nhl|mlb|ncaa|bowl|playoffs?|fantasy|score|lineups?|prediction|odds|betting|"
                      r"box office|trailer|season \d|episode|album|concert|tour|recipe|horoscope|lottery|powerball|"
                      r"weather|forecast|stock|crypto|bitcoin)\b", re.I)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


# ---------- parsers (pure, tested) ----------

def parse_google_trends(xml):
    """[{topic, traffic, headlines:[{title, source, url}]}] from the Google Trends daily RSS."""
    out = []
    for item in re.findall(r"<item>(.*?)</item>", xml, re.S):
        t = re.search(r"<title>(.*?)</title>", item, re.S)
        if not t: continue
        tr = re.search(r"<ht:approx_traffic>(.*?)</ht:approx_traffic>", item)
        heads = []
        for ni in re.findall(r"<ht:news_item>(.*?)</ht:news_item>", item, re.S):
            g = lambda tag: (re.search(rf"<ht:{tag}>(.*?)</ht:{tag}>", ni, re.S) or [None, ""])[1]
            heads.append({"title": html.unescape(g("news_item_title")).strip(), "source": html.unescape(g("news_item_source")).strip(),
                          "url": html.unescape(g("news_item_url")).strip()})
        out.append({"topic": html.unescape(t.group(1)).strip(), "traffic": traffic_num(tr.group(1) if tr else ""),
                    "headlines": heads, "from": ["google"]})
    return out


def traffic_num(s):
    m = re.match(r"([\d,.]+)\s*([KkMm]?)", s or "")
    if not m: return 0
    n = float(m.group(1).replace(",", ""))
    return int(n * {"k": 1e3, "m": 1e6}.get(m.group(2).lower(), 1))


def parse_trends24(page, cards=1):
    """X trends from trends24, newest hourly card(s) only: [{topic, tweets, from:["x"]}]."""
    out, seen = [], set()
    for card in page.split("<ol class=trend-card__list>")[1:cards + 1]:
        card = card.split("</ol>")[0]
        for name, cnt in re.findall(r'class=trend-link>([^<]+)</a><span class=tweet-count data-count="?(\d*)', card):
            name = html.unescape(name).strip()
            if name.lower() in seen: continue
            seen.add(name.lower())
            out.append({"topic": name, "tweets": int(cnt) if cnt else 0, "headlines": [], "from": ["x"]})
    return out


def parse_gnews(xml):
    """[{title, source, url}] from a Google News RSS search."""
    out = []
    for item in re.findall(r"<item>(.*?)</item>", xml, re.S):
        t = re.search(r"<title>(.*?)</title>", item, re.S)
        s = re.search(r'<source url="([^"]*)">(.*?)</source>', item, re.S)
        if not t: continue
        title = html.unescape(t.group(1)).strip()
        src = html.unescape(s.group(2)).strip() if s else ""
        if src and title.endswith(" - " + src): title = title[: -len(src) - 3]
        out.append({"title": title, "source": src, "url": s.group(1) if s else ""})
    return out


def political_hits(trend):
    """The words that put a trend in the wheelhouse ([] = not ours). Its own words count, or two or more headlines."""
    words = trend["topic"]
    if NOT_NEWS.search(words): return []
    own = POLITICAL.findall(words)
    heads = [h["title"] for h in trend.get("headlines", []) if not NOT_NEWS.search(h["title"])]
    head_hits = [m for h in heads for m in POLITICAL.findall(h)]
    n_heads = sum(1 for h in heads if POLITICAL.search(h))
    if own or n_heads >= 2:
        return sorted({m.lower() for m in own + head_hits})
    return []


def merge_trends(*lists):
    """One row per topic (case-insensitive); a topic trending on several platforms keeps every source."""
    rows = {}
    for lst in lists:
        for t in lst:
            k = re.sub(r"[^a-z0-9]+", "", t["topic"].lower().lstrip("#"))
            if not k: continue
            if k in rows:
                r = rows[k]
                r["from"] = sorted(set(r["from"]) | set(t["from"]))
                r["headlines"] = r["headlines"] + [h for h in t.get("headlines", []) if h not in r["headlines"]]
                for f in ("traffic", "tweets"):
                    if t.get(f): r[f] = max(r.get(f, 0), t[f])
            else:
                rows[k] = dict(t, key=k)
    return list(rows.values())


# ---------- outlet leans ----------

def _okey(n):
    n = str(n).split(" — ")[0].strip().lower()
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"^the\s+", "", n))


def load_leans(private=None):
    """{outlet key or host: lean} from litmus-private scripts/inhouse/curated/outlets.json (AllSides leans)."""
    rel = os.path.join("scripts", "inhouse", "curated", "outlets.json")
    for c in [private, os.environ.get("LITMUS_PRIVATE"), os.path.expanduser("~/litmus-private"),
              os.path.join(HERE, "..", "..", "..", "litmus-private"), "/home/user/litmus-private", "/tmp/lp"]:
        f = c and os.path.join(c, rel)
        if f and os.path.exists(f): break
    else:
        return None
    out = {}
    def walk(v):
        if isinstance(v, dict):
            if v.get("lean"):
                for n in [v.get("name"), v.get("key")] + [x.get("name") for x in v.get("feeds", []) if isinstance(x, dict)]:
                    if n: out[_okey(n)] = v["lean"]
                for h in v.get("hosts", []): out[h.lower()] = v["lean"]
            for x in v.values(): walk(x)
        elif isinstance(v, list):
            for x in v: walk(x)
    walk(json.load(open(f)))
    return out


def side_of(report, leans):
    host = urllib.parse.urlparse(report.get("url", "")).netloc.lower().removeprefix("www.")
    lean = leans.get(host) or leans.get(_okey(report.get("source", "")))
    if lean in ("left", "center-left"): return "left"
    if lean in ("right", "center-right"): return "right"
    if lean == "center": return "center"
    return "unknown"


def lean_split(reports, leans):
    """Distinct outlets per side; 'uneven' when one side has at least twice the other's outlets (or the other has none)
    and the two sides together have at least 3."""
    sides = {"left": set(), "center": set(), "right": set(), "unknown": set()}
    for r in reports:
        sides[side_of(r, leans)].add(r.get("source") or r.get("url"))
    n = {k: len(v) for k, v in sides.items()}
    l, r = n["left"], n["right"]
    uneven = (l + r) >= 3 and (max(l, r) >= 2 * max(min(l, r), 1) if min(l, r) else True)
    return {**n, "uneven": bool(uneven), "outlets": {k: sorted(v) for k, v in sides.items() if v}}


def tiktok_tags(tags):
    if not tags: return {}
    try:
        p = subprocess.run(["node", os.path.join(HERE, "tiktok_tag.mjs"), "tag", *tags], capture_output=True, text=True, timeout=60 + 25 * len(tags))
        return json.loads(p.stdout.strip().splitlines()[-1])
    except Exception as e:
        return {t: {"error": f"tiktok_tag.mjs failed: {str(e)[:150]}"} for t in tags}


# ---------- commands ----------

def now_pt():
    return dt.datetime.now(PT)


def is_quiet(t):
    return not (QUIET_START <= t.hour <= QUIET_END)


def cmd_scan(a):
    sources, lists = {}, []
    try:
        g = parse_google_trends(fetch(GOOGLE_TRENDS)); lists.append(g); sources["google_trends"] = {"ok": bool(g), "n": len(g)}
    except Exception as e:
        sources["google_trends"] = {"ok": False, "error": str(e)[:200]}
    try:
        x = parse_trends24(fetch(TRENDS24))[: a.x_top]; lists.append(x); sources["x_trends24"] = {"ok": bool(x), "n": len(x)}
    except Exception as e:
        sources["x_trends24"] = {"ok": False, "error": str(e)[:200]}
    try:
        p = subprocess.run(["node", os.path.join(HERE, "tiktok_tag.mjs"), "cc"], capture_output=True, text=True, timeout=90)
        cc = json.loads(p.stdout.strip().splitlines()[-1]).get("hashtags", [])
        lists.append([{"topic": h["tag"], "headlines": [], "from": ["tiktok_cc"], "tiktok_posts": h["posts"]} for h in cc])
        sources["tiktok_creative_center"] = {"ok": bool(cc), "n": len(cc), "note": "logged out: top 3 only"}
    except Exception as e:
        sources["tiktok_creative_center"] = {"ok": False, "error": str(e)[:200]}
    trends = merge_trends(*lists)
    # A bare X or TikTok phrase has no headlines: look it up on Google News so it can be judged on the news, not the words.
    for t in trends:
        if not t["headlines"] and not NOT_NEWS.search(t["topic"]):
            try:
                t["headlines"] = parse_gnews(fetch(GNEWS.format(q=urllib.parse.quote(t["topic"].lstrip("#")))))[:8]
            except Exception as e:
                t["lookup_error"] = str(e)[:120]
    cands = []
    for t in trends:
        hits = political_hits(t)
        if hits:
            cands.append(dict(t, political_hits=hits))
    cands.sort(key=lambda t: (len(t["from"]), t.get("traffic", 0) + t.get("tweets", 0) // 10), reverse=True)
    res = {"at_pt": now_pt().strftime("%Y-%m-%d %H:%M %Z"), "mode": MODE, "sources": sources,
           "trends_seen": len(trends), "candidates": cands[: a.max]}
    json.dump(res, open(a.out, "w") if a.out else sys.stdout, indent=1)
    dead = [k for k, v in sources.items() if not v.get("ok")]
    print(("CANDIDATES %d" % len(res["candidates"]) if res["candidates"] else "NO CANDIDATES")
          + (" | dead sources: " + ", ".join(dead) if dead else ""), file=sys.stderr)
    return 0


def cmd_coverage(a):
    leans = load_leans(a.private) or {}
    try:
        reports = parse_gnews(fetch(GNEWS.format(q=urllib.parse.quote(a.topic))))
        err = None
    except Exception as e:
        reports, err = [], str(e)[:200]
    split = lean_split(reports, leans)
    tags = [t.strip().lstrip("#") for t in (a.tags or "").split(",") if t.strip()]
    tt = tiktok_tags(tags)
    vids = [v.get("videos") for v in tt.values() if isinstance(v, dict) and v.get("videos") is not None]
    res = {"topic": a.topic, "measured_pt": now_pt().strftime("%Y-%m-%d %H:%M %Z"), "reports_24h": len(reports),
           "outlets_24h": len({r["source"] for r in reports if r["source"]}), "lean": split, "tiktok": tt,
           "tiktok_videos_max": max(vids) if vids else None, "leans_loaded": bool(leans), "error": err,
           "reports": reports[:40]}
    json.dump(res, open(a.out, "w") if a.out else sys.stdout, indent=1)
    return 0 if not err else 1


VAGUE_OPEN = re.compile(r"^(it|this|that|they|he|she|his|her|their)\b", re.I)
REQUIRED = ("topic", "people", "why_wheelhouse", "heat_line", "heat_source_url", "reports_24h", "lean_left", "lean_right",
            "tiktok_videos", "underserved", "hook")


def gate(pick, cov, recent_titles=(), t=None, mode=None):
    """[problems]; [] means the pick may be sent. Every number must be copied from the coverage file (never typed)."""
    mode = mode or MODE
    t = t or now_pt()
    out = []
    if is_quiet(t): out.append(f"quiet hours: {t:%H:%M} PT is outside {QUIET_START}:00 to {QUIET_END}:59 PT")
    for k in REQUIRED:
        if pick.get(k) in (None, "", []): out.append(f"missing {k}")
    if pick.get("build") and mode != "build":
        out.append("MODE is picks: the first week sends picks only; no video build until Max OKs the picks")
    if pick.get("post") or pick.get("upload"):
        out.append("nothing posts or uploads from the scout, ever, without Max's word")
    people = pick.get("people") or []
    if any(len(str(p).split()) < 2 for p in people):
        out.append("people must be full names (first and last), never a bare surname or title")
    hook = str(pick.get("hook", ""))
    if hook and people and not any(str(p).split()[-1].lower() in hook.lower() for p in people):
        out.append("hook must name at least one of the people (Max 12-19: name the concrete things)")
    if VAGUE_OPEN.match(hook.strip()): out.append('hook opens with a vague pronoun ("it", "this", "his"...): name the thing')
    if len(hook) > 140: out.append(f"hook is {len(hook)} chars (at most 140)")
    if cov:
        if pick.get("topic") and cov.get("topic") and pick["topic"].lower() != cov["topic"].lower():
            out.append(f'coverage file is for "{cov["topic"]}", not "{pick["topic"]}"')
        for k, v in (("reports_24h", cov.get("reports_24h")), ("lean_left", cov.get("lean", {}).get("left")),
                     ("lean_right", cov.get("lean", {}).get("right")), ("tiktok_videos", cov.get("tiktok_videos_max"))):
            if pick.get(k) is not None and pick.get(k) != v:
                out.append(f"{k} is {pick.get(k)} but the coverage file measured {v}: copy, never retype")
        if cov.get("reports_24h", 0) < 5:
            out.append(f'only {cov.get("reports_24h", 0)} reports in 24 h: not enough coverage to compare outlets')
        if cov.get("tiktok_videos_max") is None:
            out.append("TikTok coverage was not measured (tiktok_tag.mjs failed): say so, do not guess underserved")
    else:
        out.append("no coverage file: run `trend_scout.py coverage` first")
    for prev in recent_titles:
        why = same_story(pick, prev)
        if why:
            out.append(f'already sent in the last 24 h: "{prev.get("title") if isinstance(prev, dict) else prev}" ({why})')
            break
    return out


# ---------- same story, any wording (12-21 7:11 PM PT: the Red Cross / Trump library pick came back retitled) ----------

STOP = set("""a an the and or of to in on for at by with from as is are was were be been his her their its this that these
those after before over under into about against than then new says said say just still now amid trend pick pt""".split())


def _terms(text):
    """Content words, lowercased, plural s dropped: 'Red Cross headquarters' -> {'red', 'cross', 'headquarter'}."""
    out = set()
    for w in re.findall(r"[a-z0-9]+", str(text).lower()):
        if w in STOP or len(w) < 3 or w.isdigit(): continue
        out.add(w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w)
    return out


def _pick_of(prev):
    """A recent pick as {title, topic, people, heat_source_url}: from an issue (title + body with the pick json) or a bare title."""
    if not isinstance(prev, dict): prev = {"title": str(prev)}
    title = prev.get("title", "")
    rec = {"title": title, "topic": re.sub(r"^trend pick:\s*|\s*\(\d{4}-\d\d-\d\d[^)]*\)\s*$", "", title)}
    m = re.search(r"```json\s*(\{.*?\})\s*```", prev.get("body") or "", re.S)
    if m:
        try:
            j = json.loads(m.group(1))
            rec.update({k: j[k] for k in ("topic", "people", "heat_source_url") if j.get(k)})
        except ValueError:
            pass
    return rec


def same_story(pick, prev):
    """Why `pick` repeats `prev` ('' = a different story). Same heat source link; or at least two shared topic words that
    are not the people's names (the Red Cross / Trump library retitle shares red, cross, library); or, with no people on
    either side, most of the shorter topic's words. One shared person alone is never enough: a second Trump story is new."""
    prev = _pick_of(prev)
    a_url, b_url = str(pick.get("heat_source_url", "")).split("?")[0], str(prev.get("heat_source_url", "")).split("?")[0]
    if a_url and a_url == b_url: return "same source link"
    names = set()
    for p in list(pick.get("people") or []) + list(prev.get("people") or []):
        names |= _terms(p)
    ta, tb = _terms(pick.get("topic", "")), _terms(prev.get("topic", ""))
    shared = (ta & tb) - names
    if len(shared) >= 2: return "same topic words: " + ", ".join(sorted(shared))
    if ta and tb and len(ta & tb) >= 2 and len(ta & tb) >= 0.6 * min(len(ta), len(tb)): return "same topic words: " + ", ".join(sorted(ta & tb))
    return ""


def recent_picks(hours=24):
    """The last day's trend-pick issues (title + body), so the gate compares people, links and topic words, not titles."""
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        p = subprocess.run(["gh", "api", f"repos/maxsheahan/litmus-meter/issues?labels=trend-pick&state=all&since={since}&per_page=50",
                            "--jq", "[.[]|{title,body}]"], capture_output=True, text=True, timeout=60)
        return json.loads(p.stdout) if p.returncode == 0 else None
    except Exception:
        return None


def cmd_gate(a):
    pick = json.load(open(a.pick))
    cov = json.load(open(a.coverage)) if a.coverage and os.path.exists(a.coverage) else None
    recent = [l.strip() for l in open(a.recent) if l.strip()] if a.recent and os.path.exists(a.recent) else []
    fetched = None if a.no_fetch else recent_picks()
    probs = gate(pick, cov, (fetched or []) + recent)
    if fetched is None and not a.no_fetch:
        probs.append("could not read the last day's trend-pick issues (gh api): the repeat check ran on --recent titles only")
    print(json.dumps({"ok": not probs, "problems": probs}, indent=1))
    return 0 if not probs else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("quiet")
    s = sub.add_parser("scan"); s.add_argument("--out"); s.add_argument("--max", type=int, default=6); s.add_argument("--x-top", type=int, default=30)
    c = sub.add_parser("coverage"); c.add_argument("topic"); c.add_argument("--tags"); c.add_argument("--out"); c.add_argument("--private")
    g = sub.add_parser("gate"); g.add_argument("pick"); g.add_argument("--coverage"); g.add_argument("--recent"); g.add_argument("--no-fetch", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "quiet":
        t = now_pt(); q = is_quiet(t)
        print(("QUIET" if q else "OPEN") + f" {t:%H:%M %Z}")
        return 3 if q else 0
    return {"scan": cmd_scan, "coverage": cmd_coverage, "gate": cmd_gate}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
