#!/usr/bin/env python3
"""The headlines video (spine hook then Just the facts; legacy ONE <NOUN>. <COUNT> HEADLINES.) in one command. Claude writes production.json and looks at the
stills; every step here is a script, and each one stops the run when it fails (Max approved this outline 2026-12-16).

Usage: python3 run.py <production.json> --work <dir> --review <dir> [--fonts <fontsource-dir>] [--private <litmus-private>] [--from N]
  1  check_production.py   the file's own rules (title words, sign-off, rulings, cues)
  2  page                  production.page.html, or a fresh build of the LIVE Deep Dive (litmus-private:
                           live-snapshot.mjs --full, then deep-dive-standalone.mjs <page.date>)
     check_production.py   again, against the page: count = outlets, headlines/heat/phrases/quotes word for word
  3  capture.mjs           the page's graphics with the video stylesheet
  4  footage.py audio      (when production.footage is used) each sound clip cut, levelled and heard whole
     voice.py              the anchor's lines (cached by text: unchanged lines are never re-billed)
  5-6 plan.py              beat grid, cues, fixed closing beat, sign-off
  6  footage.py frames     the footage pictures for the timeline
  7  render.mjs            (silent video in cached 5 s pieces: a re-run redraws only pieces whose picture changed, never the whole body) thumbnail (thumb_card), opening layers, safe-box checks, silent video
  8  checks.py             mix + blank / frozen (scans only the pieces redrawn this run) / first word / tail / loudness / sign-off / thumbnail = opening
  8b cold_open.py          3-5 s of public footage (or a still with a quote card) before the hook; the theme starts once after it
  9  review.py             the review page with the exact thumbnail that uploads
Uploading is not a step: it waits for Max's word, and the thumbnail uploads from <work>/thumb.jpg (a local path).
"""
import fcntl, json, os, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import footage  # noqa: E402
FONTS = os.path.join(HERE, "..", "longform", "ref-2026-12-07", "build", "fonts")


def _bed():
    sys.path.insert(0, HERE); import checks; return checks.BED


BED = _bed()


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def step(n, label, cmd, start):
    if n < start:
        return
    t = time.time()
    print(f"== {n} {label}", flush=True)
    r = subprocess.run(cmd)
    if r.returncode:
        sys.exit(f"run: step {n} ({label}) failed; fix it and re-run with --from {n}")
    print(f"   {label}: ok ({time.time() - t:.0f} s)", flush=True)


def only_run(work):
    """Hold the work folder (2027-01-01: two renders in one folder at once broke each other). Freed when this run ends, however it ends."""
    f = open(os.path.join(work, ".run.lock"), "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit(f"run: another run is using {work}; stop it or let it finish first")
    return f


def main():
    if len(sys.argv) < 2 or "--work" not in sys.argv or "--review" not in sys.argv:
        print(__doc__); sys.exit(2)
    prod_p = os.path.abspath(sys.argv[1]); work = os.path.abspath(arg("--work")); review = os.path.abspath(arg("--review"))
    fonts = os.path.abspath(arg("--fonts", FONTS)); start = float(arg("--from", 1))
    os.makedirs(work, exist_ok=True)
    held = only_run(work)  # noqa: F841
    prod = json.load(open(prod_p))
    py, node = sys.executable, "node"
    page = os.path.join(work, "page.html")
    step(1, "check the production file", [py, os.path.join(HERE, "check_production.py"), prod_p], start)
    pg = prod.get("page", {})
    priv = os.path.abspath(arg("--private", pg.get("private", os.path.expanduser("~/litmus-private"))))
    if start <= 2:
        if pg.get("html"):
            src = pg["html"] if os.path.isabs(pg["html"]) else os.path.join(os.path.dirname(prod_p), pg["html"])
            shutil.copyfile(src, page)
            print(f"== 2 page: {src}")
        else:
            snap = os.path.join(work, "live.json")
            step(2, "snapshot the live edition", [node, os.path.join(priv, "scripts", "live-snapshot.mjs"), snap, "--full"], 2)
            step(2, "build the Deep Dive page", [node, os.path.join(priv, "scripts", "deep-dive-standalone.mjs"), pg["date"], snap, page], 2)
        step(2, "check against the page", [py, os.path.join(HERE, "check_production.py"), prod_p, "--page", page] + (["--private", priv] if os.path.isdir(priv) else []), 2)
    step(3, "capture the page graphics", [node, os.path.join(HERE, "capture.mjs"), prod_p, page, os.path.join(work, "assets")], start)
    if footage.used(prod):  # Max 12-23: real footage returns through the middle
        step(4, "footage: fetch, cut and hear the sound clips", [py, os.path.join(HERE, "footage.py"), "audio", prod_p, work], start)
    step(4, "voice", [py, os.path.join(HERE, "voice.py"), prod_p, work], start)
    step(5, "beat grid and closing beat", [py, os.path.join(HERE, "plan.py"), prod_p, work], start)
    if footage.used(prod):
        step(6, "footage: cut the pictures", [py, os.path.join(HERE, "footage.py"), "frames", work], start)
    step(7, "render", [node, os.path.join(HERE, "render.mjs"), prod_p, work, fonts], start)
    step(8, "mix and checks", [py, os.path.join(HERE, "checks.py"), work], start)
    step(8.5, "cold open (clip or still, then the theme once; fails when production.json has no cold_open block)", [py, os.path.join(HERE, "cold_open.py"), work, prod_p, "--bed", BED], start)
    step(9, "review page", [py, os.path.join(HERE, "review.py"), prod_p, work, review], start)
    print(json.dumps({"review": os.path.join(review, "index.html"), "upload_video": os.path.join(work, "final.mp4"),
                      "upload_thumbnail": os.path.join(work, "thumb.jpg")}))


if __name__ == "__main__":
    main()
