#!/usr/bin/env python3
"""Post one approved LITMUS Short to @litmusnewshq on TikTok (Content Posting API, direct post).

Only after the Short is public on YouTube. Posts the video with the social_text caption.
TikTok direct post: POST /v2/post/publish/inbox/video/init → upload bytes → auto-publish.

Usage: crosspost_tiktok.py <final.mp4> <caption.txt>
Auth: OAuth 2.0 access token (refreshed from client credentials):
  TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_ACCESS_TOKEN
  (or TIKTOK_REFRESH_TOKEN to refresh automatically)
AI label: ON for narrated Shorts (Max, 2026-12-04). Pass --no-ai-label to skip.
Prints one JSON line: {"platform": "tiktok", "publish_id", "status"}. Stdlib only.
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_text import check  # noqa: E402

API_BASE = "https://open.tiktokapis.com/v2"

CLIENT_KEY = os.environ.get("TIKTOK_CLIENT_KEY", "")
CLIENT_SECRET = os.environ.get("TIKTOK_CLIENT_SECRET", "")
ACCESS_TOKEN = os.environ.get("TIKTOK_ACCESS_TOKEN", "")
REFRESH_TOKEN = os.environ.get("TIKTOK_REFRESH_TOKEN", "")


def die(msg):
    sys.exit(f"crosspost_tiktok: {msg}")


def _post(url, payload, token=None, raw=None, method="POST"):
    headers = {"Content-Type": "application/json; charset=UTF-8"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = raw if raw is not None else json.dumps(payload).encode()
    if raw is not None:
        headers["Content-Type"] = "video/mp4"
        headers["Content-Range"] = headers.pop("Content-Range", "")
    try:
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=300) as r:
            ct = r.headers.get("Content-Type", "")
            if "json" in ct:
                return json.load(r)
            return {"status": r.status}
    except urllib.error.HTTPError as e:
        die(f"HTTP {e.code} at {url.split('?')[0]}: {e.read()[:500]!r}")


def refresh_token():
    global ACCESS_TOKEN
    if not REFRESH_TOKEN or not CLIENT_KEY or not CLIENT_SECRET:
        return
    resp = _post("https://open.tiktokapis.com/v2/oauth/token/", {
        "client_key": CLIENT_KEY,
        "client_secret": CLIENT_SECRET,
        "grant_type": "refresh_token",
        "refresh_token": REFRESH_TOKEN,
    })
    ACCESS_TOKEN = resp.get("access_token") or die(f"token refresh failed: {resp}")
    print(f"  token refreshed, expires_in={resp.get('expires_in')}", file=sys.stderr)


def upload_video(path, caption, ai_label=True):
    size = os.path.getsize(path)

    post_info = {
        "title": caption[:150],
        "privacy_level": "PUBLIC_TO_EVERYONE",
        "disable_duet": False,
        "disable_comment": False,
        "disable_stitch": False,
        "video_cover_timestamp_ms": 1000,
    }
    if ai_label:
        post_info["is_ai_generated"] = True

    source_info = {
        "source": "FILE_UPLOAD",
        "video_size": size,
        "chunk_size": size,
        "total_chunk_count": 1,
    }

    init = _post(f"{API_BASE}/post/publish/inbox/video/init/", {
        "post_info": post_info,
        "source_info": source_info,
    }, ACCESS_TOKEN)

    data = init.get("data", {})
    publish_id = data.get("publish_id") or die(f"no publish_id in init: {init}")
    upload_url = data.get("upload_url") or die(f"no upload_url in init: {init}")
    print(f"  INIT ok, publish_id={publish_id}", file=sys.stderr)

    with open(path, "rb") as f:
        video_bytes = f.read()
    headers = {
        "Content-Type": "video/mp4",
        "Content-Length": str(size),
        "Content-Range": f"bytes 0-{size - 1}/{size}",
    }
    try:
        req = urllib.request.Request(upload_url, data=video_bytes, headers=headers, method="PUT")
        with urllib.request.urlopen(req, timeout=600) as r:
            print(f"  upload: HTTP {r.status}", file=sys.stderr)
    except urllib.error.HTTPError as e:
        die(f"upload HTTP {e.code}: {e.read()[:500]!r}")

    return publish_id


def check_status(publish_id, max_wait=120):
    for _ in range(max_wait // 5):
        resp = _post(f"{API_BASE}/post/publish/status/fetch/", {
            "publish_id": publish_id,
        }, ACCESS_TOKEN)
        status = resp.get("data", {}).get("status")
        print(f"  status: {status}", file=sys.stderr)
        if status == "PUBLISH_COMPLETE":
            return resp.get("data", {})
        if status and "FAIL" in status:
            die(f"publish failed: {resp}")
        time.sleep(5)
    return {"status": "TIMEOUT"}


def main():
    ai_label = "--no-ai-label" not in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        die("usage: crosspost_tiktok.py <final.mp4> <caption.txt> [--no-ai-label]")

    if not ACCESS_TOKEN and REFRESH_TOKEN:
        refresh_token()
    if not ACCESS_TOKEN:
        die("missing TIKTOK_ACCESS_TOKEN (or TIKTOK_REFRESH_TOKEN + client creds)")

    video, caption = args[0], open(args[1]).read().strip()
    problems = check(caption)
    if problems:
        die("refusing to post without proper words: " + "; ".join(problems))

    publish_id = upload_video(video, caption, ai_label)
    result = check_status(publish_id)
    print(json.dumps({"platform": "tiktok", "publish_id": publish_id, "status": result.get("status", "unknown")}))


if __name__ == "__main__":
    main()
