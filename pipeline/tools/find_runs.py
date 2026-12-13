#!/usr/bin/env python3
"""Find the run folder of every LITMUS video that can be cross-posted, over plain git.

Max, 2026-12-13: "Cross post always" (every video: daily Shorts, deep dives, countdowns, long form). find_shorts.py
only sees claude/producer-* branches with SHORT.txt, so deep dives built on main, countdowns and long form were
never found by the cross-post watcher. Every recipe now writes CROSSPOST.json in its run folder
(crosspost_record.py); this reads those on main and on every claude/* branch whose name ends in one of the dates,
plus the older producer runs (SHORT.txt / upload.json) so nothing found before is lost.

Blobs are fetched lazily (partial fetch, blob:none): only the small record files are read, never the videos.

  python3 find_runs.py --days 2            # JSON {"runs": {"<video_id>": {...}}}
Each run: branch, folder, video (file name in the folder, or null), kind (short|long), seconds (or null), source.
"""
import argparse, datetime, json, os, re, subprocess, sys, tempfile

REPO = "https://github.com/maxsheahan/litmus-meter.git"
ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
LINE_RE = re.compile(r"^LITMUS-SHORT (?P<id>[A-Za-z0-9_-]{11}) \S+ (?P<seconds>\d+) ")


def pacific_dates(days, now=None):
    from zoneinfo import ZoneInfo
    today = (now or datetime.datetime.now(ZoneInfo("America/Los_Angeles"))).date()
    return [(today - datetime.timedelta(days=i)).strftime("%Y%m%d") for i in range(days)]


def branches_for(dates8, ls_remote_text):
    """main plus every claude/* branch whose name ends in -<yyyymmdd> for one of the dates."""
    out = []
    for row in ls_remote_text.splitlines():
        parts = row.split()
        if len(parts) != 2 or not parts[1].startswith("refs/heads/"):
            continue
        name = parts[1][len("refs/heads/"):]
        if name == "main" or (name.startswith("claude/") and any(name.endswith("-" + d) for d in dates8)):
            out.append(name)
    return sorted(set(out), key=lambda b: (b != "main", b))


def runs_from_tree(files, show):
    """Map video id -> run info from one branch's file list. `show(path)` returns a file's text."""
    found = {}
    names = set(files)
    for path in files:
        if os.path.basename(path) != "CROSSPOST.json":
            continue
        folder = os.path.dirname(path)
        try:
            rec = json.loads(show(path))
        except ValueError:
            continue
        vid = rec.get("video_id", "")
        if not ID_RE.match(vid):
            continue
        video = rec.get("video")
        found[vid] = {"folder": folder, "video": video if video and f"{folder}/{video}" in names else None,
                      "kind": rec.get("kind", "short"), "seconds": rec.get("seconds"), "source": "CROSSPOST.json"}
    for path in files:  # older producer runs: SHORT.txt, else upload.json
        base, folder = os.path.basename(path), os.path.dirname(path)
        if base not in ("SHORT.txt", "upload.json") or not folder.startswith("pipeline/runs/"):
            continue
        vid, seconds = None, None
        try:
            if base == "SHORT.txt":
                for line in show(path).splitlines():
                    m = LINE_RE.match(line.strip())
                    if m:
                        vid, seconds = m["id"], int(m["seconds"])
            else:
                up = json.loads(show(path).strip().splitlines()[-1])
                vid = up.get("id") or up.get("video_id")
        except (ValueError, IndexError):
            continue
        if vid and ID_RE.match(vid) and vid not in found:
            video = "final.mp4" if f"{folder}/final.mp4" in names else None
            found[vid] = {"folder": folder, "video": video, "kind": "short", "seconds": seconds, "source": base}
    return found


def git(args, cwd):
    return subprocess.run(["git"] + args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def find(days, repo=REPO):
    runs = {}
    with tempfile.TemporaryDirectory() as d:
        git(["init", "-q"], d)
        git(["remote", "add", "origin", repo], d)
        git(["config", "remote.origin.promisor", "true"], d)
        git(["config", "remote.origin.partialclonefilter", "blob:none"], d)
        for br in branches_for(pacific_dates(days), git(["ls-remote", "--heads", repo], d)):
            try:
                git(["fetch", "-q", "--filter=blob:none", "--depth", "1", "origin", br], d)
            except subprocess.CalledProcessError:
                continue
            files = git(["ls-tree", "-r", "--name-only", "FETCH_HEAD"], d).splitlines()
            head = git(["rev-parse", "FETCH_HEAD"], d).strip()
            for vid, info in runs_from_tree(files, lambda p: git(["show", f"{head}:{p}"], d)).items():
                # main is listed first; a branch only adds ids main does not already have
                runs.setdefault(vid, {"branch": br, **info})
    return runs


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=2)
    ap.add_argument("--repo", default=REPO)
    a = ap.parse_args(argv)
    print(json.dumps({"runs": find(a.days, a.repo)}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
