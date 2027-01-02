#!/usr/bin/env python3
"""The day's single "LITMUS videos" page, the upload ledger, and the gates that hang off them. Stdlib only.

Max, 2026-12-17: "We always put these in documents with the video, with the thumbnail, with the cover, with the
caption." A video counts as DELIVERED only when it is on that day's one page with its player, download, cover and
caption (`verify`). Saving it to a folder is not delivery. The same ledger refuses a clip that is already up
(2026-12-17: CBS was rebuilt after Max had posted it) and a cut whose layout differs from the cuts already posted in
its series (2026-12-17: Cantor shipped without the stacked question layout the Axios and CBS cuts use).

  videos_page.py stage  --id ID --title T --video V --cover C --caption-file F --run-dir RUN [--series S] [--key K]
                        [--spec dash-spec.json] [--render-flags "--flag ..."] [--layout-approval "<Max's words>"]
                        [--supersedes YT_ID]            records the cut as ready; refuses on the gates below
                        --cover is the TikTok cover (thumb-tiktok-cover.jpg / thumb-tiktok.jpg): cover_gate.py refuses it when it
                        looks like any cover staged or posted in the last 14 days (Max 2026-12-17: every TikTok video needs a
                        different-looking cover); verify re-checks every cover on the page
  videos_page.py build  --day YYYY-MM-DD --out DIR      copies files and writes DIR/index.html + manifest.json
  videos_page.py verify --day YYYY-MM-DD --out DIR [--id ID]   the delivery gate: exit 0 prints DELIVERED <path>
                        --three: the morning page. Also fails unless the full Deep Dive, its 30-second cut and "What TikTok left out" are
                        all on it, or --missing "<why>" says which is not and why (Max 2027-01-01: "We do three videos every day")
  videos_page.py check  --video V --package P.json      what upload_youtube.py asks before sending a byte
  videos_page.py shown  --id ID                         run right after the page link goes to Max
  videos_page.py unseen [--minutes 10]                  exit 1 listing cuts ready but not yet shown
  videos_page.py record --id ID --youtube-id YT         called by upload_youtube.py after a successful upload

Ledger: pipeline/ledger/videos.json (env LITMUS_VIDEOS_LEDGER overrides). Commit it with the run; the page is built
from it. Layout fingerprint = template + schema + analysis method + the sorted `--flags` the render ran with
(paths and values dropped) + the spec's mode names, so a different template or a flag that is not in the posted
cuts is a difference. It cannot see a difference that neither the spec nor the flags record.
"""
import argparse, contextlib, datetime, fcntl, glob, hashlib, html, json, os, re, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cover_gate
DEFAULT_LEDGER = os.path.join(HERE, "..", "ledger", "videos.json")
PARTS = ("video", "cover", "caption")


def ledger_path(env=None):
    return (env or os.environ).get("LITMUS_VIDEOS_LEDGER") or DEFAULT_LEDGER


def load(path=None):
    path = path or ledger_path()
    if not os.path.exists(path):
        return {"version": 1, "entries": []}
    return json.load(open(path))


def save(led, path=None):
    path = path or ledger_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as f:
        json.dump(led, f, indent=1, sort_keys=True)
        f.write("\n")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def same_picture(path, digest, source=None):
    """The file is the one that was staged: byte for byte, or, for a JPEG, once the metadata is left out. The project's shared folder
    writes its own metadata block into every image saved there (12-31: the cover it changed that way read as NOT DELIVERED)."""
    return sha256(path) == digest or bool(source and os.path.isfile(source) and jpeg_core(path) and jpeg_core(path) == jpeg_core(source))


def jpeg_core(path):
    """A JPEG without its APP1-APP15 and comment blocks (the picture itself), or None for any other file."""
    d = open(path, "rb").read()
    if d[:2] != b"\xff\xd8": return None
    out, i = d[:2], 2
    while i + 4 <= len(d) and d[i] == 0xFF and d[i + 1] != 0xDA:
        n = 2 + int.from_bytes(d[i + 2:i + 4], "big")
        if not (0xE1 <= d[i + 1] <= 0xEF or d[i + 1] == 0xFE): out += d[i:i + n]
        i += n
    return out + d[i:]


