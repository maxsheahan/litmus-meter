#!/usr/bin/env python3
"""Watch one uploaded video's privacy and log the exact moment it changes (read only).

Why (2026-12-13): four hand-approved uploads that went up UNLISTED (jHm231Sp1Dk, PlsUwPk4cLE, 1nDih9RKgCI, p-Lp1FncwrI)
read PUBLIC minutes later. The uploader's insert response said unlisted, none had publishAt, and the cloud token cannot
publish (upload + readonly scopes), so the actor is elsewhere. This watcher pins the flip to a 30-second window, which
names the actor (a scheduled run, a Mac session, Studio). It never changes anything: videos.list only.

Usage: watch_privacy.py <video_id> [--minutes 15] [--every 30] [--out privacy-watch.json]
Env: as upload_youtube.py (YT_CLIENT_ID, YT_REFRESH_TOKEN; YT_CLIENT_SECRET outside the cloud).
Run it right after every upload, in the background:
  nohup python3 $X/watch_privacy.py <id> --out privacy-watch.json > /dev/null 2>&1 &
Writes {"video_id", "started", "ended", "reads": [{"at", "privacy", "publishAt"}...], "changes": [{"at", "from", "to",
"since_last_read_s"}...]} after every read, and prints one JSON line per change. Stdlib only.
"""
import argparse, datetime, json, os, sys, time, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_status(vid, tok):
    u = f"https://www.googleapis.com/youtube/v3/videos?part=status&id={vid}"
    with urllib.request.urlopen(urllib.request.Request(u, headers={"Authorization": f"Bearer {tok}"}), timeout=30) as r:
        items = json.load(r).get("items", [])
    if not items:
        return None, None
    s = items[0]["status"]
    return s.get("privacyStatus"), s.get("publishAt")


def changes(reads):
    """The privacy transitions in a list of reads, each with how long after the previous read it was seen."""
    out = []
    for a, b in zip(reads, reads[1:]):
        if a["privacy"] != b["privacy"]:
            ta = datetime.datetime.strptime(a["at"], "%Y-%m-%dT%H:%M:%SZ")
            tb = datetime.datetime.strptime(b["at"], "%Y-%m-%dT%H:%M:%SZ")
            out.append(dict(at=b["at"], **{"from": a["privacy"]}, to=b["privacy"], since_last_read_s=int((tb - ta).total_seconds())))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("video_id")
    ap.add_argument("--minutes", type=float, default=15)
    ap.add_argument("--every", type=float, default=30)
    ap.add_argument("--out", default="privacy-watch.json")
    a = ap.parse_args(argv)
    from upload_youtube import access_token
    rec = dict(video_id=a.video_id, started=now(), ended=None, reads=[], changes=[])
    end = time.time() + a.minutes * 60
    tok, tok_t = access_token(), time.time()
    while True:
        if time.time() - tok_t > 45 * 60:
            tok, tok_t = access_token(), time.time()
        try:
            p, pa = read_status(a.video_id, tok)
            rec["reads"].append(dict(at=now(), privacy=p, publishAt=pa))
        except Exception as e:  # a failed read is logged, never silent
            rec["reads"].append(dict(at=now(), privacy="read failed", publishAt=None, error=str(e)[:200]))
        new = changes(rec["reads"])
        for c in new[len(rec["changes"]):]:
            print(json.dumps(dict(video_id=a.video_id, **c)), flush=True)
        rec["changes"] = new
        json.dump(rec, open(a.out, "w"), indent=1)
        if time.time() + a.every > end:
            break
        time.sleep(a.every)
    rec["ended"] = now()
    json.dump(rec, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
