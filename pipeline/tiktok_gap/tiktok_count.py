#!/usr/bin/env python3
"""Count what the 10 most-viewed TikToks on one story say, from the cloud, with no Chrome window on Max's Mac.

  tiktok_count.py find <dir> --topic "Trump Accounts" --terms "trump account,cuentas trump,spacex share" \
                      --slugs trump-accounts,trump-account-app,cuentas-trump [--days 7] [--until YYYY-MM-DD] [--links extra.txt]
  tiktok_count.py read <dir> --fact "5,800;fifty-eight hundred;5.800"      captions + on-screen text of the top 14 (about 3 min)
  tiktok_count.py report <dir>                                             COUNT.md and the tally the video shows

find    two lists merged and ranked by views: TikTok's public topic pages (discover.mjs) and the recent posts of the
        accounts in accounts.txt. --links adds video links from any other place (a TikTok search Max ran himself).
        A post counts as on topic when its description has one of --terms; popular posts from a topic page without one
        go to "check" in count.json, to be read by hand and moved with `tiktok_count.py keep <dir> <id>` or left out.
read    writes texts/<id>.txt for the first 14: description, TikTok's captions (or speech-to-text), and on-screen text,
        one frame every 2 s. "hit" marks a text that contains one of the --fact forms. Then Claude reads every text in
        full and fills "says" (true or false) and, when true, "quote" for each row. gap_gate.py refuses a row left empty.
"""
import argparse, concurrent.futures as cf, datetime as dt, glob, json, multiprocessing as mp, os, re, subprocess, sys, time, unicodedata
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
PT = ZoneInfo("America/Los_Angeles")
READ_N, TOP = 14, 10
YT = [sys.executable, "-m", "yt_dlp", "--no-warnings", "-q"]


def accounts(path=None):
    out = {}
    for l in open(path or os.path.join(HERE, "accounts.txt"), encoding="utf-8"):
        if l.strip() and not l.startswith("#"):
            h, n, k = (x.strip() for x in l.split("|"))
            out[h.lower()] = {"name": n, "kind": k}
    return out


def plain(t):
    t = unicodedata.normalize("NFKD", str(t).lower().replace("\u2019", "'"))
    return "".join(c for c in t if not unicodedata.combining(c))


def on_topic(text, terms):
    """A term matches with or without its spaces, so "trump account" also finds #trumpaccounts."""
    p = plain(text); q = p.replace(" ", "")
    return any(plain(t) in p or plain(t).replace(" ", "") in q for t in terms if t.strip())


def posted(vid):
    """The top 32 bits of a TikTok id are its post time."""
    return int(vid) >> 32


def wordless(desc):
    """A description that names nothing, so --terms can never find it (12-29: Aaron Parnas writes only "12/28")."""
    return len(re.findall(r"[^\W\d_]{3,}", re.sub(r"[#@]\S+", " ", desc))) < 3


def merge(rows, accts, since, until, terms):
    """Rows {id, account, views, desc, via} from every list -> (on topic, ranked; popular posts to check by hand)."""
    seen = {}
    for r in rows:
        if not since <= posted(r["id"]) < until or r.get("views") is None:
            continue
        old = seen.setdefault(r["id"], dict(r, via=[]))
        old["via"] = sorted(set(old["via"]) | set([r["via"]] if isinstance(r["via"], str) else r["via"]))
        old["views"] = max(old["views"], r["views"])
        if len(r.get("desc") or "") > len(old.get("desc") or ""):
            old["desc"] = r["desc"]
    out, check = [], []
    for r in sorted(seen.values(), key=lambda r: -r["views"]):
        a = accts.get(r["account"].lower())
        r["name"], r["kind"] = (a["name"], a["kind"]) if a else ("Creator", "creator")
        r["posted"] = dt.datetime.fromtimestamp(posted(r["id"]), PT).strftime("%Y-%m-%d %H:%M")
        if on_topic(r.get("desc") or "", terms):
            out.append(r)
        elif any(v != "account" for v in r["via"]) or wordless(r.get("desc") or ""):
            check.append(r)
    floor = out[TOP - 1]["views"] if len(out) >= TOP else 0
    return out, [r for r in check if r["views"] >= floor]


