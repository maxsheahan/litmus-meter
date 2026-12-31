#!/usr/bin/env python3
"""The cloud cross-post watcher: post every approved LITMUS video to Facebook and X that is not posted there yet.

Max, 2026-12-04: cross-post "when i approve" (approval = the video is Public on YouTube); 2026-12-09: the 6 PM public
switch counts as approval; 2026-12-10: "Everything needs to be able to run on the cloud."; 2026-12-13: "Cross post
always" (every video: daily Shorts, deep dives, countdowns and other compilations, long form). TikTok stays by hand
until TikTok audits the API app (unaudited apps can only post private); Instagram has no account yet.

Steps: crosspost_pending.py lists Public litmus-auto videos missing a platform in the ledger; find_runs.py maps each id
to its run folder (CROSSPOST.json from crosspost_record.py, or an older producer run's SHORT.txt / upload.json); the
run's video and package.json social_text are fetched over git; each platform posts by its route:
  Facebook: a Reel up to 90 s (API limit), a Page video beyond that (Facebook fetches the public raw file), or a link
            post (the YouTube URL) when the file is not in git (50 MB or more).
  X:        the video up to 2:20 (Max's cap), else a link post with the YouTube URL.
Each result (url or error) goes into the ledger.

LOUD, never silent (Max 2026-12-13): missing keys for a waiting video, a waiting video with no run folder, and any post
error each print an ALERT line and make the exit status 1. Videos uploaded more than --days ago are not considered.

Usage: crosspost_due.py <ledger.json> [--days 2] [--ids ID,ID] [--dry-run]
  --ids limits the run to those videos (the Deep Dive run posts its own upload and nothing else, 2026-12-29).
Prints one JSON line: {"posted": [...], "skipped": [...], "errors": [...], "alerts": [...]}.
Env: as crosspost_pending.py (YouTube), crosspost_facebook.py (FB_PAGE_TOKEN or the proxy); X needs only gh (x_dispatch.py).
"""
import datetime, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/maxsheahan/litmus-meter.git"
CLOUD_PLATFORMS = ("facebook", "x")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


# Max, 2026-12-30: "cross-post all my videos" (10:19 AM PT), then, asked about 13 older public ones, "None, just new ones" (10:35 AM).
# Nothing published before that day is ever posted late, whatever --days or --ids say.
NEW_FROM = datetime.datetime(2026, 12, 30, 8, tzinfo=datetime.timezone.utc)  # midnight Pacific


