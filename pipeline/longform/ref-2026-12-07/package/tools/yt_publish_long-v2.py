#!/usr/bin/env python3
"""Publish one LITMUS Short to the LITMUS YouTube channel through the YouTube Data API v3, and read it all back.

Usage (package.json comes from package_to_json.py; the state file sits next to it as <package>.state.json):
  yt_publish.py PACKAGE.json --check CHECK.json --audit AUDIT.md --dry-run
                                                  run the release gate and validate the package and the credentials; no write call
  yt_publish.py PACKAGE.json --check CHECK.json --audit AUDIT.md
                                                  upload PRIVATE, set thumbnail, add to playlist when the token can, then verify
  yt_publish.py PACKAGE.json --make-public --max-word "<Max's exact words>"
                                                  flip to public, post the comment, then verify
  yt_publish.py PACKAGE.json --verify             read everything back and diff it against the package

Release gate (before any upload, and read only under --dry-run): --check must be a short-check JSON whose overall is plain PASS
(not FAIL, INCOMPLETE or STILLS PASS) and whose video_md5 equals the md5 of the package's video file; --audit must exist, name
that video file, and say Overall PASS. Anything else is refused with exit 2, naming the mismatch.

Rules carried here (WORKFLOW-shorts.md 11-13):
  * Upload is always private first. Public happens only with --make-public and Max's words, which are logged in
    the state file. Upload only after the full audit has passed (Max 2026-12-06: "Only upload when the audit's done").
  * One upload per package: a state file with a video_id refuses a second upload (--force-new overrides; a second
    upload is a duplicate on the channel that someone has to delete by hand).
  * Every write is followed by a read-back; the run ends with PASS/FAIL per field and exits 1 on any FAIL.
  * What the API cannot do is printed as MANUAL with the routine to run (references/chrome-routines.md):
    pinning the comment and setting the Shorts related video. When the token lacks youtube.force-ssl, the upload still runs
    (upload + thumbnail) and the steps left for Studio are printed: playlist, public on Max's word, comment.

Credentials (never printed, never written to disk by this script):
  env YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN; otherwise the macOS keychain, account "litmus-shorts",
  services litmus-shorts-yt-client-id, litmus-shorts-yt-client-secret, and the refresh token service named by
  YT_REFRESH_SERVICE (default litmus-shorts-yt-refresh-token-full when present, else litmus-shorts-yt-refresh-token). The token's granted scopes decide which steps can
  run; see references/api-notes.md. Stdlib only.
"""
import argparse, hashlib, json, os, random, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3/"
TOKEN_URL = "https://oauth2.googleapis.com/token"
KEYCHAIN_ACCOUNT = "litmus-shorts"
CHANNEL_ID = "UCoSha869wthgSCyKn_66Zjw"  # LITMUS (@litmustimes), verified by channels.list mine 2026-12-07

S_UPLOAD = "https://www.googleapis.com/auth/youtube.upload"
S_FULL = "https://www.googleapis.com/auth/youtube"
S_SSL = "https://www.googleapis.com/auth/youtube.force-ssl"
S_PARTNER = "https://www.googleapis.com/auth/youtubepartner"
S_READ = "https://www.googleapis.com/auth/youtube.readonly"
# Accepted scopes per call, from the method reference pages (read 2026-12-07).
NEEDS = {
    "videos.insert": {S_UPLOAD, S_FULL, S_SSL, S_PARTNER},
    "thumbnails.set": {S_UPLOAD, S_FULL, S_SSL, S_PARTNER},
    "playlistItems.insert": {S_FULL, S_SSL, S_PARTNER},
    "videos.update": {S_FULL, S_SSL, S_PARTNER},
    "commentThreads.insert": {S_SSL},
    "commentThreads.list": {S_SSL},
    "videos.list": {S_READ, S_FULL, S_SSL, S_PARTNER},
    "playlists.list": {S_READ, S_FULL, S_SSL, S_PARTNER},
    "playlistItems.list": {S_READ, S_FULL, S_SSL, S_PARTNER},
}

