#!/usr/bin/env python3
"""Post one approved LITMUS Short to the "Litmus News" Facebook Page as a Reel (Meta Reels Publishing API).

Only after Max made the Short Public on YouTube (Max, 2026-12-04: "these need to cross post when i approve").
Flow (developers.facebook.com/docs/video-api/guides/reels-publishing): POST /{page}/video_reels upload_phase=start,
upload the bytes to rupload.facebook.com, POST /{page}/video_reels upload_phase=finish video_state=PUBLISHED.
Meta caps API Reels at 30 per Page per rolling 24 h.

Usage: crosspost_facebook.py <final.mp4> <caption.txt> [--as reel|video|link] [--file-url URL] [--link URL]
  reel   (default) the Reels API above; Meta allows 3 to 90 s there.
  video  a Page video of any length, fetched by Facebook from --file-url (the run file's public raw GitHub URL):
         POST /{page}/videos file_url + description (Max 2026-12-13 "Cross post always": deep dives run past 90 s).
  link   no file (long form over 50 MB is not committed): POST /{page}/feed message + link (the YouTube URL).
(caption = package.json social_text, checked by social_text.py)
Token: in the "LITMUS Shorts" cloud environment the Page token is a network secret (the proxy adds it), so leave
FB_PAGE_TOKEN unset there; set it locally. FB_PAGE_ID defaults to the Litmus News Page.
Prints one JSON line: {"platform": "facebook", "video_id", "url"}. Stdlib only.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_text import check  # noqa: E402  (Max 2026-12-05: never post a video without words)

GRAPH = "https://graph.facebook.com/v25.0/"
PAGE = os.environ.get("FB_PAGE_ID", "61597014879342")
TOKEN = os.environ.get("FB_PAGE_TOKEN")  # None in the cloud: the proxy supplies it


def die(msg):
    sys.exit(f"crosspost_facebook: {msg}")


def call(url, data=None, headers=None, raw=None):
    hdr = dict(headers or {})
    body = raw if raw is not None else (urllib.parse.urlencode(data).encode() if data is not None else None)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=hdr), timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:  # Graph errors carry no token; report the message only
        die(f"HTTP {e.code} at {url.split('?')[0]}: {e.read()[:300]!r}")


def graph_auth():
    return {"Authorization": "Bearer " + TOKEN} if TOKEN else {}


def opt(args, name):
    if name in args:
        i = args.index(name)
        if i + 1 >= len(args):
            die(f"{name} needs a value")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return None


def main():
    args = sys.argv[1:]
    mode = opt(args, "--as") or "reel"
    file_url, link = opt(args, "--file-url"), opt(args, "--link")
    if len(args) != 2 or mode not in ("reel", "video", "link"):
        die("usage: crosspost_facebook.py <final.mp4> <caption.txt> [--as reel|video|link] [--file-url URL] [--link URL]")
    video, caption = args[0], open(args[1]).read().strip()
    problems = check(caption)
    if problems:
        die("refusing to post without proper words: " + "; ".join(problems))
    if mode == "video":
        if not (file_url or "").startswith("https://"):
            die("--as video needs --file-url https://...")
        r = call(GRAPH + f"{PAGE}/videos", {"file_url": file_url, "description": caption, "published": "true"}, graph_auth())
        vid = r.get("id") or die(f"no id in /videos response: {r}")
        print(json.dumps({"platform": "facebook", "video_id": vid, "as": "video", "url": f"https://www.facebook.com/{PAGE}/videos/{vid}"}))
        return
    if mode == "link":
        if not (link or "").startswith("https://"):
            die("--as link needs --link https://...")
        r = call(GRAPH + f"{PAGE}/feed", {"message": caption, "link": link}, graph_auth())
        pid = r.get("id") or die(f"no id in /feed response: {r}")
        print(json.dumps({"platform": "facebook", "post_id": pid, "as": "link", "url": f"https://www.facebook.com/{pid}"}))
        return
    size = os.path.getsize(video)
    start = call(GRAPH + f"{PAGE}/video_reels", {"upload_phase": "start"}, graph_auth())
    vid = start.get("video_id") or die(f"no video_id in start response: {start}")
    up_hdr = {"offset": "0", "file_size": str(size), "Content-Type": "application/octet-stream"}
    if TOKEN:
        up_hdr["Authorization"] = "OAuth " + TOKEN
    with open(video, "rb") as f:
        up = call(f"https://rupload.facebook.com/video-upload/v25.0/{vid}", headers=up_hdr, raw=f.read())
    if not up.get("success"):
        die(f"upload not confirmed: {up}")
    fin = call(GRAPH + f"{PAGE}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
                                                "description": caption}, graph_auth())
    if not fin.get("success"):
        die(f"finish not confirmed: {fin}")
    print(json.dumps({"platform": "facebook", "video_id": vid, "url": f"https://www.facebook.com/reel/{vid}"}))


if __name__ == "__main__":
    main()
