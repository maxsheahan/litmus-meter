#!/usr/bin/env python3
"""Upload one Short to the LITMUS channel through the YouTube Data API v3: private, unlisted, or (the Deep Dive only) public.

Max, 2026-12-04: the first few weeks go up "as drafts or private so i can approve and tune". The API has no Studio
draft, so the default is privacyStatus=private.
Max, 2026-12-09 (answer "B. Switch short to public at 6pm pacific"): the scheduled daily Shorts upload UNLISTED so the
morning paper's story page can play them, and publish_due.py makes them public at 6 PM Pacific the same day. A run
asks for that with LITMUS_UPLOAD_PRIVACY=unlisted.
Max, 2026-12-29: "it goes public on YouTube as soon as it's up. We're a news site. We don't wait ... as automated as
possible, unless you see alarm bells." So LITMUS_UPLOAD_PRIVACY=public works for the Daily Deep Dive only, and only when
public_problems() finds no alarm bell. Uploading as public needs just the upload scope the cloud token has; changing a
video that is already up needs a wider one. Every other format still refuses public.

Usage: upload_youtube.py [--preflight] <video.mp4> <package.json> [thumbnail.jpg|png]
--preflight [--before-grade]: run every check the upload would make (thumbnail gate, title, description line 1, tags), print
  {"preflight": "ok"} and stop. Run it when the cut is shown to Max, so his yes is never met by a refusal.
Env LITMUS_UPLOAD_PRIVACY: "private" (default), "unlisted", or "public" (Daily Deep Dive only). A public package also carries
  "page": {"file": <the cards page JSON on litmus-private main>, "sha256": <its hash when the build started>} and
  "alarms": [<every doubt the run has, one line each>] ([] = looked, and there are none).
Env LITMUS_UPLOAD_HOLD=1: add the tag litmus-hold. publish_due.py never makes a held video public unless a run names
  its id in --ids (2026-12-13: the hand-approved Kiss the Ring countdown, uploaded unlisted, went public by itself
  with the day's sweep; "An upload meant to be unlisted must not go public by itself"). Use it for every upload that
  is not a scheduled daily Short: hand-approved cuts, countdowns, long forms.
  package.json = {"title": "...", "description": "...", "tags": ["..."], "category_id": "25"}
Env (never printed): YT_CLIENT_ID, YT_REFRESH_TOKEN, and YT_CLIENT_SECRET only when running outside the cloud.
In the "LITMUS Shorts" cloud environment the client secret is a network secret: the proxy adds HTTP Basic client
auth to requests for oauth2.googleapis.com, so the run's box never holds it (Google accepts Basic auth for a refresh,
measured 2026-12-04: 200; no auth at all: 400).
Prints one JSON line: {"video_id", "privacy", "url", "thumbnail", "site_entry", "old_copies"}. Stdlib only.
Replacing a video: the package's "supersedes": "<old id>" makes the old, non-public copies wear a red OLD VERSION cover
  (mark_old.py; Max 2026-12-23 deleted the only Red Cross copy, taking it for an old one). "old_copies" says what happened.
Site step (Max 2026-12-15, "6 all 6"; the G20 video sat 3 hours off its Deep Dive page because no step put it there): a
  held (hand-approved) upload must name its site story in the package, "story": "<litmus-private story slug>" (plus
  "seconds"), or say "watch_only": true. --preflight refuses it otherwise. After the upload, "site_entry" is the exact
  VIDEOS line for litmus-private litmus-client/src/lib/videos.ts; the uploading thread adds it (and the cover in
  public/video-thumbs/<id>.jpg) to litmus-private main (one PR) and publishes in the same turn. Max's upload yes covers that
  publish.
With a thumbnail it waits (up to 15 min) for YouTube to finish processing and sets the thumbnail again: "thumbnail" is
"set after processing" when that worked (Max 2026-12-13: a thumbnail set during processing showed as a video frame in
the Studio Shorts grid).
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request

ALLOWED_PRIVACY = ("private", "unlisted", "public")  # public: public_problems() must be empty; see docstring
MAX_SHORT_SECONDS = 180
AUTO_TAG = "litmus-auto"
HOLD_TAG = "litmus-hold"  # publish_due.py skips it unless its id is named in --ids


def die(msg):
    sys.exit(f"upload_youtube: {msg}")


def upload_privacy(env=None):
    """The privacy to upload with: LITMUS_UPLOAD_PRIVACY if it is private or unlisted, else private when unset."""
    env = os.environ if env is None else env
    value = (env.get("LITMUS_UPLOAD_PRIVACY") or "private").strip().lower()
    if value not in ALLOWED_PRIVACY:
        die(f"LITMUS_UPLOAD_PRIVACY={value!r} refused: only private, unlisted, or public (Daily Deep Dive)")
    return value


def upload_tags(tags, env=None):
    """The tags to upload with: the package's, then litmus-auto, then litmus-hold when LITMUS_UPLOAD_HOLD is set."""
    env = os.environ if env is None else env
    hold = is_hold(env)
    out = [t for t in tags if t not in (AUTO_TAG, HOLD_TAG)] + [AUTO_TAG]
    return out + [HOLD_TAG] if hold else out