TITLE_MAX = 100
TAGS_MAX = 500
DESC_MAX = 5000  # the reference says characters, a 2014 note says bytes: both are checked
SHORT_MAX_SECONDS = 180
BANNED = ("spy", "lied", "accurate", "calibrated", "unproven")
TAGLINE = "LITMUS scores the language, whatever the side."
CHUNK = 8 * 1024 * 1024  # multiple of 256 KiB, as resumable uploads require
MAX_RETRIES = 3
PROCESS_WAIT_S = 600
# --long mode (LITMUS long-form copy, 2026-12-07): 16:9 1920x1080, 60 s to 15 min, YouTube's chapter rules.
LONG_MIN_SECONDS = 60
LONG_MAX_SECONDS = 15 * 60
LONG_SIZE = (1920, 1080)
CHAPTER_MIN_COUNT = 3
CHAPTER_MIN_SECONDS = 10
CHAPTER_LINE = re.compile(r"^\s*(TBD|(?:\d{1,2}:)?\d{1,2}:\d{2})(?=\s|$)", re.I)


class Fail(Exception):
    pass


# ---------- package checks ----------

def tag_length(tags):
    """Total as the API counts it: one separator per gap, +2 for a tag containing a space (it is quoted)."""
    return sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)


def parse_chapters(desc):
    """Chapter lines of a description: (line number, raw stamp, seconds or None for TBD, text). Lines start with a time or TBD."""
    out = []
    for n, line in enumerate((desc or "").splitlines(), 1):
        m = CHAPTER_LINE.match(line)
        if not m:
            continue
        stamp = m.group(1)
        if stamp.upper() == "TBD":
            secs = None
        else:
            parts = [int(x) for x in stamp.split(":")]
            secs = parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]
        out.append((n, stamp, secs, line.strip()))
    return out


def chapter_problems(desc, dur):
    """--long only: YouTube's chapter rules. Any TBD, first not 0:00, under 3 chapters, or a chapter under 10 s refuses."""
    p = []
    ch = parse_chapters(desc)
    for n, stamp, secs, text in ch:
        if secs is None:
            p.append(f"chapter line {n} reads TBD: {text!r}")
    if ch and ch[0][2] != 0 and ch[0][2] is not None:
        p.append(f"first chapter is {ch[0][1]}, must be 0:00 (YouTube needs the list to start at 0:00)")
    elif ch and ch[0][2] is None:
        p.append("first chapter is TBD, must be 0:00")
    if len(ch) < CHAPTER_MIN_COUNT:
        p.append(f"{len(ch)} chapter(s) found, YouTube needs at least {CHAPTER_MIN_COUNT}")
    if not any(c[2] is None for c in ch):
        secs = [c[2] for c in ch]
        if secs != sorted(secs) or len(set(secs)) != len(secs):
            p.append("chapter times are not strictly increasing")
        else:
            ends = secs[1:] + ([dur] if dur is not None else [])
            for (n, stamp, s0, text), e in zip(ch, ends):
                if e - s0 < CHAPTER_MIN_SECONDS:
                    p.append(f"chapter at {stamp} is {e - s0:.1f} s, YouTube needs at least {CHAPTER_MIN_SECONDS} s: {text!r}")
            if dur is not None and secs and secs[-1] >= dur:
                p.append(f"last chapter starts at {secs[-1]} s, at or after the end of the video ({dur:.2f} s)")
    return p