@contextlib.contextmanager
def locked(path=None):
    """One writer at a time: load, change and save inside it (12-31: two `stage` commands at once lost one cut's entry)."""
    path = os.path.abspath(path or ledger_path())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(os.path.join(tempfile.gettempdir(), "litmus-ledger-" + hashlib.sha256(path.encode()).hexdigest()[:12] + ".lock"), "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")


def today_pt(now=None):
    from zoneinfo import ZoneInfo
    return (now or datetime.datetime.now(ZoneInfo("America/Los_Angeles"))).date().isoformat()


def layout_fingerprint(spec=None, flags=""):
    """What a cut's layout is made of, from its dash spec and the flags the render ran with."""
    spec = spec or {}
    flag_names = sorted({t.split("=")[0] for t in str(flags).split() if t.startswith("--")})
    modes = sorted({m.get("mode") for m in spec.get("modes", []) if isinstance(m, dict) and m.get("mode")})
    return {"template": spec.get("template"), "schema": spec.get("schema"),
            "analysis_method": spec.get("analysis_method"), "modes": modes, "flags": flag_names}


def layout_diff(a, b):
    return [f"{k}: {a.get(k)!r} vs {b.get(k)!r}" for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]


def posted(led, series, exclude_id=None):
    return [e for e in led["entries"] if e.get("series") == series and e.get("status") == "uploaded"
            and e.get("layout") and e.get("id") != exclude_id]


def series_problems(entry, led):
    """A cut in a series renders like the cuts already posted in it, unless Max approved the difference."""
    if not entry.get("series") or entry.get("layout_approval"):
        return []
    prior = posted(led, entry["series"], entry.get("id"))
    if not prior:
        return []
    ref = max(prior, key=lambda e: e.get("uploaded_at", ""))
    diff = layout_diff(ref["layout"], entry.get("layout") or {})
    if not diff:
        return []
    return [f"layout differs from the posted {entry['series']!r} cut {ref['id']} ({'; '.join(diff)}): render it like the posted cuts, "
            f"or pass --layout-approval with Max's words approving the difference"]


def replaced_ids(led, supersedes):
    """The named video plus every upload it had itself replaced: a third version of a clip names only the second."""
    by_id, out = {e.get("youtube_id"): e for e in led["entries"] if e.get("youtube_id")}, set()
    while supersedes and supersedes not in out:
        out.add(supersedes)
        supersedes = (by_id.get(supersedes) or {}).get("supersedes")
    return out


def duplicate_problems(key, digest, led, supersedes=None, own_id=None):
    bad = []
    replaced = replaced_ids(led, supersedes)
    for e in led["entries"]:
        if e.get("status") != "uploaded" or e.get("id") == own_id:
            continue
        if e.get("youtube_id") in replaced:
            continue
        if digest and e.get("sha256") == digest:
            bad.append(f"these exact bytes are already up as {e.get('youtube_id') or e['id']}")
        elif key and e.get("key") == key:
            bad.append(f"clip {key!r} is already up as {e.get('youtube_id') or e['id']}: a rebuild needs "
                       f"\"supersedes\": \"<that video id>\" in the package, which says it replaces it")
    return bad


def part_problems(entry):
    bad = []
    for p in PARTS:
        v = entry.get("caption_text") if p == "caption" else (entry.get("files") or {}).get(p)
        if not v or (p != "caption" and not (os.path.isfile(v) and os.path.getsize(v) > 0)):
            bad.append(f"{p} missing: the page needs the video, the cover and the caption")
    return bad


def prior_covers(led, before=None, own_id=None):
    """Every cover on record: seeds posted outside the ledger (led["covers"]) and each staged or uploaded entry's cover_fp.
    `before` (a ready_at) keeps only entries staged earlier, so two covers on one page are not each reported against the other."""
    seen = {}
    for c in led.get("covers", []):
        seen[c["id"]] = c
    for e in led["entries"]:
        if e.get("cover_fp") and e.get("status") in ("staged", "uploaded") and e["id"] != own_id:
            if before and (e.get("ready_at") or "") >= before:
                seen.pop(e["id"], None); continue
            seen[e["id"]] = dict(e["cover_fp"], id=e["id"], day=e.get("day"))
    return list(seen.values())


