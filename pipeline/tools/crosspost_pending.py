#!/usr/bin/env python3
"""List LITMUS Shorts that Max has approved and that are not cross-posted yet.

Max, 2026-12-04: "these need to cross post when i approve"; approval = he makes the private upload Public on YouTube.
A video is pending when it is Public, carries the owner-only tag litmus-auto (set by upload_youtube.py, so Shorts made
public by other sessions, which cross-post themselves, are never posted twice), and is not marked done for a platform
in the ledger.

Usage: crosspost_pending.py <ledger.json>     ledger = {"<video_id>": {"<platform>": {"url"|"error": ...}}}
Prints one JSON line: {"pending": [{"video_id", "title", "missing": [platforms]}], "checked": N}. Stdlib only.
Env: as upload_youtube.py (YT_CLIENT_ID, YT_REFRESH_TOKEN; the client secret comes from the cloud proxy or env).
"""
import json, os, sys, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload_youtube import AUTO_TAG, access_token  # noqa: E402

PLATFORMS = ("facebook", "instagram", "x", "tiktok")
API = "https://www.googleapis.com/youtube/v3/"


def get(path, tok, **params):
    url = API + path + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": "Bearer " + tok}), timeout=30) as r:
        return json.load(r)


def main():
    ledger_path = sys.argv[1] if len(sys.argv) > 1 else sys.exit("usage: crosspost_pending.py <ledger.json>")
    ledger = json.load(open(ledger_path)) if os.path.exists(ledger_path) else {}
    tok = access_token()
    uploads = get("channels", tok, part="contentDetails", mine="true")["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"] for i in get("playlistItems", tok, part="contentDetails", playlistId=uploads, maxResults=50)["items"]]
    pending = []
    for v in get("videos", tok, part="snippet,status", id=",".join(ids)).get("items", []) if ids else []:
        if v["status"].get("privacyStatus") != "public" or AUTO_TAG not in (v["snippet"].get("tags") or []):
            continue
        done = ledger.get(v["id"], {})
        missing = [p for p in PLATFORMS if "url" not in done.get(p, {})]
        if missing:
            pending.append({"video_id": v["id"], "title": v["snippet"]["title"], "missing": missing,
                            "published": v["snippet"].get("publishedAt")})
    print(json.dumps({"pending": pending, "checked": len(ids)}))


if __name__ == "__main__":
    main()