def validate(pkg, allow_words=(), long=False):
    p = []
    title, desc, tags, pin = pkg.get("title") or "", pkg.get("description") or "", pkg.get("tags") or [], pkg.get("pinned_comment") or ""
    if not title:
        p.append("title missing")
    if len(title) > TITLE_MAX:
        p.append(f"title is {len(title)} characters, limit {TITLE_MAX}")
    for name, text in (("title", title), ("description", desc)):
        if "<" in text or ">" in text:
            p.append(f"{name} contains < or >, which the API refuses")
    if not desc:
        p.append("description missing")
    if len(desc) > DESC_MAX or len(desc.encode()) > DESC_MAX:
        p.append(f"description is {len(desc)} characters / {len(desc.encode())} bytes, limit {DESC_MAX}")
    if TAGLINE not in desc:
        p.append(f'description lacks the tagline "{TAGLINE}" (Max 2026-12-04)')
    if re.search(r"\bnot the side\b", desc, re.I):
        p.append('description says "not the side"; the ruled wording is "whatever the side" (Max 2026-12-04)')
    if not tags:
        p.append("tags missing")
    if tag_length(tags) > TAGS_MAX:
        p.append(f"tags total {tag_length(tags)} characters as YouTube counts them, limit {TAGS_MAX}")
    if len(set(t.lower() for t in tags)) != len(tags):
        p.append("duplicate tags (YouTube drops them silently, so the read-back would differ)")
    for t in tags:
        if len(t) > 100 or (len(t) == 1 and t.isascii()):
            p.append(f"tag {t!r} would be dropped silently by YouTube")
    if not pin:
        p.append("pinned comment missing")
    if len(pin.strip()) > 10000:
        p.append("pinned comment over 10,000 characters")
    for name, text in (("title", title), ("description", desc), ("tags", ", ".join(tags)), ("pinned comment", pin)):
        for ch, dash in (("\u2014", "an em dash"), ("\u2013", "an en dash")):
            if ch in text:
                p.append(f"{name} contains {dash}")
        for w in BANNED:
            if w in allow_words:
                continue
            if re.search(rf"\b{w}\b", text, re.I):
                p.append(f'{name} contains banned word "{w}" (pass --allow-word {w} only with Max\'s ruling for this Short)')
    if not pkg.get("playlist"):
        p.append("playlist missing")
    if pkg.get("made_for_kids") is not False:
        p.append("made_for_kids must be false")
    for key in ("video", "thumbnail"):
        path = pkg.get(key)
        if not path or not os.path.isfile(path):
            p.append(f"{key} file not found: {path}")
    th = pkg.get("thumbnail")
    if th and os.path.isfile(th):
        if os.path.getsize(th) > 2 * 1024 * 1024:
            p.append("thumbnail over 2 MB (Studio's limit for custom thumbnails)")
        if not th.lower().endswith((".jpg", ".jpeg", ".png")):
            p.append("thumbnail must be .jpg or .png")
    v = pkg.get("video")
    if v and os.path.isfile(v) and shutil.which("ffprobe"):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height:format=duration", "-of", "json", v], capture_output=True, text=True)
        try:
            info = json.loads(r.stdout)
            dur = float(info["format"]["duration"])
            w, h = info["streams"][0]["width"], info["streams"][0]["height"]
            if long:
                if (w, h) != LONG_SIZE:
                    p.append(f"--long: video is {w}x{h}, must be {LONG_SIZE[0]}x{LONG_SIZE[1]}")
                if not (LONG_MIN_SECONDS <= dur <= LONG_MAX_SECONDS):
                    p.append(f"--long: video is {dur:.2f} s, must be between {LONG_MIN_SECONDS} s and {LONG_MAX_SECONDS} s")
                p.extend(chapter_problems(desc, dur))
            else:
                if dur > SHORT_MAX_SECONDS:
                    p.append(f"video is {dur:.2f} s, over the {SHORT_MAX_SECONDS} s Shorts limit")
                if h <= w:
                    p.append(f"video is {w}x{h}, not vertical")
        except (KeyError, IndexError, ValueError):
            p.append("ffprobe could not read the video")
            if long:
                p.extend(chapter_problems(desc, None))
    elif long:
        p.append("--long: video file or ffprobe missing, so size, length and chapter lengths could not be checked")
    return p


# ---------- release gate ----------

def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


AUDIT_OVERALL = re.compile(r"\bOverall\b[\s:*_#-]*(PASS|FAIL|INCOMPLETE)\b", re.I)


def release_gate(check_path, audit_path, video):
    """Problems that refuse the upload: the short-check JSON must be plain PASS for this exact file, the audit must pass it."""
    p = []
    if not check_path:
        p.append("--check <check-*.json> is required before any upload (short-check's report for this video)")
    elif not os.path.isfile(check_path):
        p.append(f"--check {check_path} does not exist")
    else:
        try:
            ck = json.load(open(check_path, encoding="utf-8"))
        except (OSError, ValueError) as e:
            ck = None
            p.append(f"--check {check_path} is not readable JSON ({e.__class__.__name__})")
        if ck is not None:
            if ck.get("overall") != "PASS":
                p.append(f"short-check overall is {ck.get('overall')!r}, not plain PASS ({ck.get('fails', '?')} FAIL, "
                         f"{ck.get('not_measured', '?')} NOT-MEASURED) in {check_path}")
            want = ck.get("video_md5")
            if not want:
                p.append(f"{check_path} carries no video_md5 (re-run short-check; reports before 2026-12-07 lack it)")
            elif video and os.path.isfile(video):
                got = md5_of(video)
                if got != want:
                    p.append(f"md5 mismatch: the check was run on {want} ({ck.get('video')}), the file to upload is {got} ({video})")
    if not audit_path:
        p.append("--audit <AUDIT-*.md> is required before any upload (the judgment audit of this video)")
    elif not os.path.isfile(audit_path):
        p.append(f"--audit {audit_path} does not exist")
    else:
        txt = open(audit_path, encoding="utf-8").read()
        m = AUDIT_OVERALL.search(txt)
        if not m:
            p.append(f"{audit_path} has no 'Overall: PASS/FAIL' line")
        elif m.group(1).upper() != "PASS":
            p.append(f"{audit_path} says Overall {m.group(1).upper()}, not PASS")
        if video and os.path.basename(video) not in txt:
            p.append(f"{audit_path} does not name {os.path.basename(video)}; it may be another version's audit")
    return p


