#!/usr/bin/env python3
"""Make today's scheduled LITMUS Shorts public at 6 PM Pacific.

Max, 2026-12-09 (answer "B. Switch short to public at 6pm pacific"): the scheduled daily Shorts upload UNLISTED in the
morning so the paper's story page can play them, and go public at 6 PM Pacific the same day. Max ruled the same day
that going public at 6 PM also counts as his cross-post approval, so crosspost_pending.py picks them up afterwards.

A video is due only when ALL of these hold, read from YouTube itself:
  - it is on the LITMUS channel's uploads and carries the owner-only tag litmus-auto (set by upload_youtube.py);
  - it is UNLISTED now (a private video is waiting for Max's own review and is never touched);
  - YouTube's publishedAt (the upload time) falls on today's Pacific date;
  - it does NOT carry litmus-hold (upload_youtube.py with LITMUS_UPLOAD_HOLD=1), unless this run names its id in
    --ids. 2026-12-13: a hand-approved countdown uploaded unlisted went public by itself with the day's sweep.
Nothing else is changed: the script sets privacyStatus to public and keeps the other status fields as they were.

Usage: publish_due.py [--dry-run] [--date YYYY-MM-DD] [--ids ID,ID]     (default date: today, Pacific)
  --ids limits the run to those videos; each must still pass every test above. Max, 2026-12-09: the Short placed in
  the paper goes public at 9 AM Pacific with the paper ("Paper goes live at 9 a.m. too"); the 9 AM task passes its id.
  The day's other Shorts go public at 6 PM (no --ids).
Env: as upload_youtube.py (YT_CLIENT_ID, YT_REFRESH_TOKEN; the client secret comes from the cloud proxy or env).
Prints one JSON line: {"date", "due": [ids], "published": [ids], "failed": [{"id", "error"}], "dry_run"}. Stdlib only.
"""
import datetime as dt
import json, os, sys, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload_youtube import AUTO_TAG, HOLD_TAG, access_token  # noqa: E402

API = "https://www.googleapis.com/youtube/v3/"
PACIFIC = ZoneInfo("America/Los_Angeles")
KEEP_STATUS = ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")


def pacific_date(published_at):
    """YouTube's RFC 3339 publishedAt (UTC, 'Z') to its Pacific calendar date, YYYY-MM-DD."""
    t = dt.datetime.fromisoformat(published_at.replace("Z", "+00:00"))
    return t.astimezone(PACIFIC).date().isoformat()


def due_ids(videos, date, only=None):
    """The ids among YouTube video resources that are due on `date` (see the module docstring), limited to `only`."""
    out = []
    for v in videos:
        if only is not None and v["id"] not in only:
            continue
        snip, status = v.get("snippet") or {}, v.get("status") or {}
        tags = snip.get("tags") or []
        if AUTO_TAG not in tags:
            continue
        if HOLD_TAG in tags and (only is None or v["id"] not in only):
            continue
        if status.get("privacyStatus") != "unlisted":
            continue
        if not snip.get("publishedAt") or pacific_date(snip["publishedAt"]) != date:
            continue
        out.append(v["id"])
    return out


def public_status(status):
    """The status body for videos.update: public, every other writable field kept as it was."""
    body = {k: status[k] for k in KEEP_STATUS if k in status}
    body.setdefault("selfDeclaredMadeForKids", False)
    body["privacyStatus"] = "public"
    return body


def call(method, path, tok, body=None, **params):
    url = API + path + "?" + urllib.parse.urlencode(params)
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Authorization": "Bearer " + tok}
    if data is not None:
        headers["Content-Type"] = "application/json; charset=UTF-8"
    with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=headers), timeout=60) as r:
        return json.load(r)


def main(argv):
    dry = "--dry-run" in argv
    date = argv[argv.index("--date") + 1] if "--date" in argv else dt.datetime.now(PACIFIC).date().isoformat()
    only = set(filter(None, argv[argv.index("--ids") + 1].split(","))) if "--ids" in argv else None
    tok = access_token()
    uploads = call("GET", "channels", tok, part="contentDetails", mine="true")["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"] for i in call("GET", "playlistItems", tok, part="contentDetails", playlistId=uploads, maxResults=50)["items"]]
    videos = call("GET", "videos", tok, part="snippet,status", id=",".join(ids)).get("items", []) if ids else []
    by_id = {v["id"]: v for v in videos}
    due = due_ids(videos, date, only)
    published, failed = [], []
    for vid in [] if dry else due:
        try:
            res = call("PUT", "videos", tok, body={"id": vid, "status": public_status(by_id[vid]["status"])}, part="status")
            if res.get("status", {}).get("privacyStatus") == "public":
                published.append(vid)
            else:
                failed.append({"id": vid, "error": f"came back {res.get('status', {}).get('privacyStatus')!r}"})
        except urllib.error.HTTPError as e:
            failed.append({"id": vid, "error": f"HTTP {e.code} {e.read()[:200]!r}"})
    print(json.dumps(dict(date=date, due=due, published=published, failed=failed, dry_run=dry)))
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
