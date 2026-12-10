#!/usr/bin/env python3
"""Cross-post one LITMUS Short to all platforms that are pending in the ledger.

Runs crosspost_pending.py to find what needs posting, then calls each platform's script.
Updates the ledger after each successful post. Skips Instagram (no account yet).

Usage: crosspost_all.py <final.mp4> <caption.txt> <video_id> <ledger.json>
       crosspost_all.py --pending-only <ledger.json>   (just list what's missing)

Env: all platform env vars (FB_PAGE_TOKEN, X_CLIENT_ID/CLIENT_SECRET/ACCESS_TOKEN/REFRESH_TOKEN,
     TIKTOK_ACCESS_TOKEN or TIKTOK_REFRESH_TOKEN + client creds).
Prints a summary line per platform. Stdlib only.
"""
import json, os, subprocess, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {
    "facebook": os.path.join(TOOLS, "crosspost_facebook.py"),
    "x": os.path.join(TOOLS, "crosspost_x.py"),
    "tiktok": os.path.join(TOOLS, "crosspost_tiktok.py"),
}
SKIP = {"instagram"}  # no account exists yet


def die(msg):
    sys.exit(f"crosspost_all: {msg}")


def run_one(platform, video, caption_file):
    script = SCRIPTS.get(platform)
    if not script or not os.path.exists(script):
        return {"error": f"no script for {platform}"}
    try:
        r = subprocess.run(
            [sys.executable, script, video, caption_file],
            capture_output=True, text=True, timeout=600,
        )
        if r.returncode != 0:
            return {"error": r.stderr.strip() or f"exit {r.returncode}"}
        return json.loads(r.stdout.strip())
    except Exception as e:
        return {"error": str(e)}


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--pending-only":
        r = subprocess.run([sys.executable, os.path.join(TOOLS, "crosspost_pending.py"), sys.argv[2]],
                           capture_output=True, text=True)
        print(r.stdout.strip())
        return

    if len(sys.argv) != 5:
        die("usage: crosspost_all.py <final.mp4> <caption.txt> <video_id> <ledger.json>")

    video, caption_file, video_id, ledger_path = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

    if not os.path.exists(video):
        die(f"video not found: {video}")
    if not os.path.exists(caption_file):
        die(f"caption not found: {caption_file}")

    ledger = json.load(open(ledger_path)) if os.path.exists(ledger_path) else {}
    entry = ledger.setdefault(video_id, {})

    results = {}
    for platform in ("facebook", "x", "tiktok"):
        if platform in SKIP:
            results[platform] = {"skipped": "no account"}
            continue
        if "url" in entry.get(platform, {}):
            results[platform] = {"skipped": "already posted"}
            continue

        envs_needed = {
            "facebook": ["FB_PAGE_TOKEN"],
            "x": ["X_CLIENT_ID", "X_CLIENT_SECRET", "X_ACCESS_TOKEN"],
            "tiktok": ["TIKTOK_ACCESS_TOKEN"],
        }
        missing = [v for v in envs_needed.get(platform, []) if not os.environ.get(v)]
        if missing:
            results[platform] = {"skipped": f"missing env: {', '.join(missing)}"}
            entry[platform] = {"error": f"missing env: {', '.join(missing)}"}
            continue

        print(f"→ {platform}...", file=sys.stderr)
        result = run_one(platform, video, caption_file)
        results[platform] = result

        if "error" not in result:
            entry[platform] = {"url": result.get("url", ""), "posted_at": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime())}
        else:
            entry[platform] = {"error": result["error"]}

    with open(ledger_path, "w") as f:
        json.dump(ledger, f, indent=2)
        f.write("\n")

    print(json.dumps({"video_id": video_id, "results": results}))


if __name__ == "__main__":
    main()
