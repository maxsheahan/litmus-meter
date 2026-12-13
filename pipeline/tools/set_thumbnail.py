#!/usr/bin/env python3
"""Set the custom thumbnail of one LITMUS Short that is already on YouTube (YouTube Data API v3 thumbnails.set).

For Shorts uploaded before the faces-and-names thumbnail existed (Max 2026-12-11). It changes a live video, so run it
only on Max's word for that video. New Shorts get their thumbnail at upload (upload_youtube.py's third argument).
Usage: set_thumbnail.py <video_id> <thumb.jpg|png>
Env: as upload_youtube.py (YT_CLIENT_ID, YT_REFRESH_TOKEN; YT_CLIENT_SECRET outside the cloud).
Prints one JSON line {"video_id", "thumbnail": "set" | "failed HTTP <code>: <reason>"}; exit 1 on failure. Stdlib only.
"""
import json, os, re, sys, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload_youtube import access_token  # noqa: E402

MAX_BYTES = 2 * 1024 * 1024  # YouTube's custom thumbnail limit


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    vid, path = sys.argv[1], sys.argv[2]
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
        sys.exit(f"set_thumbnail: {vid!r} is not a YouTube video id")
    from thumb_gate import check_thumb  # Max 2026-12-13: only a thumbnail thumb_card.mjs drew, in a current layout
    bad = check_thumb(path)
    if bad:
        sys.exit("set_thumbnail: thumbnail refused: " + "; ".join(bad))
    data = open(path, "rb").read()
    if len(data) > MAX_BYTES:
        sys.exit(f"set_thumbnail: {path} is {len(data)} bytes; YouTube takes at most 2 MB")
    ctype = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    req = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", data=data,
                                 method="POST", headers={"Authorization": f"Bearer {access_token()}", "Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=120):
            state, code = "set", 0
    except urllib.error.HTTPError as e:
        state, code = f"failed HTTP {e.code}: {e.read()[:200].decode('utf8', 'replace')}", 1
    print(json.dumps(dict(video_id=vid, thumbnail=state)))
    sys.exit(code)


if __name__ == "__main__":
    main()
