#!/usr/bin/env python3
"""Post one approved LITMUS Short to X (@litmusnewshq) with its words, through the X API v2.

Only after Max made the Short Public on YouTube (Max, 2026-12-04: "these need to cross post when i approve"; 2026-12-09:
the 6 PM public switch of a scheduled unlisted Short counts as that approval). Replaces the Chrome routine so the
cross-post runs in the cloud (Max, 2026-12-10: "Everything needs to be able to run on the cloud.").

Flow (docs.x.com/x-api/media/quickstart/media-upload-chunked, read 2026-12-10): POST /2/media/upload/initialize (JSON),
POST /2/media/upload/{id}/append (multipart, 4 MB segments), POST /2/media/upload/{id}/finalize, GET /2/media/upload
?command=STATUS until processing succeeds, then POST /2/tweets with media.media_ids. X bills pay-per-use per post.

Auth: OAuth 1.0a user context (does not expire, so it can live in the cloud environment): X_API_KEY, X_API_SECRET,
X_ACCESS_TOKEN, X_ACCESS_SECRET from the @litmusnewshq developer app. Values are never printed.
With any of them missing, or with --dry-run, it checks the words and the file and prints what it would post.

Usage: crosspost_x.py <final.mp4> <caption.txt> [--dry-run] [--link URL]
  --link: no upload; the post is the words with the URL (the YouTube video) on the line above the site link. For
  videos over Max's 2:20 X cap or not committed (long form over 50 MB). Max 2026-12-13: "Cross post always".
Prints one JSON line: {"platform": "x", "post_id", "url"} (or {"platform": "x", "dry_run": true, ...}). Stdlib only.
"""
import base64, hashlib, hmac, json, os, sys, time, urllib.error, urllib.parse, urllib.request, uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_text import check, x_length  # noqa: E402  (Max 2026-12-05: never post a video without words)

API = "https://api.x.com/2/"
KEYS = ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET")
CHUNK = 4 * 1024 * 1024
HANDLE = "litmusnewshq"


def die(msg):
    sys.exit(f"crosspost_x: {msg}")


def pct(s):
    return urllib.parse.quote(str(s), safe="~-._")


def oauth_header(method, url, query, creds, nonce=None, timestamp=None):
    """OAuth 1.0a HMAC-SHA1 header. `query` holds URL query params only (JSON and multipart bodies are not signed)."""
    ck, cs, tk, ts = creds
    oauth = {"oauth_consumer_key": ck, "oauth_nonce": nonce or uuid.uuid4().hex, "oauth_signature_method": "HMAC-SHA1",
             "oauth_timestamp": str(timestamp or int(time.time())), "oauth_token": tk, "oauth_version": "1.0"}
    params = sorted((pct(k), pct(v)) for k, v in list(oauth.items()) + list(query.items()))
    base = "&".join([method.upper(), pct(url), pct("&".join(f"{k}={v}" for k, v in params))])
    key = f"{pct(cs)}&{pct(ts)}".encode()
    oauth["oauth_signature"] = base64.b64encode(hmac.new(key, base.encode(), hashlib.sha1).digest()).decode()
    return "OAuth " + ", ".join(f'{pct(k)}="{pct(v)}"' for k, v in sorted(oauth.items()))


def call(method, path, creds, query=None, json_body=None, multipart=None):
    url = API + path
    query = query or {}
    headers = {"Authorization": oauth_header(method, url, query, creds)}
    body = None
    if json_body is not None:
        body, headers["Content-Type"] = json.dumps(json_body).encode(), "application/json"
    elif multipart is not None:
        boundary = uuid.uuid4().hex
        parts = []
        for name, (value, is_file) in multipart.items():
            disp = f'form-data; name="{name}"' + ('; filename="blob"' if is_file else "")
            ctype = "Content-Type: application/octet-stream\r\n" if is_file else ""
            parts.append(f"--{boundary}\r\nContent-Disposition: {disp}\r\n{ctype}\r\n".encode()
                         + (value if is_file else str(value).encode()) + b"\r\n")
        body = b"".join(parts) + f"--{boundary}--\r\n".encode()
        headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
    full = url + ("?" + urllib.parse.urlencode(query) if query else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(full, data=body, headers=headers, method=method), timeout=300) as r:
            raw = r.read()
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:  # X errors carry no credentials; report the message only
        die(f"HTTP {e.code} at {method} /2/{path}: {e.read()[:300]!r}")


def with_link(caption, link):
    """The words with the video link on its own line just above the last line (the site link)."""
    lines = caption.strip().splitlines()
    return "\n".join(lines[:-1] + [link, lines[-1]])


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    link = None
    if "--link" in args:
        i = args.index("--link")
        link = args[i + 1] if i + 1 < len(args) else die("--link needs a URL")
        del args[i:i + 2]
    if len(args) != 2:
        die("usage: crosspost_x.py <final.mp4> <caption.txt> [--dry-run] [--link URL]")
    video, caption = args[0], open(args[1]).read().strip()
    problems = check(caption)
    if problems:
        die("refusing to post without proper words: " + "; ".join(problems))
    if link:
        if not link.startswith("https://"):
            die("--link must be an https URL")
        text = with_link(caption, link)
        if x_length(text) > 280:
            die(f"words plus the link are {x_length(text)} characters on X, limit 280")
    size = 0 if link else os.path.getsize(video)
    missing = [k for k in KEYS if not os.environ.get(k)]
    if dry or missing:
        print(json.dumps({"platform": "x", "dry_run": True, "bytes": size, "text_lines": len((text if link else caption).splitlines()),
                          "link": bool(link), "missing_env": missing}))
        return
    creds = tuple(os.environ[k] for k in KEYS)
    if link:
        post = call("POST", "tweets", creds, json_body={"text": text})
        pid = (post.get("data") or {}).get("id") or die(f"no post id in response: {post}")
        print(json.dumps({"platform": "x", "post_id": pid, "as": "link", "url": f"https://x.com/{HANDLE}/status/{pid}"}))
        return
    init = call("POST", "media/upload/initialize", creds,
                json_body={"media_type": "video/mp4", "total_bytes": size, "media_category": "tweet_video"})
    mid = (init.get("data") or {}).get("id") or die(f"no media id in initialize response: {init}")
    with open(video, "rb") as f:
        seg = 0
        while chunk := f.read(CHUNK):
            call("POST", f"media/upload/{mid}/append", creds, multipart={"segment_index": (seg, False), "media": (chunk, True)})
            seg += 1
    info = (call("POST", f"media/upload/{mid}/finalize", creds).get("data") or {}).get("processing_info")
    waited = 0
    while info and info.get("state") in ("pending", "in_progress"):
        step = max(1, int(info.get("check_after_secs", 5)))
        if waited > 600:
            die(f"media {mid} still processing after {waited} s")
        time.sleep(step)
        waited += step
        info = (call("GET", "media/upload", creds, query={"command": "STATUS", "media_id": mid}).get("data") or {}).get("processing_info")
    if info and info.get("state") != "succeeded":
        die(f"media {mid} processing ended {info.get('state')}: {info.get('error')}")
    post = call("POST", "tweets", creds, json_body={"text": caption, "media": {"media_ids": [mid]}})
    pid = (post.get("data") or {}).get("id") or die(f"no post id in response: {post}")
    print(json.dumps({"platform": "x", "post_id": pid, "url": f"https://x.com/{HANDLE}/status/{pid}"}))


if __name__ == "__main__":
    main(sys.argv[1:])