def run(cmd, timeout=90):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "timed out")


def list_account(h):
    """TikTok sometimes answers with an empty list (12-26: @abcnews, 1 run in 2), so an empty one is asked for again."""
    rows = []
    for wait in (0, 2, 5):
        time.sleep(wait)
        r = run(YT + ["--flat-playlist", "-I", "1:80", "--print", "%(id)s\t%(view_count)s\t%(description)j", f"https://www.tiktok.com/@{h}"], 60)
        for l in r.stdout.splitlines():
            p = l.split("\t", 2)
            if len(p) == 3 and p[0].isdigit() and p[1].isdigit():
                rows.append({"id": p[0], "account": h, "views": int(p[1]), "desc": json.loads(p[2]) or "", "via": "account"})
        if rows:
            break
    return h, rows


def topic_pages(slugs):
    """The same for a topic page that comes back with no videos."""
    pages = {}
    for _ in range(2):
        left = [s for s in slugs if not pages.get(s, {}).get("links")]
        if left:
            d = run(["node", os.path.join(HERE, "discover.mjs"), *left], 40 + 25 * len(left))
            pages.update(json.loads(d.stdout) if d.returncode == 0 and d.stdout.strip() else {})
    return pages


def heard(r, terms):
    """For a post whose description names nothing: True or False by TikTok's own captions, None when it has none."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        run(YT + ["--skip-download", "--write-subs", "--sub-langs", "all", "-o", os.path.join(d, "v.%(ext)s"), f"https://www.tiktok.com/@{r['account']}/video/{r['id']}"], 60)
        t = " ".join(vtt_text(p) for p in sorted(glob.glob(os.path.join(d, "*.vtt"))))
    return on_topic(t, terms) if t else None


def one_video(url, via):
    m = re.search(r"@([^/]+)/video/(\d+)", url)
    r = run(YT + ["--skip-download", "--print", "%(view_count)s\t%(description)j", url], 45)
    p = r.stdout.strip().split("\t", 1)
    if len(p) != 2 or not p[0].isdigit():
        return {"id": m[2], "account": m[1], "views": None, "desc": "", "via": via}
    return {"id": m[2], "account": m[1], "views": int(p[0]), "desc": json.loads(p[1]) or "", "via": via}


def save(d, c):
    json.dump(c, open(os.path.join(d, "count.json"), "w"), indent=1, ensure_ascii=False)


def load(d):
    return json.load(open(os.path.join(d, "count.json")))


def cmd_find(a):
    os.makedirs(a.dir, exist_ok=True)
    now = dt.datetime.now(PT)
    end = dt.datetime.strptime(a.until, "%Y-%m-%d").replace(tzinfo=PT) + dt.timedelta(days=1) if a.until else now
    start = end - dt.timedelta(days=a.days)
    lo, hi = int(start.timestamp()), int(end.timestamp())
    terms, slugs, accts = a.terms.split(","), [s for s in a.slugs.split(",") if s], accounts()
    with cf.ThreadPoolExecutor(12) as ex:
        disc = ex.submit(topic_pages, slugs)
        lists = list(ex.map(list_account, accts))
        pages = disc.result()
        urls = {u: "topic page" for v in pages.values() for u in v["links"]}
        if a.links:
            urls.update({u: "search" for u in re.findall(r"https://www\.tiktok\.com/@[^/\s]+/video/\d+", open(a.links).read())})
        have = {r["id"] for _, rs in lists for r in rs}
        urls = {u: v for u, v in urls.items() if lo <= posted(u.rsplit("/", 1)[1]) < hi}
        vids = list(ex.map(lambda kv: one_video(*kv), urls.items()))
    # TikTok's lists change between two reads minutes apart (12-29: two posts gone), so a second find keeps the first one's
    old = load(a.dir) if os.path.exists(os.path.join(a.dir, "count.json")) else {}
    keys = ("id", "account", "views", "desc", "via")
    earlier = [{k: r[k] for k in keys} for r in old.get("rows", []) + old.get("check", []) if all(k in r for k in keys)]
    rows = [r for _, rs in lists for r in rs] + vids + earlier
    top, check = merge(rows, accts, lo, hi, terms)
    mute = [r for r in check if wordless(r.get("desc") or "")]
    with cf.ThreadPoolExecutor(8) as ex:
        said = dict(zip((r["id"] for r in mute), ex.map(lambda r: heard(r, terms), mute)))
    check = [dict(r, heard=said.get(r["id"])) for r in check if said.get(r["id"]) is not False]
    failed = [r for r in vids if r["views"] is None and r["id"] not in have]
    c = {"topic": a.topic, "from": start.strftime("%Y-%m-%d"), "to": now.strftime("%Y-%m-%d") if not a.until else a.until,
         "read_at": now.strftime("%Y-%m-%d %H:%M PT"), "terms": terms,
         "found_by": {"topic_pages": {s: len(v["links"]) for s, v in pages.items()}, "accounts_read": sum(1 for _, r in lists if r),
                      "accounts_empty": [h for h, r in lists if not r], "search_links": bool(a.links), "unreadable": len(failed)},
         "rows": top[:READ_N + 6], "check": check[:40], "captions_off_topic": [i for i, h in said.items() if h is False]}
    save(a.dir, c)
    show(c)
    if not any(len(v["links"]) for v in pages.values()):
        sys.exit("count: no topic page listed a video, so creators are missing from this list. Try other --slugs before going on.")
    if len(top) < TOP:
        sys.exit(f"count: only {len(top)} TikToks on this story: too few for a top 10. Pick another story.")


def show(c):
    print(f"{c['topic']}: {c['from']} to {c['to']}; accounts read {c['found_by']['accounts_read']}, topic pages {c['found_by']['topic_pages']}")
    if c["found_by"]["accounts_empty"]:
        print("NOT READ (asked 3 times): " + " ".join(c["found_by"]["accounts_empty"]))
    for i, r in enumerate(c["rows"], 1):
        print(f"{i:>3} {r['views']:>10,}  {r['name'][:22]:<22} @{r['account'][:22]:<22} {r['posted'][5:]}  {r['id']}  {(r['desc'] or '')[:70]!r}")
    if c["check"]:
        print("CHECK BY HAND (popular, but no term in the description: on a topic page, or a description that names nothing; * = the captions say a term):")
        for r in c["check"]:
            print(f"  {'*' if r.get('heard') else ' '} {r['views']:>10,}  @{r['account'][:22]:<22} {r['id']}  {(r['desc'] or '')[:90]!r}")


    if c.get("captions_off_topic"):
        print(f"Left out, their descriptions name nothing and their captions have none of --terms: {len(c['captions_off_topic'])} popular posts")


def cmd_keep(a):
    c = load(a.dir)
    mv = [r for r in c["check"] if r["id"] in a.ids]
    drop = [r for r in c["rows"] if r["id"] in a.drop]
    c["check"] = [r for r in c["check"] if r not in mv]
    c["rows"] = sorted([r for r in c["rows"] if r not in drop] + mv, key=lambda r: -r["views"])
    c.setdefault("dropped", []).extend({"id": r["id"], "account": r["account"], "views": r["views"], "why": a.why} for r in drop)
    if drop and not a.why:
        sys.exit("count: --drop needs --why")
    save(a.dir, c); show(c)


def vtt_text(path):
    out = []
    for l in open(path, encoding="utf-8"):
        l = re.sub(r"<[^>]+>", "", l).strip()
        if l and l != "WEBVTT" and "-->" not in l and not l.isdigit() and (not out or out[-1] != l):
            out.append(l)
    return " ".join(out)


def screen_text(mp4, d):
    import cv2
    import numpy as np
    from rapidocr_onnxruntime import RapidOCR
    cv2.setNumThreads(1); os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", "fps=1/2,scale=540:-2", os.path.join(d, "%03d.jpg")])
    ocr, seen, last = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1), [], None
    for j in sorted(glob.glob(os.path.join(d, "*.jpg"))):
        g = cv2.resize(cv2.imread(j, 0), (135, 240), interpolation=cv2.INTER_AREA).astype(np.int16)
        if last is not None and (np.abs(g - last) > 25).mean() < .002:   # the same picture as the last one read
            continue
        last = g
        for x in ocr(j)[0] or []:
            t = x[1].strip()
            if len(t) > 3 and float(x[2]) > .6 and t not in seen:
                seen.append(t)
    return " | ".join(seen)


def speech_text(mp4):
    w, m = os.environ.get("WHISPER"), os.environ.get("WHISPER_MODEL")
    if not (w and m):
        return ""
    wav = mp4 + ".wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", wav])
    mine = os.sched_getaffinity(0); os.sched_setaffinity(0, range(os.cpu_count()))   # speech needs more than one core
    try:
        return " ".join(run([w, "-m", m, "-f", wav, "-nt", "-np"], 300).stdout.split())
    finally:
        os.sched_setaffinity(0, mine)


def one_core(q):
    """Each reader keeps to its own core. The text reader takes every core it sees, so four of them ran 3 times slower."""
    os.sched_setaffinity(0, {q.get()})


def read_one(args):
    d, r = args
    v, base = os.path.join(d, "videos"), os.path.join(d, "videos", r["id"])
    url, done = f"https://www.tiktok.com/@{r['account']}/video/{r['id']}", base + ".read.json"
    if os.path.exists(done):   # a run cut short carries on where it stopped
        return json.load(open(done))
    if not glob.glob(base + ".mp4"):
        run(YT + ["--write-subs", "--sub-langs", "all", "-f", "b[ext=mp4]/b", "-o", os.path.join(v, "%(id)s.%(ext)s"), url], 120)
    subs = sorted(glob.glob(base + ".*.vtt"))
    said, how = " ".join(vtt_text(s) for s in subs), "captions"
    if not said and os.path.exists(base + ".mp4"):
        said, how = speech_text(base + ".mp4"), "speech-to-text"
    screen = screen_text(base + ".mp4", base + "-fr") if os.path.exists(base + ".mp4") else None
    got = {"said": said, "said_from": how if said else "none", "screen": screen}
    if screen is not None:
        json.dump(got, open(done, "w"), ensure_ascii=False)
    print(f"read {r['name']} {r['id']}", flush=True)
    return got


def has_fact(text, forms):
    p = re.sub(r"\s+", " ", plain(text))
    return [f for f in forms if f.strip() and re.search(r"(?<![\d,.])" + re.escape(plain(f.strip())) + r"(?!\d)", p)]


def cmd_read(a):
    c = load(a.dir); os.makedirs(os.path.join(a.dir, "videos"), exist_ok=True); os.makedirs(os.path.join(a.dir, "texts"), exist_ok=True)
    forms = a.fact.split(";"); rows = c["rows"][:READ_N]
    cores = sorted(os.sched_getaffinity(0)); q = mp.Queue()
    for x in cores:
        q.put(x)
    with cf.ProcessPoolExecutor(len(cores), initializer=one_core, initargs=(q,)) as ex:
        got = list(ex.map(read_one, [(a.dir, r) for r in rows]))
    c["fact_forms"] = forms
    for i, (r, g) in enumerate(zip(rows, got), 1):
        text = f"DESCRIPTION: {r['desc']}\n\nSAID ({g['said_from']}): {g['said']}\n\nON SCREEN: {g['screen'] if g['screen'] is not None else 'NOT READ'}\n"
        open(os.path.join(a.dir, "texts", r["id"] + ".txt"), "w").write(text)
        r["read"] = {"said": g["said_from"], "screen": g["screen"] is not None}
        r["hit"] = has_fact(text, forms); r.setdefault("says", None); r.setdefault("quote", ""); r.setdefault("on_claim", None)
        print(f"{i:>3} {r['name']:<22} said: {g['said_from']:<15} screen: {'read' if g['screen'] is not None else 'NOT READ'}  hit: {r['hit'] or '-'}")
    save(a.dir, c)
    print(f"Now read every file in {a.dir}/texts in full and set \"says\" (and \"quote\") for each row in count.json,\n"
          "and \"on_claim\" for the first {TOP}: true (with \"claim_quote\") or false (with \"about\"). Then fill in \"claim\", and \"covers\" if any is false.")


def tally(c):
    """What the tally screen shows. Built from the rows, never typed."""
    top = c["rows"][:TOP]
    tiles = [{"name": r["name"], "says": bool(r["says"])} for r in top]
    later = next(((i, r) for i, r in enumerate(c["rows"][TOP:READ_N], TOP + 1) if r.get("says")), None)
    return {"n": sum(t["says"] for t in tiles), "of": TOP, "tiles": tiles, "later": later and {"rank": later[0], "name": later[1]["name"]}}


def on_claim(c):
    """How many of the 10 are about the very thing the clip's claim is about, not only the wider story."""
    return sum(r.get("on_claim") is True for r in c["rows"][:TOP])


