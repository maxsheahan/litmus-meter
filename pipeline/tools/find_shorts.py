#!/usr/bin/env python3
"""List the day's Shorts from the producer branches, over plain git.

Why: scheduled cloud sessions that do not have litmus-meter attached get
403 from the GitHub issues API ("access to this repository is not enabled
for this session"), but a public git fetch works everywhere. So each
Producer run commits `SHORT.txt` in its run folder (producer.md step 13)
and readers (the paper, the 09:05 publish task, the watchdog) use this.

  python3 find_shorts.py --date 2026-12-10            # JSON list
  python3 find_shorts.py --date 2026-12-10 --slot paper

Each entry: branch, folder, slot, status, id, privacy, seconds, title,
about, line. A branch whose run folder has no SHORT.txt is listed with
status "no SHORT.txt" (and the id from upload.json if there is one), so a
run that died before its report still shows up.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

REPO = "https://github.com/maxsheahan/litmus-meter.git"
LINE_RE = re.compile(
    r'^LITMUS-SHORT (?P<id>[A-Za-z0-9_-]{11}) (?P<privacy>private|unlisted|public) '
    r'(?P<seconds>\d+) "(?P<title>[^"]*)" about: (?P<about>.*)$')


def parse_short(text):
    """Parse a SHORT.txt body into a dict (slot, status, line fields)."""
    out = {"slot": None, "status": None, "id": None, "privacy": None,
           "seconds": None, "title": None, "about": None, "line": None}
    for raw in text.splitlines():
        s = raw.strip()
        if s.startswith("slot:"):
            out["slot"] = s[5:].strip()
        elif s.startswith("status:"):
            out["status"] = s[7:].strip()
        elif s.startswith("LITMUS-SHORT "):
            m = LINE_RE.match(s)
            out["line"] = s
            if m:
                out.update(id=m["id"], privacy=m["privacy"],
                           seconds=int(m["seconds"]), title=m["title"],
                           about=m["about"])
            else:
                out["status"] = "bad LITMUS-SHORT line"
    if out["status"] is None:
        out["status"] = "uploaded" if out["id"] else "no LITMUS-SHORT line"
    return out


def branches_for(date8, ls_remote_text):
    """Producer branches for a yyyymmdd date from `git ls-remote` output."""
    out = []
    for row in ls_remote_text.splitlines():
        parts = row.split()
        if len(parts) == 2 and parts[1].startswith("refs/heads/claude/producer-") \
                and parts[1].endswith("-" + date8):
            out.append(parts[1][len("refs/heads/"):])
    return sorted(out)


def git(args, cwd):
    return subprocess.run(["git"] + args, cwd=cwd, check=True,
                          capture_output=True, text=True).stdout


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True, help="Pacific date YYYY-MM-DD")
    ap.add_argument("--slot", help="only this slot (paper, slot 2, trending, manual)")
    ap.add_argument("--repo", default=REPO)
    a = ap.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        sys.exit("find_shorts: --date must be YYYY-MM-DD")
    date8 = a.date.replace("-", "")
    found = []
    with tempfile.TemporaryDirectory() as d:
        git(["init", "-q", "--bare"], d)
        listing = git(["ls-remote", a.repo, "refs/heads/claude/producer-*"], d)
        for br in branches_for(date8, listing):
            git(["fetch", "-q", "--depth", "1", a.repo, br], d)
            files = git(["ls-tree", "-r", "--name-only", "FETCH_HEAD"], d).splitlines()
            folders = sorted({os.path.dirname(f) for f in files
                              if re.fullmatch(r"pipeline/runs/[^/]+-" + date8 + r"/[^/]+", f)})
            for folder in folders or [None]:
                entry = {"branch": br, "folder": folder}
                if folder and folder + "/SHORT.txt" in files:
                    entry.update(parse_short(git(["show", "FETCH_HEAD:" + folder + "/SHORT.txt"], d)))
                else:
                    entry.update(parse_short(""))
                    entry["status"] = "no SHORT.txt"
                    if folder and folder + "/upload.json" in files:
                        try:
                            up = json.loads(git(["show", "FETCH_HEAD:" + folder + "/upload.json"], d).splitlines()[-1])
                            entry["id"] = up.get("id") or up.get("video_id")
                            entry["privacy"] = up.get("privacy")
                        except (ValueError, IndexError):
                            pass
                found.append(entry)
    if a.slot:
        found = [e for e in found if e["slot"] == a.slot]
    print(json.dumps({"date": a.date, "shorts": found}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
