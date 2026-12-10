#!/usr/bin/env python3
"""Post one approved LITMUS Short to @litmusnewshq on X (API v2 + v1.1 media upload).

Only after the Short is public on YouTube. Posts the video with the social_text caption.
X free tier: 1,500 tweets/month, 2:20 video cap (140 s). Videos over 140 s are refused here.

Usage: crosspost_x.py <final.mp4> <caption.txt>
Auth: OAuth 2.0 — env vars (or keychain via the secret-handling skill):
  X_CLIENT_ID, X_CLIENT_SECRET, X_ACCESS_TOKEN, X_REFRESH_TOKEN
Prints one JSON line: {"platform": "x", "tweet_id", "url"}. Stdlib only.
"""
import base64, json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_text import check  # noqa: E402

UPLOAD_URL = "https://upload.x.com/1.1/media/upload.json"
TWEET_URL = "https://api.x.com/2/tweets"
CHUNK = 5 * 1024 * 1024  # 5 MB per APPEND
MAX_DURATION_S = 140  # X unverified account cap: 2:20

CLIENT_ID = os.environ.get("X_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("X_CLIENT_SECRET", "")
ACCESS_TOKEN = os.environ.get("X_ACCESS_TOKEN", "")
REFRESH_TOKEN = os.environ.get("X_REFRESH_TOKEN", "")


def die(msg):
    sys.exit(f"crosspost_x: {msg}")


def _bearer():
    return {"Authorization": f"Bearer {ACCESS_TOKEN}"}


def _refresh_token():
    """Refresh the OAuth 2.0 access token using the refresh token."""
    global ACCESS_TOKEN, REFRESH_TOKEN
    if not REFRESH_TOKEN:
        die("X_REFRESH_TOKEN required for token refresh")
    creds = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode()).decode()
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": REFRESH_TOKEN,
    }).encode()
    req = urllib.request.Request(
        "https://api.x.com/2/oauth2/token",
        data=data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Basic {creds}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            tokens = json.loads(r.read())
    except urllib.error.HTTPError as e:
        die(f"token refresh failed ({e.code}): {e.read()[:500]!r}")
    ACCESS_TOKEN = tokens["access_token"]
    REFRESH_TOKEN = tokens.get("refresh_token", REFRESH_TOKEN)
    os.environ["X_ACCESS_TOKEN"] = ACCESS_TOKEN
    os.environ["X_REFRESH_TOKEN"] = REFRESH_TOKEN
    print(f"  token refreshed, expires_in={tokens.get('expires_in')}", file=sys.stderr)


def _post_form(url, fields):
    headers = _bearer()
    body = urllib.parse.urlencode(fields).encode()
    headers["Content-Type"] = "application/x-www-form-urlencoded"
    try:
        req = urllib.request.Request(url, data=body, headers=headers)
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            _refresh_token()
            return _post_form(url, fields)
        die(f"HTTP {e.code} at {url.split('?')[0]}: {e.read()[:500]!r}")


def _post_multipart(url, fields, file_field, file_data):
    boundary = uuid.uuid4().hex
    headers = _bearer()
    parts = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}".encode())
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; filename=\"chunk.mp4\"\r\nContent-Type: application/octet-stream\r\n\r\n".encode() + file_data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"\r\n".join(parts)
    headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
    try:
        req = urllib.request.Request(url, data=body, headers=headers)
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            _refresh_token()
            return _post_multipart(url, fields, file_field, file_data)
        die(f"HTTP {e.code} at upload APPEND: {e.read()[:500]!r}")


def _post_json(url, payload):
    headers = _bearer()
    headers["Content-Type"] = "application/json"
    body = json.dumps(payload).encode()
    try:
        req = urllib.request.Request(url, data=body, headers=headers)
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            _refresh_token()
            return _post_json(url, payload)
        die(f"HTTP {e.code} at {url.split('?')[0]}: {e.read()[:500]!r}")


def _get_status(url, params):
    qs = urllib.parse.urlencode(params)
    full = f"{url}?{qs}"
    headers = _bearer()
    try:
        req = urllib.request.Request(full, headers=headers)
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            _refresh_token()
            return _get_status(url, params)
        die(f"HTTP {e.code} at STATUS: {e.read()[:500]!r}")


def video_duration_s(path):
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", path],
            stderr=subprocess.DEVNULL,
        )
        return float(json.loads(out)["format"]["duration"])
    except Exception:
        return None


def upload_video(path):
    size = os.path.getsize(path)
    init = _post_form(UPLOAD_URL, {
        "command": "INIT",
        "total_bytes": str(size),
        "media_type": "video/mp4",
        "media_category": "tweet_video",
    })
    media_id = init.get("media_id_string") or die(f"no media_id in INIT: {init}")
    print(f"  INIT ok, media_id={media_id}, size={size}", file=sys.stderr)

    with open(path, "rb") as f:
        seg = 0
        while True:
            chunk = f.read(CHUNK)
            if not chunk:
                break
            _post_multipart(UPLOAD_URL, {"command": "APPEND", "media_id": media_id, "segment_index": str(seg)}, "media_data", chunk)
            print(f"  APPEND segment {seg} ({len(chunk)} bytes)", file=sys.stderr)
            seg += 1

    fin = _post_form(UPLOAD_URL, {"command": "FINALIZE", "media_id": media_id})
    print(f"  FINALIZE: {json.dumps(fin)}", file=sys.stderr)

    info = fin.get("processing_info")
    while info and info.get("state") not in ("succeeded", "failed"):
        wait = info.get("check_after_secs", 5)
        print(f"  processing: {info.get('state')}, check in {wait}s", file=sys.stderr)
        time.sleep(wait)
        status = _get_status(UPLOAD_URL, {"command": "STATUS", "media_id": media_id})
        info = status.get("processing_info")

    if info and info.get("state") == "failed":
        die(f"media processing failed: {info}")

    return media_id


def main():
    if len(sys.argv) != 3:
        die("usage: crosspost_x.py <final.mp4> <caption.txt>")
    if not ACCESS_TOKEN:
        die("missing X_ACCESS_TOKEN")
    if not CLIENT_ID or not CLIENT_SECRET:
        die("missing X_CLIENT_ID or X_CLIENT_SECRET (needed for token refresh)")

    video, caption = sys.argv[1], open(sys.argv[2]).read().strip()
    problems = check(caption)
    if problems:
        die("refusing to post without proper words: " + "; ".join(problems))

    dur = video_duration_s(video)
    if dur is not None and dur > MAX_DURATION_S:
        die(f"video is {dur:.0f}s, X unverified cap is {MAX_DURATION_S}s (2:20)")

    media_id = upload_video(video)
    tweet = _post_json(TWEET_URL, {"text": caption, "media": {"media_ids": [media_id]}})
    tweet_id = tweet.get("data", {}).get("id") or die(f"no tweet id in response: {tweet}")
    url = f"https://x.com/litmusnewshq/status/{tweet_id}"
    print(json.dumps({"platform": "x", "tweet_id": tweet_id, "url": url}))


if __name__ == "__main__":
    main()