def claim_line(c):
    n = on_claim(c)
    return f"{n} of the {TOP} {'is' if n == 1 else 'are'} about {c['claim']}."


def cmd_report(a):
    c = load(a.dir); t = tally(c); f = c["found_by"]
    on = lambda i, r: "" if i > TOP else "yes" if r.get("on_claim") else "no: " + r.get("about", "not filled in")
    L = [f"# {c['topic']}: what the 10 most-viewed TikToks said (read {c['read_at']})", "",
         f"Posts from {c['from']} to {c['to']}. Found through TikTok's public topic pages ({', '.join(f['topic_pages'])}) and the recent posts of "
         f"{f['accounts_read']} accounts" + (", plus links added by hand" if f["search_links"] else ". TikTok's own search was not used, so say \"the 10 most-viewed we found\"") + ".",
         "", "| # | Account | Views | On the claim | Says it | Their words |", "|---|---|---|---|---|---|"]
    for i, r in enumerate(c["rows"][:READ_N], 1):
        L.append(f"| {i} | {r['name']} ([{r['account']}](https://www.tiktok.com/@{r['account']}/video/{r['id']})) | {r['views']:,} | {on(i, r)} | {'yes' if r.get('says') else 'no'} | {r.get('quote') or ''} |")
    L += ["", f"Result: {t['n']} of {t['of']}." + (f" No. {t['later']['rank']}, {t['later']['name']}, did say it." if t["later"] else "")]
    if c.get("claim"):
        L.append(claim_line(c) + (f" The video says they cover {c['covers']}." if on_claim(c) < TOP and c.get("covers") else ""))
    for r in c.get("dropped", []):
        L.append(f"- Left out: {r['account']} {r['id']} ({r['views']:,} views): {r['why']}")
    open(os.path.join(a.dir, "COUNT.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = ap.add_subparsers(dest="cmd", required=True)
    p = s.add_parser("find"); p.add_argument("dir"); p.add_argument("--topic", required=True); p.add_argument("--terms", required=True); p.add_argument("--slugs", required=True)
    p.add_argument("--days", type=int, default=7); p.add_argument("--until"); p.add_argument("--links"); p.set_defaults(f=cmd_find)
    p = s.add_parser("keep"); p.add_argument("dir"); p.add_argument("ids", nargs="*"); p.add_argument("--drop", nargs="*", default=[]); p.add_argument("--why", default=""); p.set_defaults(f=cmd_keep)
    p = s.add_parser("read"); p.add_argument("dir"); p.add_argument("--fact", required=True); p.set_defaults(f=cmd_read)
    p = s.add_parser("report"); p.add_argument("dir"); p.set_defaults(f=cmd_report)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