# ---------- credentials and HTTP ----------

def keychain(service):
    r = subprocess.run(["security", "find-generic-password", "-a", KEYCHAIN_ACCOUNT, "-s", service, "-w"],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def credentials():
    # Default: the force-ssl token (minted 2026-12-07, ends hNLE) when the keychain has it, else the upload-only one.
    _full = subprocess.run(["security", "find-generic-password", "-a", "litmus-shorts", "-s", "litmus-shorts-yt-refresh-token-full"], capture_output=True).returncode == 0
    refresh_service = os.environ.get("YT_REFRESH_SERVICE", "litmus-shorts-yt-refresh-token-full" if _full else "litmus-shorts-yt-refresh-token")
    c = dict(client_id=os.environ.get("YT_CLIENT_ID") or keychain("litmus-shorts-yt-client-id"),
             client_secret=os.environ.get("YT_CLIENT_SECRET") or keychain("litmus-shorts-yt-client-secret"),
             refresh_token=os.environ.get("YT_REFRESH_TOKEN") or keychain(refresh_service))
    missing = [k for k, v in c.items() if not v]
    if missing:
        raise Fail(f"credentials missing: {', '.join(missing)} (env YT_* or keychain account {KEYCHAIN_ACCOUNT}, "
                   f"refresh service {refresh_service})")
    return c


def access_token():
    body = urllib.parse.urlencode(dict(grant_type="refresh_token", **credentials())).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(TOKEN_URL, data=body), timeout=30) as r:
            tr = json.load(r)
    except urllib.error.HTTPError as e:  # the body names the error, never the secret
        raise Fail(f"token refresh failed: HTTP {e.code} {e.read()[:200]!r}")
    return tr["access_token"], set((tr.get("scope") or "").split())


def call(method, url, tok, body=None, raw=None, ctype=None, extra_headers=None, want_headers=False):
    """One API request with exponential backoff and jitter on 429/5xx/network errors, at most MAX_RETRIES retries."""
    headers = {"Authorization": f"Bearer {tok}"}
    if extra_headers:
        headers.update(extra_headers)
    data = raw
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json; charset=UTF-8"
    elif ctype:
        headers["Content-Type"] = ctype
    for attempt in range(MAX_RETRIES + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=headers), timeout=300) as r:
                payload = r.read()
                parsed = json.loads(payload) if payload else {}
                return (parsed, r.headers) if want_headers else parsed
        except urllib.error.HTTPError as e:
            detail = e.read()[:400]
            if e.code in (429, 500, 502, 503, 504) and attempt < MAX_RETRIES:
                time.sleep((2 ** attempt) + random.random())
                continue
            raise Fail(f"{method} {url.split('?')[0]}: HTTP {e.code} {detail!r}")
        except urllib.error.URLError as e:
            if attempt < MAX_RETRIES:
                time.sleep((2 ** attempt) + random.random())
                continue
            raise Fail(f"{method} {url.split('?')[0]}: {e.reason}")


def get(path, tok, **params):
    return call("GET", API + path + "?" + urllib.parse.urlencode(params), tok)


def need(scopes, *calls):
    missing = [c for c in calls if not (NEEDS[c] & scopes)]
    return missing


# ---------- steps ----------

def find_playlist(tok, name):
    page = None
    while True:
        params = dict(part="snippet", mine="true", maxResults=50)
        if page:
            params["pageToken"] = page
        r = get("playlists", tok, **params)
        for it in r.get("items", []):
            if it["snippet"]["title"] == name:
                return it["id"]
        page = r.get("nextPageToken")
        if not page:
            return None