def access_token():
    need = [k for k in ("YT_CLIENT_ID", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
    if need:
        die(f"missing env {', '.join(need)}")
    fields = dict(client_id=os.environ["YT_CLIENT_ID"], refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token")
    if os.environ.get("YT_CLIENT_SECRET"):  # local runs; in the cloud the proxy adds Basic client auth instead
        fields["client_secret"] = os.environ["YT_CLIENT_SECRET"]
    body = urllib.parse.urlencode(fields).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=body), timeout=30) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        die(f"token refresh failed: HTTP {e.code} {e.read()[:200]!r}")


def is_hold(env=None):
    env = os.environ if env is None else env
    return (env.get("LITMUS_UPLOAD_HOLD") or "").strip().lower() in ("1", "true", "yes")


def scheduled_problem(env=None):
    """Max 2026-12-19 (card: "Yes, build early, held"): the 6:30 AM Deep Dive task builds before Max approves the page, under
    LITMUS_SCHEDULED_HELD=1. Such a build goes up public (Max 2026-12-29; public_problems() decides) or held
    (LITMUS_UPLOAD_HOLD=1), never plain unlisted; returns the refusal text, else None."""
    env = os.environ if env is None else env
    if (env.get("LITMUS_SCHEDULED_HELD") or "").strip() != "1": return None
    if not is_hold(env) and upload_privacy(env) != "public":
        return "LITMUS_SCHEDULED_HELD=1 (built before Max approved the page): upload public, or held with LITMUS_UPLOAD_HOLD=1"
    return None


def public_problems(pkg, env=None):
    """The alarm bells (Max 2026-12-29): why this upload may NOT go straight to public. Empty = it may. The grade, the page
    match, the thumbnail, the title and the duplicate check are package_problems(), which runs first for every upload."""
    import hashlib
    bad = []
    if str(pkg.get("rubric", "")).strip().lower() != DEEP_DIVE or not str(pkg.get("title", "")).startswith("Daily Deep Dive: "):
        bad.append('only the Daily Deep Dive goes straight to public ("rubric": "deep-dive", title "Daily Deep Dive: ...")')
    if is_hold(env):
        bad.append("LITMUS_UPLOAD_HOLD=1 says hold: a held video never uploads public")
    if not pkg.get("story"):
        bad.append('no "story": it could not go on its page')
    if pkg.get("supersedes"):
        bad.append("it replaces a video that is already up: that needs Max")
    alarms = pkg.get("alarms")
    if not isinstance(alarms, list):
        bad.append('no "alarms" list: write every doubt, or [] when there are none')
    else:
        bad += [f"alarm: {a}" for a in alarms]
    page = pkg.get("page") if isinstance(pkg.get("page"), dict) else {}
    try:
        with open(page.get("file") or "", "rb") as f:
            now = hashlib.sha256(f.read()).hexdigest()
        if now != page.get("sha256"):
            bad.append("the Deep Dive page changed after the video was built: rebuild from the new page")
    except OSError:
        bad.append('no Deep Dive page to check against ("page": {"file", "sha256"})')
    return bad


def site_entry(pkg, vid, published):
    """The VIDEOS line for litmus-private's videos.ts, or None for a watch-only upload or one with no story named."""
    if pkg.get("watch_only") or not pkg.get("story"):
        return None
    kind = pkg.get("kind", "short")
    secs = int(pkg.get("seconds") or 0)
    return (f'{{ id: {json.dumps(vid)}, kind: {json.dumps(kind)}, title: {json.dumps(pkg.get("title", ""))}, '
            f'seconds: {secs}, published: {json.dumps(published)}, story: {json.dumps(pkg["story"])} }},')


OWN_RUBRIC = ("headlines",)                            # graded by its own rubric (plugins/litmus/skills/headlines-video/rubric.md)
DEEP_DIVE = "deep-dive"                                 # the same rubric, and headlines/grade.py must work out an A+ (Max 2026-12-23)
NO_RUBRIC_YET = ("countdown", "long-form", "ad")             # formats the Shorts rubric does not cover; named, so an exemption is a decision
RUBRIC_A_FROM = "shorts-rubric/1"


def rubric_problems(pkg, video):
    """Max 2026-12-17: "The deep dive has a rubric and a grade. It has to reach an A to get published. Do we have anything like
    this for these shorts?" A Short uploads only with a rubric.json beside it (pipeline/shorts/shorts_rubric.py) that is an A, has no
    zero and no unmeasured row, and was graded on THESE bytes. A package for a format with its own graded rubric says so:
    "rubric": "headlines"; "deep-dive" needs an A+ grade.json (headlines/grade.py) and so does any "Daily Deep Dive" title, whatever it declares; formats with none yet say "rubric": "countdown", "long-form" or "ad" (Max 2026-12-17: the 60 s LITMUS ad is exempt, like the headlines and deep-dive packages). No other override except Max's recorded waiver of one set of bytes (package "rubric_waiver": {quote, by: "Max", video_sha256})."""
    import hashlib
    declared = str(pkg.get("rubric", "")).strip().lower()
    deep = declared == DEEP_DIVE or str(pkg.get("title", "")).strip().lower().startswith("daily deep dive")
    if declared in OWN_RUBRIC + NO_RUBRIC_YET and not deep:
        return []
    w = pkg.get("rubric_waiver")  # Max's own words waiving the grade for THESE bytes (2026-12-18: "These feel good enough"); never a default
    if w:
        import hashlib as _h
        if not (isinstance(w, dict) and str(w.get("quote", "")).strip() and w.get("by") == "Max" and w.get("video_sha256")):
            return ["rubric_waiver needs Max's quote, by: Max, and the video_sha256 it covers"]
        if w["video_sha256"] != _h.sha256(open(video, "rb").read()).hexdigest():
            return ["rubric_waiver covers a different file than this video: a waiver is for one set of bytes"]
        return []
    if deep:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "headlines"))
        import grade
        return ["rubric refused: " + x for x in grade.problems(video)]
    import format_gate   # Max 2026-12-19: an interview Short is only what producer.md builds; refuse a final.mp4 from any other path
    fg = format_gate.problems(os.path.dirname(os.path.abspath(video)))
    if fg:
        return ["rubric refused, not a Producer run (format_gate): " + x for x in fg]
    r = os.path.join(os.path.dirname(os.path.abspath(video)), "rubric.json")
    if not os.path.isfile(r):
        return ["no rubric.json beside the video: grade it with pipeline/shorts/shorts_rubric.py first; only an A uploads (Max 2026-12-17)"]
    try:
        g = json.load(open(r))
    except ValueError:
        return ["rubric.json is not JSON: re-run pipeline/shorts/shorts_rubric.py"]
    bad = []
    if g.get("version") != RUBRIC_A_FROM:
        bad.append(f"rubric.json is version {g.get('version')!r}, not {RUBRIC_A_FROM}")
    if g.get("grade") != "A" or g.get("zeros") or g.get("unmeasured"):
        bad.append(f"rubric grade is {g.get('grade')} ({g.get('total')}/40, zeros {g.get('zeros')}, not measured {g.get('unmeasured')}): only an A uploads; fix the rows in RUBRIC.md and re-grade")
    if g.get("video_sha256") != hashlib.sha256(open(video, "rb").read()).hexdigest():
        bad.append("rubric.json was graded on a different file than this video: re-grade the final.mp4 that uploads")
    return bad


