#!/usr/bin/env python3
"""Write CROSSPOST.json for one uploaded LITMUS video and say, loudly, whether the cloud can cross-post it.

Max, 2026-12-13: "Cross post always": every video (daily Short, deep dive, countdown or other compilation, long form)
goes to X and the Facebook Page once it is Public on YouTube, without him asking. Each recipe runs this right after
its YouTube upload and commits CROSSPOST.json with the run folder; the hourly watcher (crosspost_due.py) finds the
record over git (find_runs.py) and posts once the video is Public.

  python3 crosspost_record.py <run-dir> [--id <video_id>] [--video final.mp4] [--kind short|long]

The id comes from --id or <run-dir>/upload.json. The words come from package.json social_text (social_text.py rules).
Exit 0: recorded, and X and Facebook keys are present here.
Exit 2: recorded, but keys are missing: the printed ALERT line goes in REPORT.md and the run's final message
        (never a silent skip). The video waits in the watcher's ledger until the keys exist.
Exit 1: not recorded (no id, no words, bad words).
TikTok and Instagram are by hand (no cloud route); the record says so.
"""
import argparse, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_text import check  # noqa: E402

ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
FB_REEL_MAX_S = 90      # Reels Publishing API: 3 to 90 s (developers.facebook.com/docs/video-api/guides/reels-publishing)
X_VIDEO_MAX_S = 140     # Max's X cap, 2:20 (WORKFLOW rules); longer goes as a link post
GIT_MAX_BYTES = 50 * 1024 * 1024  # files this size or larger are not committed, so the cloud cannot fetch them


def seconds_of(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True, check=True).stdout.strip()
        return round(float(out), 1)
    except (OSError, subprocess.CalledProcessError, ValueError):
        return None


def routes(kind, seconds, has_video):
    """How each cloud platform posts this video: video, reel, or link (text plus the YouTube link)."""
    fb = "link"
    if has_video:
        fb = "reel" if kind == "short" and seconds is not None and seconds <= FB_REEL_MAX_S else "video"
    x = "video" if has_video and seconds is not None and seconds <= X_VIDEO_MAX_S else "link"
    return {"facebook": fb, "x": x}


def keys_missing(env):
    missing = []
    if not (env.get("FB_PAGE_TOKEN") or env.get("FB_CROSSPOST") == "1"):
        missing.append("facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token)")
    xk = [k for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET") if not env.get(k)]
    if xk:
        missing.append("x (" + ", ".join(xk) + ")")
    return missing


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--id")
    ap.add_argument("--video", default="final.mp4")
    ap.add_argument("--kind", choices=("short", "long"), default="short")
    a = ap.parse_args(argv)
    vid = a.id
    up = os.path.join(a.run_dir, "upload.json")
    if not vid and os.path.exists(up):
        try:
            last = json.loads(open(up).read().strip().splitlines()[-1])
            vid = last.get("id") or last.get("video_id")
        except (ValueError, IndexError):
            vid = None
    if not vid or not ID_RE.match(vid):
        sys.exit("crosspost_record: no YouTube video id (pass --id or keep upload.json in the run folder)")
    pkg = os.path.join(a.run_dir, "package.json")
    text = json.load(open(pkg)).get("social_text", "") if os.path.exists(pkg) else ""
    problems = check(text) if text.strip() else ["package.json has no social_text"]
    if problems:
        sys.exit("crosspost_record: cannot cross-post without proper words: " + "; ".join(problems))
    vpath = os.path.join(a.run_dir, a.video)
    has_video = os.path.exists(vpath) and os.path.getsize(vpath) < GIT_MAX_BYTES
    seconds = seconds_of(vpath) if os.path.exists(vpath) else None
    rec = {"video_id": vid, "kind": a.kind, "video": a.video if has_video else None, "seconds": seconds,
           "routes": routes(a.kind, seconds, has_video), "by_hand": ["tiktok", "instagram"]}
    with open(os.path.join(a.run_dir, "CROSSPOST.json"), "w") as f:
        json.dump(rec, f, indent=1)
    missing = keys_missing(os.environ)
    print(json.dumps({**rec, "keys_missing": missing}))
    if os.path.exists(vpath) and not has_video:
        print(f"NOTE: {a.video} is 50 MB or more and is not committed; X and Facebook get a link post", file=sys.stderr)
    if missing:
        print(f"ALERT: cross-post keys missing for {'; '.join(missing)}. {vid} is recorded and will NOT reach X or "
              f"Facebook until Max adds them; TikTok is by hand.", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