def resumable_upload(tok, pkg):
    size = os.path.getsize(pkg["video"])
    status = dict(privacyStatus="private", selfDeclaredMadeForKids=False, embeddable=True)
    if pkg.get("contains_synthetic_media") is not None:
        status["containsSyntheticMedia"] = bool(pkg["contains_synthetic_media"])
    meta = dict(snippet=dict(title=pkg["title"], description=pkg["description"], tags=pkg["tags"],
                             categoryId=str(pkg.get("category_id", "25"))), status=status)
    _, hdr = call("POST", UPLOAD + "videos?uploadType=resumable&part=snippet,status", tok, body=meta,
                  extra_headers={"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                  want_headers=True)
    loc = hdr["Location"]
    offset, f, failures = 0, open(pkg["video"], "rb"), 0
    while True:
        f.seek(offset)
        chunk = f.read(CHUNK)
        end = offset + len(chunk) - 1
        req = urllib.request.Request(loc, data=chunk, method="PUT", headers={
            "Authorization": f"Bearer {tok}", "Content-Type": "video/mp4",
            "Content-Range": f"bytes {offset}-{end}/{size}"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                f.close()
                return json.load(r)  # 200/201: upload complete
        except urllib.error.HTTPError as e:
            if e.code == 308:  # resume incomplete: Range says what the server has
                rng = e.headers.get("Range")
                offset = int(rng.split("-")[1]) + 1 if rng else 0
                failures = 0
                print(f"  uploaded {offset}/{size} bytes")
                continue
            if e.code in (500, 502, 503, 504) and failures < MAX_RETRIES:
                failures += 1
                time.sleep((2 ** failures) + random.random())
                offset = query_offset(tok, loc, size)
                continue
            f.close()
            raise Fail(f"upload chunk failed: HTTP {e.code} {e.read()[:300]!r}")
        except urllib.error.URLError as e:
            if failures < MAX_RETRIES:
                failures += 1
                time.sleep((2 ** failures) + random.random())
                offset = query_offset(tok, loc, size)
                continue
            f.close()
            raise Fail(f"upload chunk failed: {e.reason}")


def query_offset(tok, loc, size):
    req = urllib.request.Request(loc, data=b"", method="PUT", headers={
        "Authorization": f"Bearer {tok}", "Content-Range": f"bytes */{size}"})
    try:
        urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 308:
            rng = e.headers.get("Range")
            return int(rng.split("-")[1]) + 1 if rng else 0
    return 0


def wait_processed(tok, vid):
    deadline = time.time() + PROCESS_WAIT_S
    while time.time() < deadline:
        it = get("videos", tok, part="processingDetails,status", id=vid).get("items", [])
        if it:
            st = it[0].get("processingDetails", {}).get("processingStatus")
            if st == "succeeded":
                return True
            if st in ("failed", "terminated"):
                raise Fail(f"YouTube processing {st} for {vid}")
        time.sleep(15)
    return False


def set_thumbnail(tok, vid, path):
    ctype = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    with open(path, "rb") as f:
        call("POST", UPLOAD + f"thumbnails/set?videoId={vid}", tok, raw=f.read(), ctype=ctype)


def add_to_playlist(tok, playlist_id, vid):
    existing = get("playlistItems", tok, part="snippet", playlistId=playlist_id, videoId=vid).get("items", [])
    if existing:
        return "already there"
    call("POST", API + "playlistItems?part=snippet", tok,
         body=dict(snippet=dict(playlistId=playlist_id, resourceId=dict(kind="youtube#video", videoId=vid))))
    return "added"


def make_public(tok, vid):
    items = get("videos", tok, part="status", id=vid).get("items", [])
    if not items:
        raise Fail(f"video {vid} not found")
    cur = items[0]["status"]
    writable = ("privacyStatus", "embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids",
                "containsSyntheticMedia")
    status = {k: cur[k] for k in writable if k in cur}  # send the whole writable status back: omitted fields reset
    status["privacyStatus"] = "public"
    status.pop("publishAt", None)
    call("PUT", API + "videos?part=status", tok, body=dict(id=vid, status=status))


def our_threads(tok, vid):
    r = get("commentThreads", tok, part="snippet", videoId=vid, maxResults=100, order="time")
    out = []
    for t in r.get("items", []):
        top = t["snippet"]["topLevelComment"]["snippet"]
        if top.get("authorChannelId", {}).get("value") == CHANNEL_ID:
            out.append(top.get("textOriginal") or top.get("textDisplay") or "")
    return out


def post_comment(tok, vid, text):
    if any(norm(t) == norm(text) for t in our_threads(tok, vid)):
        return "already posted"
    call("POST", API + "commentThreads?part=snippet", tok,
         body=dict(snippet=dict(videoId=vid, topLevelComment=dict(snippet=dict(textOriginal=text.strip())))))
    return "posted"


def norm(s):
    return "\n".join(l.rstrip() for l in (s or "").strip().replace("\r\n", "\n").splitlines())


# ---------- read-back ----------

def verify(tok, scopes, pkg, state, expect_public):
    vid = state["video_id"]
    rows = []

    def row(field, ok, detail=""):
        rows.append(("PASS" if ok is True else "FAIL" if ok is False else ok, field, detail))

    items = get("videos", tok, part="snippet,status,processingDetails", id=vid).get("items", [])
    if not items:
        row("video exists", False, vid)
        return rows
    sn, st = items[0]["snippet"], items[0]["status"]
    row("channel", sn.get("channelId") == CHANNEL_ID, sn.get("channelId"))
    row("title", sn.get("title") == pkg["title"], repr(sn.get("title")))
    same_desc = norm(sn.get("description")) == norm(pkg["description"])
    row("description", same_desc, f"{len(sn.get('description', ''))} chars" + ("" if same_desc else " (differs; diff it)"))
    got_tags = sn.get("tags") or []
    row("tags", got_tags == pkg["tags"],
        f"{len(got_tags)} tags, first {got_tags[:1]}, last {got_tags[-1:]}" + ("" if got_tags == pkg["tags"] else
        f"; missing {[t for t in pkg['tags'] if t not in got_tags]}, extra {[t for t in got_tags if t not in pkg['tags']]}"))
    row("category", sn.get("categoryId") == str(pkg.get("category_id", "25")), sn.get("categoryId"))
    want = "public" if expect_public else "private"
    row("visibility", st.get("privacyStatus") == want, f"{st.get('privacyStatus')} (expected {want})")
    row("made for kids", st.get("madeForKids") is False and st.get("selfDeclaredMadeForKids", False) is False,
        f"madeForKids={st.get('madeForKids')}")
    row("upload processed", items[0].get("processingDetails", {}).get("processingStatus") == "succeeded",
        items[0].get("processingDetails", {}).get("processingStatus"))
    row("thumbnail", "MANUAL", "the API cannot show whether the custom image took; check the Studio preview "
        f"(thumbnails.set was {state.get('thumbnail', 'not run')})")
    pl = state.get("playlist_id") or find_playlist(tok, pkg["playlist"])
    if not pl:
        row("playlist", False, f"no playlist named {pkg['playlist']!r} on the channel")
    else:
        inpl = get("playlistItems", tok, part="snippet", playlistId=pl, videoId=vid).get("items", [])
        row("playlist", bool(inpl), pkg["playlist"])
    if expect_public:
        if need(scopes, "commentThreads.list"):
            row("comment", "SKIP", "token lacks youtube.force-ssl; read it on the watch page")
        else:
            mine = our_threads(tok, vid)
            row("comment", any(norm(t) == norm(pkg["pinned_comment"]) for t in mine),
                f"{len(mine)} top-level comment(s) by the channel")
        row("comment pinned", "MANUAL", "the API has no pin; run chrome-routines.md 'YouTube: pin the comment'")
        try:
            u = "https://www.youtube.com/oembed?" + urllib.parse.urlencode(
                dict(url=f"https://www.youtube.com/shorts/{vid}", format="json"))
            with urllib.request.urlopen(u, timeout=30) as r:
                ok = json.load(r).get("title") == pkg["title"]
            row("public from outside (oEmbed)", ok, "200")
        except urllib.error.HTTPError as e:
            row("public from outside (oEmbed)", False, f"HTTP {e.code}")
    if pkg.get("related_video"):
        row("related video", "MANUAL", f"{pkg['related_video']}: the API has no field; run chrome-routines.md "
            "'YouTube: related video'")
    return rows


def print_rows(rows):
    for status, field, detail in rows:
        print(f"{status:6} {field:30} {detail}")
    return not any(r[0] == "FAIL" for r in rows)


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("package")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--make-public", action="store_true")
    g.add_argument("--verify", action="store_true")
    ap.add_argument("--max-word", help="Max's exact words approving public (required with --make-public)")
    ap.add_argument("--allow-word", action="append", default=[], help="a banned word Max ruled allowed for this Short")
    ap.add_argument("--force-new", action="store_true", help="upload again even though the state file has a video id")
    ap.add_argument("--check", help="short-check JSON for this video: overall must be plain PASS and video_md5 must match (upload and --dry-run)")
    ap.add_argument("--audit", help="AUDIT-*.md for this video: must name the file and say Overall PASS (upload and --dry-run)")
    ap.add_argument("--long", action="store_true",
                    help="LITMUS long-form (16:9 1920x1080, 60 s to 15 min) in place of the Shorts checks; enforces YouTube's chapter rules on the "
                         "description (no TBD, first 0:00, at least 3, each at least 10 s). Everything else, private first and the gate, is unchanged")
    ap.add_argument("--offline", action="store_true",
                    help="run the release gate and the package validation, print the result and exit before any credential or network call "
                         "(0 = would proceed to the API, 1 = package problems, 2 = gate refused)")
    ap.add_argument("--max-gate", help="Max's exact words that his own watch replaces the check and audit for this upload "
                    "(ruling 2026-12-07 ~19:58); logged to the state file; upload stays PRIVATE")
    ap.add_argument("--playlist-in-studio", action="store_true",
                    help="accepted for old command lines; no effect (without force-ssl the playlist is always left for Studio)")
    a = ap.parse_args()

    if not os.path.isfile(a.package):
        print(f"FAIL   package                        {a.package} does not exist")
        sys.exit(2)
    pkg = json.load(open(a.package, encoding="utf-8"))
    if not (a.verify or a.make_public):   # the gate guards every upload; --dry-run runs it read only
        gate = [] if a.max_gate else release_gate(a.check, a.audit, pkg.get("video"))
        if a.max_gate:
            print(f"PASS   gate                           Max's watch is the gate: \"{a.max_gate}\" (md5 {md5_of(pkg['video'])})")
        for g in gate:
            print(f"REFUSE gate                           {g}")
        if gate:
            print("REFUSED: nothing uploaded, no API call made (exit 2)")
            sys.exit(2)
        if not a.max_gate: print(f"PASS   gate                           check PASS for md5 {md5_of(pkg['video'])}; audit {os.path.basename(a.audit)} Overall PASS")
    state_path = os.path.splitext(a.package)[0] + ".state.json"
    state = json.load(open(state_path)) if os.path.exists(state_path) else {}

    def save():
        json.dump(state, open(state_path, "w"), indent=2, ensure_ascii=False)

    problems = validate(pkg, set(a.allow_word), long=a.long)
    for p in problems:
        print(f"FAIL   package                        {p}")
    if problems and not a.verify:
        sys.exit(1)
    if a.offline:
        print("OFFLINE validation only: no credential read, no network call" + (" (--long mode)" if a.long else ""))
        sys.exit(1 if problems else 0)

    try:
        tok, scopes = access_token()
        short = sorted(s.rsplit("/", 1)[-1] for s in scopes)
        print(f"PASS   credentials                    token refreshed; scopes: {', '.join(short)}")

        if a.dry_run:
            ch = get("channels", tok, part="snippet", mine="true").get("items", [])
            print(f"{'PASS' if ch and ch[0]['id'] == CHANNEL_ID else 'FAIL':6} channel                        "
                  f"{ch[0]['id'] + ' ' + ch[0]['snippet']['title'] if ch else 'none'}")
            pl = find_playlist(tok, pkg["playlist"])
            print(f"{'PASS' if pl else 'FAIL':6} playlist exists                {pkg['playlist']!r} {pl or ''}")
            plan = [("upload (private)", "videos.insert"), ("thumbnail", "thumbnails.set"),
                    ("playlist", "playlistItems.insert"), ("make public", "videos.update"),
                    ("post comment", "commentThreads.insert"), ("read comment back", "commentThreads.list")]
            core = ("videos.insert", "thumbnails.set", "videos.list")
            for label, c in plan:
                ok = not need(scopes, c)
                print(f"{'PASS' if ok else 'BLOCK' if c in core else 'STUDIO':6} can {label:26} {c}"
                      + ("" if ok else " needs youtube.force-ssl" + ("" if c in core else "; left for Studio (chrome-routines.md)")))
            print("MANUAL pin comment, related video     no API; chrome-routines.md")
            if state.get("video_id"):
                print(f"INFO   state file                     already uploaded as {state['video_id']}")
            if not (ch and pl) or problems:
                sys.exit(1)
            blocked = need(scopes, *core)
            if blocked:  # a gate that cannot do the job must not finish green (lessons 2026-10-23)
                print(f"BLOCKED: the upload itself cannot run ({', '.join(blocked)}); see api-notes.md")
                sys.exit(2)
            sys.exit(0)

        if a.verify:
            if not state.get("video_id"):
                raise Fail(f"no video id in {state_path}; nothing to verify")
            ok = print_rows(verify(tok, scopes, pkg, state, state.get("public", False)))
            sys.exit(0 if ok and not problems else 1)

        if a.make_public:
            if not a.max_word or not a.max_word.strip():
                raise Fail("--make-public needs --max-word with Max's exact words; public is his call (WORKFLOW 13)")
            vid = state.get("video_id") or sys.exit(f"no video id in {state_path}")
            missing = need(scopes, "videos.update", "commentThreads.insert")
            if missing:
                raise Fail(f"token cannot run {', '.join(missing)}; re-consent with youtube.force-ssl "
                           "(api-notes.md) or run chrome-routines.md 'YouTube Studio: public + comment'")
            make_public(tok, vid)
            state.update(public=True, public_word=a.max_word.strip(), public_at=time.strftime("%Y-%m-%d %H:%M %Z"))
            save()
            print(f"done   public                         {vid}")
            state["comment"] = post_comment(tok, vid, pkg["pinned_comment"])
            save()
            print(f"done   comment                        {state['comment']}")
            ok = print_rows(verify(tok, scopes, pkg, state, True))
            sys.exit(0 if ok else 1)

        # default: upload private
        if state.get("video_id") and not a.force_new:
            raise Fail(f"already uploaded as {state['video_id']} ({state_path}); --verify it, or --force-new for "
                       "a deliberate second upload")
        missing = need(scopes, "videos.insert", "thumbnails.set", "videos.list", "playlists.list")
        if missing:  # refuse before any write, so nothing is left half done
            raise Fail(f"token cannot run {', '.join(missing)}; the upload itself needs these (api-notes.md)")
        playlist_by_api = not need(scopes, "playlistItems.insert")
        pl = find_playlist(tok, pkg["playlist"])
        if playlist_by_api and not pl:
            raise Fail(f"no playlist named {pkg['playlist']!r} on the channel; create it in Studio first")
        if not playlist_by_api:
            print("INFO   token lacks youtube.force-ssl: upload + thumbnail by API; playlist, public and comment are left for Studio")
        res = resumable_upload(tok, pkg)
        vid = res["id"]
        state = dict(video_id=vid, url=(f"https://youtube.com/watch?v={vid}" if a.long else f"https://youtube.com/shorts/{vid}"), public=False,
                     uploaded_at=time.strftime("%Y-%m-%d %H:%M %Z"), package=os.path.abspath(a.package), max_gate=a.max_gate)
        save()
        if res.get("status", {}).get("privacyStatus") != "private":
            raise Fail(f"{vid} came back {res.get('status', {}).get('privacyStatus')!r}, not private: check Studio now")
        print(f"done   upload (private)               {vid}")
        if not wait_processed(tok, vid):
            print("WARN   processing still running after 10 min; thumbnail may be refused (Shorts need processing done)")
        set_thumbnail(tok, vid, pkg["thumbnail"])
        state["thumbnail"] = "set"
        save()
        print("done   thumbnail")
        if playlist_by_api:
            state["playlist_id"] = pl
            state["playlist"] = add_to_playlist(tok, pl, vid)
            save()
            print(f"done   playlist                       {state['playlist']}")
        rows = verify(tok, scopes, pkg, state, False)
        if not playlist_by_api:
            rows = [r for r in rows if r[1] != "playlist"] + [("MANUAL", "playlist", "add in Studio (chrome-routines.md)")]
        ok = print_rows(rows)
        if not playlist_by_api or need(scopes, "videos.update", "commentThreads.insert"):
            print("\nStudio steps left (chrome-routines.md), in order:")
            if not playlist_by_api:
                print(f"  1. add {vid} to the playlist {pkg['playlist']!r}")
            print("  2. make it public, only on Max's word ('YouTube Studio: public + comment')")
            print("  3. post the pinned comment from the package and pin it")
        sys.exit(0 if ok else 1)
    except Fail as e:
        print(f"FAIL   {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