def package_problems(pkg, thumb=None, env=None, video=None, check_rubric=True, pkg_dir=None):
    """Every refusal the uploader would make before sending a byte, as a list (empty = it would accept).
    --preflight runs only this, so a new format's thumbnail and description are checked when the cut is shown,
    not after Max's yes (2026-12-15: the first Seven Headlines upload was refused for its thumbnail layout and its
    litmusreport.com description line)."""
    bad = []
    if thumb:  # Max 2026-12-13: never upload with a wrong thumbnail; checked before any upload starts
        from thumb_gate import check_thumb
        bad += ["thumbnail refused: " + p for p in check_thumb(thumb)]
    title, desc, tags = pkg.get("title", ""), pkg.get("description", ""), upload_tags(pkg.get("tags", []), env)
    if is_hold(env) and not pkg.get("story") and not pkg.get("watch_only"):
        bad.append('a hand-approved upload names its site story ("story": "<slug>", "seconds": N) or says "watch_only": true,'
                   ' so the same turn puts it on its page (Max 2026-12-15)')
    if pkg.get("story") and not int(pkg.get("seconds") or 0):
        bad.append('"seconds" (the cut length) is needed with "story" for the site entry')
    if not title or len(title) > 100:
        bad.append("title must be 1-100 characters")
    if len(desc.encode()) > 5000:
        bad.append("description over 5000 bytes")
    if len(",".join(tags)) > 500:
        bad.append("tags over 500 characters")
    if video is not None:
        if check_rubric:
            bad += rubric_problems(pkg, video)
        # Max 2026-12-17: a clip already up is not rebuilt and posted again (CBS), and a hand-approved cut is staged on the
        # day's LITMUS videos page, in its series' layout, before it uploads (videos_page.py).
        from videos_page import upload_problems
        bad += upload_problems(pkg, video, is_hold(env) or upload_privacy(env) == "public")
        # Max 2026-12-18: the title and the first line of the description are the speaker's own punchline, never a summary
        # ("Biden ate your homework"). punchline_gate.mjs, the same check as the thumbnail; ads are exempt like their rubric.
        if pkg.get("rubric") != "ad":
            import punch_text
            bad += punch_text.package_problems(pkg, pkg_dir or os.path.dirname(os.path.abspath(video)), ["title", "description"])
    first = desc.splitlines()[0].strip() if desc.strip() else ""
    if not first.startswith(("https://litmusreport.com", "https://litmustimes.com")):  # litmustimes.com 301s to litmusreport.com (2026-12-15); packages built before the switch still pass
        bad.append("line 1 of the description must be the litmusreport.com homepage link (Max, 2026-12-03)")
    return bad