def recent(pending, days, now=None):
    """Only videos uploaded within the last `days` days (publishedAt, UTC), and never one from before NEW_FROM."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cut = max(now - datetime.timedelta(days=days), NEW_FROM)
    out = []
    for p in pending:
        try:
            when = datetime.datetime.fromisoformat((p.get("published") or "").replace("Z", "+00:00"))
        except ValueError:
            when = None
        if when is None or when >= cut:
            out.append(p)
    return out


def facebook_ready(env):
    # In the LITMUS Shorts environment the Page token is a network secret the proxy adds; FB_CROSSPOST=1 says it is set up.
    return bool(env.get("FB_PAGE_TOKEN") or env.get("FB_CROSSPOST") == "1")


def plan(pending, runs_by_id, env):
    """What to post: [(video_id, platform, run)] and what to skip with a reason."""
    todo, skipped = [], []
    ready = {"facebook": facebook_ready(env), "x": True}  # X's keys live in GitHub; x_dispatch.py answers "not set up" (exit 3) without them
    for p in pending:
        run_info = runs_by_id.get(p["video_id"])
        for platform in p["missing"]:
            if platform not in CLOUD_PLATFORMS:
                skipped.append({"video_id": p["video_id"], "platform": platform, "why": "by hand (no cloud route yet)"})
            elif not ready[platform]:
                skipped.append({"video_id": p["video_id"], "platform": platform, "why": "not set up (no credentials)"})
            elif not run_info:
                skipped.append({"video_id": p["video_id"], "platform": platform, "why": "no run folder found for this id"})
            else:
                todo.append((p["video_id"], platform, run_info))
    return todo, skipped


def alerts(skipped, errors):
    """The lines a person must see: waiting videos the cloud cannot post, and failed posts. By-hand platforms are not alerts."""
    out = []
    for platform in CLOUD_PLATFORMS:
        ids = sorted({s["video_id"] for s in skipped if s["platform"] == platform and s["why"].startswith("not set up")})
        if ids:
            out.append(f"ALERT: {platform} keys missing; {len(ids)} public video(s) waiting: {', '.join(ids)}")
    lost = sorted({s["video_id"] for s in skipped if s["why"].startswith("no run folder")})
    if lost:
        out.append(f"ALERT: no run folder (CROSSPOST.json) for {', '.join(lost)}; the recipe skipped crosspost_record.py")
    for e in errors:
        out.append(f"ALERT: {e['platform']} post failed for {e['video_id']}: {e['error'][:200]}")
    return out


def raw_url(branch, folder, name):
    return f"https://raw.githubusercontent.com/maxsheahan/litmus-meter/{branch}/{folder}/{name}"


def fetch_run(info, dest):
    """package.json (always) and the video (when the record names one), fetched over git without other blobs."""
    run(["git", "init", "-q", dest], check=True)
    run(["git", "fetch", "-q", "--filter=blob:none", "--depth", "1", REPO, info["branch"]], cwd=dest, check=True)

    def show(path):
        return subprocess.run(["git", "-c", f"remote.origin.url={REPO}", "-c", "remote.origin.promisor=true",
                               "-c", "remote.origin.partialclonefilter=blob:none", "show", f"FETCH_HEAD:{path}"],
                              cwd=dest, capture_output=True, check=True).stdout
    out = {"video": None}
    pkg = os.path.join(dest, "package.json")
    with open(pkg, "wb") as f:
        f.write(show(f"{info['folder']}/package.json"))
    if info.get("video"):
        out["video"] = os.path.join(dest, info["video"])
        with open(out["video"], "wb") as f:
            f.write(show(f"{info['folder']}/{info['video']}"))
    caption = os.path.join(dest, "caption.txt")
    with open(caption, "w") as f:
        f.write(json.load(open(pkg)).get("social_text", ""))
    out["caption"] = caption
    return out


def platform_cmd(platform, vid, info, files, seconds):
    """The poster command for one platform, by route (see the module doc)."""
    from crosspost_record import routes
    route = routes(info.get("kind", "short"), seconds, bool(files["video"]))[platform]
    yt = f"https://youtu.be/{vid}"
    video = files["video"] or files["caption"]  # link posts upload nothing; the positional path is unused
    if platform == "x":  # posted from litmus-private's x-post.yml, which holds the sign-in
        cmd = [sys.executable, os.path.join(HERE, "x_dispatch.py"), vid, info["branch"], info["folder"]]
        return route, cmd + (["--link"] if route == "link" or info.get("video") != "final.mp4" else [])
    script = os.path.join(HERE, f"crosspost_{platform}.py")
    cmd = [sys.executable, script, video, files["caption"]]
    if platform == "facebook":
        cmd += ["--as", route]
        if route == "video":
            cmd += ["--file-url", raw_url(info["branch"], info["folder"], info["video"])]
        elif route == "link":
            cmd += ["--link", yt]
    return route, cmd


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    days = 2
    if "--days" in args:
        i = args.index("--days")
        days = int(args[i + 1])
        del args[i:i + 2]
    only = None
    if "--ids" in args:
        i = args.index("--ids")
        only = set(filter(None, args[i + 1].split(",")))
        del args[i:i + 2]
    if len(args) != 1:
        sys.exit("usage: crosspost_due.py <ledger.json> [--days 2] [--ids ID,ID] [--dry-run]")
    ledger_path = args[0]
    ledger = json.load(open(ledger_path)) if os.path.exists(ledger_path) else {}

    pend = run([sys.executable, os.path.join(HERE, "crosspost_pending.py"), ledger_path])
    if pend.returncode != 0:
        sys.exit(f"crosspost_due: crosspost_pending.py failed: {pend.stderr.strip()[-300:]}")
    pending = recent(json.loads(pend.stdout)["pending"], days)
    if only is not None:
        pending = [p for p in pending if p["video_id"] in only]

    runs_by_id = {}
    if pending:
        fr = run([sys.executable, os.path.join(HERE, "find_runs.py"), "--days", str(days + 1)])
        if fr.returncode != 0:
            sys.exit(f"crosspost_due: find_runs.py failed: {fr.stderr.strip()[-300:]}")
        runs_by_id = json.loads(fr.stdout)["runs"]

    todo, skipped = plan(pending, runs_by_id, os.environ)
    posted, errors = [], []
    for vid, platform, info in todo:
        with tempfile.TemporaryDirectory() as d:
            try:
                files = fetch_run(info, d)
            except subprocess.CalledProcessError as e:
                errors.append({"video_id": vid, "platform": platform, "error": f"fetch failed: {e}"})
                continue
            seconds = info.get("seconds")
            if seconds is None and files["video"]:
                from crosspost_record import seconds_of
                seconds = seconds_of(files["video"])
            route, cmd = platform_cmd(platform, vid, info, files, seconds)
            if dry:
                skipped.append({"video_id": vid, "platform": platform, "why": f"dry run (route {route})"})
                continue
            r = run(cmd)
            if platform == "x" and r.returncode == 3:
                skipped.append({"video_id": vid, "platform": platform, "why": "not set up (no credentials)"})
                continue
            if r.returncode == 0:
                result = json.loads(r.stdout.strip().splitlines()[-1])
                posted.append({"video_id": vid, "route": route, **result})
                if not dry:
                    ledger.setdefault(vid, {})[platform] = {"url": result.get("url"), "route": route,
                                                             "at": datetime.datetime.utcnow().isoformat() + "Z"}
            else:
                err = (r.stderr or r.stdout).strip()[-300:]
                errors.append({"video_id": vid, "platform": platform, "error": err})
                ledger.setdefault(vid, {})[platform] = {"error": err}  # an error is not "url": it stays pending
    if not dry:
        with open(ledger_path, "w") as f:
            json.dump(ledger, f, indent=1, sort_keys=True)
    loud = alerts(skipped, errors)
    for line in loud:
        print(line, file=sys.stderr)
    print(json.dumps({"posted": posted, "skipped": skipped, "errors": errors, "alerts": loud}))
    sys.exit(1 if loud else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