def cover_problems(entry, led, before=None):
    """Max 2026-12-17: the Axios, CBS and Cantor covers were one design in one palette. Refuse a cover too close to any from the last 14 days."""
    if not entry.get("cover_fp"):
        return ["cover not fingerprinted: stage with videos_page.py (it reads the cover image and its thumb.jpg.stamp.json) so cover_gate.py can compare it"]
    return cover_gate.problems(entry["cover_fp"], prior_covers(led, before, entry["id"]), entry.get("day") or today_pt(), entry["id"])


MIRROR_EXT = (".json", ".jsonl", ".txt", ".md", ".csv", ".tsv", ".srt", ".vtt", ".html", ".mjs", ".py", ".sh")
MIRROR_MAX_BYTES = 5 * 1024 * 1024
MIRROR_SKIP = ("node_modules", ".git")


def mirror_root(env=None):
    """The shared folder every thread can read: LITMUS_RUN_MIRROR, else /mnt/project-files/runs where that mount exists."""
    env = env or os.environ
    if env.get("LITMUS_RUN_MIRROR"):
        return env["LITMUS_RUN_MIRROR"]
    return "/mnt/project-files/runs" if os.path.isdir("/mnt/project-files") else None


def run_files(run_dir):
    """The run folder's analysis, queue, score, spec and caption files (small text and json), relative paths."""
    out = []
    for root, dirs, files in os.walk(run_dir):
        dirs[:] = [d for d in dirs if d not in MIRROR_SKIP]
        for f in files:
            p = os.path.join(root, f)
            if f.endswith(MIRROR_EXT) and os.path.getsize(p) <= MIRROR_MAX_BYTES:
                out.append(os.path.relpath(p, run_dir))
    return sorted(out)


def mirror_dest(root, day, id):
    return os.path.join(root, day, slug(id))


def mirror_run(run_dir, day, id, root):
    dest = mirror_dest(root, day, id)
    for rel in run_files(run_dir):
        t = os.path.join(dest, rel); os.makedirs(os.path.dirname(t), exist_ok=True)
        shutil.copyfile(os.path.join(run_dir, rel), t)
    return dest


def mirror_problems(run_dir, day, id, root):
    """Max 2026-12-17: Bessent lost its analysis when its old thread stopped and had to rebuild it. A run folder lives on a
    thread's own machine until it is mirrored: every analysis, queue and score file must be in the shared folder, byte for byte."""
    if not run_dir or not os.path.isdir(run_dir):
        return ["no run folder: pass --run-dir (the folder with the analysis, queues and scoring files)"]
    files = run_files(run_dir)
    if not files:
        return [f"{run_dir} holds no analysis, queue or score files to mirror: is this the run folder?"]
    if not root:
        return ["no shared folder here (/mnt/project-files or LITMUS_RUN_MIRROR): the run folder cannot be mirrored"]
    dest, bad = mirror_dest(root, day, id), []
    for rel in files:
        t = os.path.join(dest, rel)
        if not os.path.isfile(t):
            bad.append(f"{rel} missing from {dest}")
        elif sha256(t) != sha256(os.path.join(run_dir, rel)):
            bad.append(f"{rel} differs from {dest}")
    return bad[:6] + ([f"... {len(bad) - 6} more"] if len(bad) > 6 else [])


def funnel_problems(run_dir, waiver=None):
    """A dash2 run (dash-spec.json in the run folder) must have run its independent steps in parallel (funnel_par.py verify)."""
    import funnel_par
    if not run_dir or not any(os.path.isfile(os.path.join(run_dir, p, "dash-spec.json")) for p in ("", "out")):
        return []
    bad = funnel_par.problems(run_dir)
    if bad and waiver and waiver.strip():
        for g in funnel_par.GROUPS:
            if any(p.startswith(g + ":") for p in bad): funnel_par.main(["waive", g, "--dir", run_dir, "--reason", waiver])
        return []
    return [f"funnel not parallel ({p}); run the steps with funnel_par.py or pass --funnel-waiver \"<why>\"" for p in bad]


