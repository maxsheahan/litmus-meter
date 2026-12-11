#!/usr/bin/env python3
"""The cloud cross-post watcher: post every approved LITMUS Short to Facebook and X that is not posted there yet.

Max, 2026-12-04: cross-post "when i approve" (approval = the Short is Public on YouTube); 2026-12-09: the 6 PM public
switch counts as approval; 2026-12-10: "Everything needs to be able to run on the cloud." This replaces the Chrome
routine for Facebook and X. TikTok stays by hand until TikTok audits the API app (unaudited apps can only post
private); Instagram has no account yet.

Steps: crosspost_pending.py lists Public litmus-auto Shorts missing a platform in the ledger; find_shorts.py maps each
video id to its producer branch and run folder; the run folder's final.mp4 and package.json social_text are fetched
over git; crosspost_facebook.py and crosspost_x.py post them; each result (url or error) goes into the ledger.
A platform whose credentials are missing is reported as "not set up" and left pending, never marked done.

Usage: crosspost_due.py <ledger.json> [--days 2] [--dry-run]
Prints one JSON line: {"posted": [...], "skipped": [...], "errors": [...]}; exit 1 if any post failed.
Env: as crosspost_pending.py (YouTube), crosspost_facebook.py (FB_PAGE_TOKEN or the proxy) and crosspost_x.py (X_*).
"""
import datetime, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/maxsheahan/litmus-meter.git"
CLOUD_PLATFORMS = ("facebook", "x")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def pacific_dates(days, now=None):
    from zoneinfo import ZoneInfo
    today = (now or datetime.datetime.now(ZoneInfo("America/Los_Angeles"))).date()
    return [(today - datetime.timedelta(days=i)).isoformat() for i in range(days)]


def facebook_ready(env):
    # In the LITMUS Shorts environment the Page token is a network secret the proxy adds; FB_CROSSPOST=1 says it is set up.
    return bool(env.get("FB_PAGE_TOKEN") or env.get("FB_CROSSPOST") == "1")


def x_ready(env):
    return all(env.get(k) for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET"))


def plan(pending, runs_by_id, env):
    """What to post: [(video_id, platform, run)] and what to skip with a reason."""
    todo, skipped = [], []
    ready = {"facebook": facebook_ready(env), "x": x_ready(env)}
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


def fetch_run(branch, folder, dest):
    run(["git", "init", "-q", dest], check=True)
    run(["git", "fetch", "-q", "--depth", "1", REPO, branch], cwd=dest, check=True)
    out = {}
    for name in ("final.mp4", "package.json"):
        path = os.path.join(dest, name)
        with open(path, "wb") as f:
            f.write(subprocess.run(["git", "show", f"FETCH_HEAD:{folder}/{name}"], cwd=dest, capture_output=True, check=True).stdout)
        out[name] = path
    caption = os.path.join(dest, "caption.txt")
    with open(caption, "w") as f:
        f.write(json.load(open(out["package.json"])).get("social_text", ""))
    out["caption"] = caption
    return out


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    days = 2
    if "--days" in args:
        i = args.index("--days")
        days = int(args[i + 1])
        del args[i:i + 2]
    if len(args) != 1:
        sys.exit("usage: crosspost_due.py <ledger.json> [--days 2] [--dry-run]")
    ledger_path = args[0]
    ledger = json.load(open(ledger_path)) if os.path.exists(ledger_path) else {}

    pend = run([sys.executable, os.path.join(HERE, "crosspost_pending.py"), ledger_path])
    if pend.returncode != 0:
        sys.exit(f"crosspost_due: crosspost_pending.py failed: {pend.stderr.strip()[-300:]}")
    pending = json.loads(pend.stdout)["pending"]

    runs_by_id = {}
    for date in pacific_dates(days):
        fs = run([sys.executable, os.path.join(HERE, "find_shorts.py"), "--date", date])
        if fs.returncode == 0:
            for e in json.loads(fs.stdout)["shorts"]:
                if e.get("id") and e.get("folder"):
                    runs_by_id.setdefault(e["id"], {"branch": e["branch"], "folder": e["folder"]})

    todo, skipped = plan(pending, runs_by_id, os.environ)
    posted, errors = [], []
    for vid, platform, info in todo:
        with tempfile.TemporaryDirectory() as d:
            try:
                files = fetch_run(info["branch"], info["folder"], d)
            except subprocess.CalledProcessError as e:
                errors.append({"video_id": vid, "platform": platform, "error": f"fetch failed: {e}"})
                continue
            if os.path.getsize(files["final.mp4"]) >= 50 * 1024 * 1024:
                skipped.append({"video_id": vid, "platform": platform, "why": "final.mp4 is 50 MB or more"})
                continue
            script = os.path.join(HERE, f"crosspost_{platform}.py")
            cmd = [sys.executable, script, files["final.mp4"], files["caption"]]
            if dry:
                if platform != "x":
                    skipped.append({"video_id": vid, "platform": platform, "why": "dry run"})
                    continue
                cmd.append("--dry-run")
            r = run(cmd)
            if r.returncode == 0:
                result = json.loads(r.stdout.strip().splitlines()[-1])
                posted.append({"video_id": vid, **result})
                if not dry:
                    ledger.setdefault(vid, {})[platform] = {"url": result.get("url"), "at": datetime.datetime.utcnow().isoformat() + "Z"}
            else:
                err = (r.stderr or r.stdout).strip()[-300:]
                errors.append({"video_id": vid, "platform": platform, "error": err})
                ledger.setdefault(vid, {})[platform] = {"error": err}  # an error is not "url": it stays pending
    if not dry:
        with open(ledger_path, "w") as f:
            json.dump(ledger, f, indent=1, sort_keys=True)
    print(json.dumps({"posted": posted, "skipped": skipped, "errors": errors}))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