def main():
    args = [a for a in sys.argv[1:] if a not in ("--preflight", "--before-grade")]
    if len(args) < 2:
        die(__doc__)
    video, pkg_f = args[0], args[1]
    thumb = args[2] if len(args) > 2 else None
    pkg = json.load(open(pkg_f))
    # --before-grade: every check except the rubric grade. Rubric row 17 needs "preflight ok" recorded, and the real preflight
    # refuses until the grade is an A, so a cut could never get there (Cantor v6c, 2026-12-17). Never combined with an upload.
    before = "--before-grade" in sys.argv
    if before and "--preflight" not in sys.argv:
        die("--before-grade only works with --preflight")
    bad = package_problems(pkg, thumb, video=video, check_rubric=not before, pkg_dir=os.path.dirname(os.path.abspath(pkg_f)))
    if upload_privacy() == "public":
        bad += ["HOLD, not public: " + b for b in public_problems(pkg)]
    if bad:
        die("; ".join(bad))
    if before:
        print(json.dumps(dict(preflight="ok", rubric="not checked (before the grade)", video=video, thumbnail=thumb)))
        return
    if "--preflight" in sys.argv:
        print(json.dumps(dict(preflight="ok", video=video, thumbnail=thumb)))
        return
    bad = scheduled_problem()
    if bad: die(bad)
    privacy_wanted = upload_privacy()
    title, desc = pkg.get("title", ""), pkg.get("description", "")
    # Marker for the cross-post watcher (Max 2026-12-04: cross-post only after he makes the Short Public). Tags are
    # visible only to the channel owner and the API; Shorts uploaded any other way never carry it, so never double-post.
    tags = upload_tags(pkg.get("tags", []))
    size = os.path.getsize(video)
    tok = access_token()
    meta = dict(snippet=dict(title=title, description=desc, tags=tags, categoryId=str(pkg.get("category_id", "25"))),
                status=dict(privacyStatus=privacy_wanted, selfDeclaredMadeForKids=False, embeddable=True))
    init = urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(meta).encode(), method="POST",
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    try:
        with urllib.request.urlopen(init, timeout=60) as r:
            loc = r.headers["Location"]
    except urllib.error.HTTPError as e:
        die(f"upload init failed: HTTP {e.code} {e.read()[:300]!r}")
    with open(video, "rb") as f:
        put = urllib.request.Request(loc, data=f.read(), method="PUT",
                                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
    try:
        with urllib.request.urlopen(put, timeout=1800) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        die(f"upload failed: HTTP {e.code} {e.read()[:300]!r}")
    vid, privacy = res["id"], res.get("status", {}).get("privacyStatus")
    if privacy != privacy_wanted:
        die(f"video {vid} came back {privacy!r}, not {privacy_wanted}: it IS uploaded, so never upload it again; tell Max to set it in Studio")
    tstate = None
    if thumb:
        tstate = set_thumb(vid, thumb, tok)
        # Max 2026-12-13 ("The thumbnail on YouTube of the deep dive is unchanged and I'm getting frustrated"): a thumbnail
        # set while YouTube is still processing a Short can be dropped, and the Studio Shorts grid then shows a frame from
        # inside the video. Both deep dives were set at upload and showed a mid-video card; the Huckabee Short, set an hour
        # later, showed its design. So wait for processing to finish and set it again.
        proc = wait_processed(lambda: processing_status(vid, access_token()))
        if proc == "succeeded":
            tstate = set_thumb(vid, thumb, access_token())
            tstate = "set after processing" if tstate == "set" else tstate
        else:
            tstate = f"{tstate}; NOT re-set after processing (processing {proc}): run set_thumbnail.py {vid} once it finishes"
    try:  # the ledger entry is what the duplicate refusal and the videos page read; commit pipeline/ledger/videos.json with the run
        import videos_page
        with videos_page.locked():
            led = videos_page.load()
            videos_page.record_upload(led, videos_page.sha256(video), vid, key=pkg.get("clip_key") or videos_page.slug(title), title=title,
                                      supersedes=pkg.get("supersedes"))
            videos_page.save(led)
    except OSError as e:
        print(f"ALERT: upload ledger not written ({e}): add this video to pipeline/ledger/videos.json by hand", file=sys.stderr)
    old_copies = mark_old_copies(vid)
    import datetime, zoneinfo
    today = datetime.datetime.now(zoneinfo.ZoneInfo("America/Los_Angeles")).date().isoformat()
    print(json.dumps(dict(video_id=vid, privacy=privacy, url=f"https://youtube.com/shorts/{vid}", thumbnail=tstate,
                          site_entry=site_entry(pkg, vid, today), old_copies=old_copies)))


def mark_old_copies(vid):
    """Put the OLD VERSION cover on the copies this upload replaced (mark_old.py). The upload is already up, so a failure
    here is an ALERT, never an exit."""
    try:
        import mark_old, videos_page
        with videos_page.locked():
            led = videos_page.load()
            out = mark_old.mark_replaced(led, vid)
            if out:
                videos_page.save(led)
    except (Exception, SystemExit) as e:  # access_token() exits when Google refuses it
        out = {"error": f"NOT MARKED: {type(e).__name__}: {e}"}
    for old, state in out.items():
        if state.startswith(("NOT MARKED", "waiting")):
            print(f"ALERT: old copy {old} has no OLD VERSION cover ({state}): tell Max which copy is current", file=sys.stderr)
    return out


def set_thumb(vid, thumb, tok):
    ctype = "image/png" if thumb.lower().endswith(".png") else "image/jpeg"
    with open(thumb, "rb") as f:
        tr = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                                    data=f.read(), method="POST",
                                    headers={"Authorization": f"Bearer {tok}", "Content-Type": ctype})
    try:
        with urllib.request.urlopen(tr, timeout=120):
            return "set"
    except urllib.error.HTTPError as e:
        return f"failed HTTP {e.code}"


def processing_status(vid, tok):
    r = urllib.request.Request(f"https://www.googleapis.com/youtube/v3/videos?part=processingDetails&id={vid}",
                               headers={"Authorization": f"Bearer {tok}"})
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            items = json.load(resp).get("items", [])
    except urllib.error.HTTPError:
        return "unknown"
    return (items[0].get("processingDetails") or {}).get("processingStatus", "unknown") if items else "unknown"


def wait_processed(status, timeout=900, every=20, sleep=None):
    """Poll status() until "succeeded" or "failed"/"terminated", or timeout seconds pass. Returns the last status."""
    import time
    sleep = sleep or time.sleep
    waited, st = 0, status()
    while st not in ("succeeded", "failed", "terminated") and waited < timeout:
        sleep(every); waited += every; st = status()
    return st


if __name__ == "__main__":
    main()