def stage(led, entry):
    """Add or replace one ready cut. Returns the refusals (empty = staged)."""
    entry = dict(entry, status="staged")
    bad = part_problems(entry) + series_problems(entry, led) + cover_problems(entry, led)
    if not entry.get("mirror"):
        bad.append("run folder not mirrored to the shared folder: run videos_page.py stage with --run-dir")
    bad += duplicate_problems(entry.get("key"), entry.get("sha256"), led, entry.get("supersedes"), entry["id"])
    if bad:
        return bad
    led["entries"] = [e for e in led["entries"] if e["id"] != entry["id"]] + [dict(entry, ready_at=entry.get("ready_at") or
                      datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"))]
    return []


def upload_problems(pkg, video, hold, led=None):
    """The refusals upload_youtube.py adds: duplicate clip, then (hand-approved uploads) staged on the page with a series-true layout."""
    led = led or load()
    digest = sha256(video)
    key = pkg.get("clip_key") or slug(pkg.get("title", ""))
    bad = duplicate_problems(key, digest, led, pkg.get("supersedes"))
    staged = [e for e in led["entries"] if e.get("sha256") == digest and e.get("status") in ("staged", "uploaded")]
    if hold and not pkg.get("watch_only"):
        if not staged:
            bad.append("this cut is not staged on the day's LITMUS videos page: run videos_page.py stage (video, cover, caption) "
                       "so Max reviews the cut on the page before it uploads")
        else:
            bad += part_problems(staged[-1]) + series_problems(staged[-1], led)
    return bad


def record_upload(led, digest, youtube_id, key=None, title=None, day=None, supersedes=None):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    for e in led["entries"]:
        if e.get("sha256") == digest and e.get("status") in ("staged", "uploaded"):
            e.update(status="uploaded", youtube_id=youtube_id, uploaded_at=now, url=f"https://youtube.com/shorts/{youtube_id}",
                     supersedes=supersedes or e.get("supersedes"))
            return e
    e = {"id": youtube_id, "key": key, "title": title, "sha256": digest, "day": day or today_pt(), "status": "uploaded",
         "youtube_id": youtube_id, "uploaded_at": now, "url": f"https://youtube.com/shorts/{youtube_id}",
         "supersedes": supersedes, "unstaged": True}
    led["entries"].append(e)
    return e


# ---------------- the page ----------------
CSS = ("body{font:16px/1.4 system-ui,sans-serif;margin:0 auto;max-width:640px;padding:12px;color:#111;background:#fff}"
       "@media(prefers-color-scheme:dark){body{color:#eee;background:#111}.c{border-color:#444}textarea{background:#222;color:#eee}}"
       ".c{border:1px solid #ccc;border-radius:10px;padding:10px;margin:14px 0}video{width:100%;max-height:70vh;background:#000}"
       "img{width:100%;max-width:270px;display:block;margin:8px 0}button{display:inline-block;padding:10px 14px;margin:4px 6px 4px 0;"
       "border:1px solid #888;border-radius:8px;background:none;color:inherit;font:inherit;text-decoration:none}"
       "textarea{width:100%;box-sizing:border-box;min-height:7em;font:inherit}h1{font-size:1.2em}h2{font-size:1.05em;margin:0 0 6px}")
JS = ("function cp(id,b){var t=document.getElementById(id);t.select();t.setSelectionRange(0,99999);"
      "(navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(t.value):Promise.reject()).catch(function(){document.execCommand('copy')})"
      ".finally(function(){b.textContent='Copied'})}"
      # A plain <a download> does nothing inside an artifact (12-15, 12-23 and 12-24 pages): save through the downloads
      # capability there, and through a plain link when the page is opened as a file.
      "async function dl(f,b){var t=b.dataset.t||(b.dataset.t=b.textContent);b.textContent='Preparing...';try{"
      "if(window.claude&&window.claude.use){var d=await window.claude.use('downloads');if(!d)throw new Error('page published without downloads');"
      "var r=await fetch(f);if(!r.ok)throw new Error('file '+r.status);await d.save({filename:f,data:await r.blob()})}"
      "else{var a=document.createElement('a');a.href=f;a.download=f;document.body.appendChild(a);a.click();a.remove()}"
      "b.textContent='Saved. '+t}catch(e){b.textContent='Download failed: '+(e&&e.message||e)}}")
PUBLISH_NOTE = "publish it as an artifact with the downloads capability declared, or the download buttons cannot save"


# Max 2027-01-01 9:38 AM PT: "We do three videos every day. Two deep cuts and a what Tim tok left out." That morning's page held two.
GAP = "What TikTok left out"
THREE = ("the full Deep Dive", "the 30-second cut", GAP)


def kind(e):
    """Which of the day's three videos an entry is, or None."""
    i = str(e.get("id", ""))
    if e.get("series") == GAP or i.startswith("tiktok-gap-"): return GAP
    if re.search(r"(^|-)(dd30|cut30|30s)(-|$)", i): return THREE[1]
    return THREE[0] if i.startswith("deepdive-") else None


def page_file(e, part):
    """A staged file: where it was staged, or (another thread staged it, its disk is gone) in that night's own page in the shared folder."""
    src = (e.get("files") or {}).get(part)
    if src and os.path.isfile(src): return src
    if not (src and e.get("mirror")): return None
    root = os.path.dirname(os.path.dirname(os.path.dirname(e["mirror"].rstrip("/"))))
    hits = glob.glob(os.path.join(root, "tiktok-gap", "*", "videos-page", f"{slug(e['id'])}-{part}.*"))
    return hits[0] if hits else None


def night_before(led, day):
    """Last night's "What TikTok left out", for a morning page whose own evening has not come yet."""
    if any(kind(e) == GAP and e.get("day") == day for e in led["entries"]): return []
    eve = (datetime.date.fromisoformat(day) - datetime.timedelta(days=1)).isoformat()
    got = [e for e in led["entries"] if kind(e) == GAP and e.get("day") == eve and e.get("status") in ("staged", "uploaded")]
    return [e for e in got[-1:] if page_file(e, "video") and page_file(e, "cover")]


def three_missing(led, man):
    by_id = {e["id"]: e for e in led["entries"]}
    have = {kind(by_id.get(m["id"], m)) for m in man}
    return [t for t in THREE if t not in have]


def dl_button(name, label):
    return f'<button type="button" data-f="{name}" onclick="dl(this.dataset.f,this)">{label}</button>'


def build(led, day, out):
    ents = [e for e in led["entries"] if e.get("day") == day and e.get("status") in ("staged", "uploaded") and not e.get("unstaged")]
    os.makedirs(out, exist_ok=True)
    man, cards = [], []
    for e in sorted(ents, key=lambda e: e.get("ready_at", "")) + night_before(led, day):
        n = slug(e["id"])
        row = {"id": e["id"], "title": e.get("title"), "files": {}}
        for p, ext in (("video", ".mp4"), ("cover", ".jpg")):
            src = page_file(e, p)
            if src:
                name = f"{n}-{p}{os.path.splitext(src)[1] or ext}"
                if os.path.abspath(src) != os.path.abspath(os.path.join(out, name)):
                    shutil.copyfile(src, os.path.join(out, name))
                row["files"][p] = name
        row["caption"] = e.get("caption_text") or ""
        man.append(row)
        f, t = row["files"], html.escape(e.get("title") or e["id"])
        link = f'<p><a href="{html.escape(e["url"])}">YouTube</a></p>' if e.get("url") else ""
        if e.get("day") != day:  # Max 2027-01-01 1:30 PM, on one shown as that day's: "That TikTok daily is from yesterday I think"
            link += f'<p><b>Made {datetime.date.fromisoformat(e["day"]):%A, %B %-d}, the evening before</b></p>'
        g = f'<p><b>{html.escape(e["grade"])}</b></p>' if e.get("grade") else ""
        cards.append(f'<div class="c" id="{n}"><h2>{t}</h2>{link}{g}'
                     f'<video controls playsinline preload="metadata" poster="{f.get("cover", "")}" src="{f.get("video", "")}"></video>'
                     f'{dl_button(f.get("video", ""), "Download video")}'
                     f'<img src="{f.get("cover", "")}" alt="cover">{dl_button(f.get("cover", ""), "Download cover")}'
                     f'<textarea id="cap-{n}" readonly>{html.escape(row["caption"])}</textarea>'
                     f'<button type="button" onclick="cp(\'cap-{n}\',this)">Copy caption</button></div>')
    page = (f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="color-scheme" content="light dark"><title>LITMUS videos {day}</title><style>{CSS}</style>'
            f'<h1>LITMUS videos {day}</h1>{"".join(cards) or "<p>No videos staged for this day.</p>"}<script>{JS}</script>')
    open(os.path.join(out, "index.html"), "w").write(page)
    json.dump({"day": day, "entries": man}, open(os.path.join(out, "manifest.json"), "w"), indent=1)
    return man


def verify(led, day, out, only=None):
    """The delivery gate. Returns the problems; empty means every wanted cut is on the page with all four parts."""
    mf, idx = os.path.join(out, "manifest.json"), os.path.join(out, "index.html")
    if not (os.path.isfile(mf) and os.path.isfile(idx)):
        return [f"no page at {out}: run videos_page.py build"]
    man = {m["id"]: m for m in json.load(open(mf)).get("entries", [])}
    page = open(idx).read()
    want = [e["id"] for e in led["entries"] if e.get("day") == day and e.get("status") in ("staged", "uploaded")
            and not e.get("unstaged") and (not only or e["id"] == only)]
    if only and not want:
        return [f"{only} is not staged for {day}"]
    carried = [] if only else [e["id"] for e in night_before(led, day)]  # its own thread checked its cover and files that evening
    bad = []
    for i in want + carried:
        m = man.get(i)
        if not m:
            bad.append(f"{i} is not on the page")
            continue
        for p in ("video", "cover"):
            f = m["files"].get(p)
            if not f or not os.path.isfile(os.path.join(out, f)) or not os.path.getsize(os.path.join(out, f)):
                bad.append(f"{i}: {p} file missing from the page folder")
            elif f'data-f="{f}"' not in page or "claude.use('downloads')" not in page:
                bad.append(f"{i}: no working download button for the {p} (a plain download link does nothing in an artifact)")
        if "<video" not in page or f'id="{slug(i)}"' not in page:
            bad.append(f"{i}: no player on the page")
        if not m.get("caption") or f'id="cap-{slug(i)}"' not in page:
            bad.append(f"{i}: caption missing")
        if i in carried: continue
        ent = next((e for e in led["entries"] if e["id"] == i), {})
        if not ent.get("mirror"):
            bad.append(f"{i}: run folder not mirrored to the shared folder")
        cf = m["files"].get("cover")
        if ent.get("cover_sha") and cf and os.path.isfile(os.path.join(out, cf)) and not same_picture(os.path.join(out, cf), ent["cover_sha"], (ent.get("files") or {}).get("cover")):
            bad.append(f"{i}: the cover on the page is not the cover that passed the variety gate")
        bad += [f"{i}: {b}" for b in cover_problems(ent, led, before=ent.get("ready_at"))]
    return bad


def mark_shown(led, id, now=None):
    """Call right after the page link is posted to Max: the cut has been seen-by-offer, so it stops counting as unseen."""
    for e in led["entries"]:
        if e["id"] == id:
            e["shown_at"] = (now or datetime.datetime.now(datetime.timezone.utc)).isoformat(timespec="seconds"); return True
    return False


def unseen(led, minutes=10, now=None):
    """Staged cuts ready for more than `minutes` that Max has not been shown (2026-12-17: the Lutnick renders finished 9:50 and sat unseen for an hour)."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = []
    for e in led["entries"]:
        if e.get("status") != "staged" or e.get("shown_at") or not e.get("ready_at"):
            continue
        age = (now - datetime.datetime.fromisoformat(e["ready_at"])).total_seconds() / 60
        if age > minutes:
            out.append((e["id"], round(age)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stage")
    for a in ("id", "title", "video", "cover"):
        s.add_argument("--" + a, required=True)
    s.add_argument("--caption-file", required=True)
    s.add_argument("--run-dir", required=True)
    for a in ("series", "key", "spec", "render-flags", "layout-approval", "supersedes", "day", "funnel-waiver"):
        s.add_argument("--" + a)
    b = sub.add_parser("build"); b.add_argument("--day", default=today_pt()); b.add_argument("--out", required=True)
    v = sub.add_parser("verify"); v.add_argument("--day", default=today_pt()); v.add_argument("--out", required=True); v.add_argument("--id"); v.add_argument("--three", action="store_true"); v.add_argument("--missing")
    c = sub.add_parser("check"); c.add_argument("--video", required=True); c.add_argument("--package", required=True); c.add_argument("--hold", action="store_true")
    sh = sub.add_parser("shown"); sh.add_argument("--id", required=True)
    un = sub.add_parser("unseen"); un.add_argument("--minutes", type=int, default=10)
    r = sub.add_parser("record"); r.add_argument("--id", required=True); r.add_argument("--youtube-id", required=True)
    a = ap.parse_args(argv)
    with locked() if a.cmd in ("stage", "shown", "record") else contextlib.nullcontext():
        return run(a)


def run(a):
    led = load()
    if a.cmd == "stage":
        spec = json.load(open(a.spec)) if a.spec else {}
        entry = {"id": a.id, "title": a.title, "series": a.series, "key": a.key or slug(a.title), "day": a.day or today_pt(),
                 "sha256": sha256(a.video), "files": {"video": os.path.abspath(a.video), "cover": os.path.abspath(a.cover)},
                 "caption_text": open(a.caption_file).read().strip(), "layout": layout_fingerprint(spec, a.render_flags or ""),
                 "layout_approval": a.layout_approval, "supersedes": a.supersedes}
        sys.path.insert(0, os.path.join(HERE, "..", "headlines"))
        import grade  # Max sees the grade beside the cut, above all when it is not the A+ he asked for
        entry["grade"] = grade.label(a.video)
        entry["cover_fp"] = cover_gate.fingerprint(a.cover); entry["cover_sha"] = sha256(a.cover)
        fb = funnel_problems(a.run_dir, a.funnel_waiver)
        if fb:
            print("REFUSED: " + "; ".join(fb)); return 1
        root = mirror_root()
        if root and os.path.isdir(a.run_dir) and run_files(a.run_dir):
            mirror_run(a.run_dir, entry["day"], a.id, root)
        mb = mirror_problems(a.run_dir, entry["day"], a.id, root)
        if mb:
            print("REFUSED: run folder not mirrored: " + "; ".join(mb)); return 1
        entry["mirror"] = mirror_dest(root, entry["day"], a.id)
        bad = stage(led, entry)
        if bad:
            print("REFUSED: " + "; ".join(bad)); return 1
        save(led); print(f"STAGED {a.id}: next, videos_page.py build --out <dir>, then verify"); return 0
    if a.cmd == "build":
        n = len(build(led, a.day, a.out)); print(f"built {n} cut(s) at {a.out}: {PUBLISH_NOTE}"); return 0
    if a.cmd == "verify":
        bad = verify(led, a.day, a.out, a.id)
        mf = os.path.join(a.out, "manifest.json")
        gone = three_missing(led, json.load(open(mf))["entries"]) if a.three and os.path.isfile(mf) else []
        if gone and not (a.missing or "").strip():
            bad.append(f"not all three of the day's videos are here: {', '.join(gone)} missing (add it, or --missing \"<why>\" and tell Max)")
        elif gone: print(f"TELL MAX: {', '.join(gone)} not on the page: {a.missing}")
        print("NOT DELIVERED: " + "; ".join(bad) if bad else f"DELIVERED {os.path.join(a.out, 'index.html')}")
        return 1 if bad else 0
    if a.cmd == "check":
        bad = upload_problems(json.load(open(a.package)), a.video, a.hold, led)
        print("REFUSED: " + "; ".join(bad) if bad else "ok"); return 1 if bad else 0
    if a.cmd == "shown":
        ok = mark_shown(led, a.id); save(led) if ok else None; print("marked shown" if ok else "no such id"); return 0 if ok else 1
    if a.cmd == "unseen":
        u = unseen(led, a.minutes)
        print("UNSEEN: " + ", ".join(f"{i} ready {m} min ago" for i, m in u) + ": post the page link to Max now" if u else "none")
        return 1 if u else 0
    e = next((e for e in led["entries"] if e["id"] == a.id), None)
    if not e:
        print("no such staged id"); return 1
    record_upload(led, e["sha256"], a.youtube_id); save(led); print(f"recorded {a.youtube_id}"); return 0


if __name__ == "__main__":
    sys.exit(main())
