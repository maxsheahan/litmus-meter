#!/usr/bin/env python3
"""The full Deep Dive video's A+ gate (Max 2026-12-23: both Deep Dive videos "gotta be A+++++ in your rubrics").

A+ = 60 of 60: every row of plugins/litmus/skills/headlines-video/rubric.md scored 2, each with its own evidence, on THESE
bytes, with the run's measured checks clean. The letter is worked out here from the scores; nobody types it. Before this,
the rubric stopped at A (55 of 60) and upload_youtube.py took the package's word that a grade existed.

  grade.py new   <video.mp4>   write grade.json beside the video, one blank row per rubric row, tied to these bytes
  grade.py check <video.mp4>   exit 0  A+
                               exit 1  graded, under A+: prints the ALERT line and the rows to lift. The cut still goes on
                                       Max's review page with its grade on it (videos_page.py prints it there); it does not upload
                               exit 2  no usable grade: missing, unfinished, or made on a different file

grade.json = {"video_sha256", "checks": "<checks.json, relative to grade.json>", "rows": {"1": {"row", "score": 0-2, "evidence"}, ...}}
upload_youtube.py refuses a "rubric": "deep-dive" package (or any "Daily Deep Dive" title) unless problems() is empty.
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUBRIC = os.path.join(HERE, "..", "..", "plugins", "litmus", "skills", "headlines-video", "rubric.md")
FROZEN_TARGET = 2.4  # rubric row 12 at a 2 (checks.FROZEN_TARGET; checks.py itself only fails the run over 3.0 s)
A_TOTAL, B_TOTAL = 55, 46


def rubric_rows(path=RUBRIC):
    """{"1": "Cold open", ...} from the rubric's scored table, so a row added there is a row graded here."""
    return dict(re.findall(r"^\| (\d+) \| ([^|]+?) \|", open(path, encoding="utf-8").read(), re.M))


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def grade_path(video):
    return os.path.join(os.path.dirname(os.path.abspath(video)), "grade.json")


def _checks_path(video, g):
    d = os.path.dirname(os.path.abspath(video))
    if g.get("checks"):
        return os.path.join(d, g["checks"])
    return next((p for p in (os.path.join(d, "work", "checks.json"), os.path.join(d, "checks.json")) if os.path.isfile(p)), None)


def assess(video):
    """{"letter", "total", "of", "low": [rows under 2], "invalid": [why there is no usable grade]}; letter is None when invalid."""
    rows, p, bad = rubric_rows(), grade_path(video), []
    out = {"letter": None, "total": 0, "of": 2 * len(rows), "low": [], "invalid": bad}
    if not os.path.isfile(p):
        bad.append(f"no grade.json beside {os.path.basename(video)}: run pipeline/headlines/grade.py new, then score every rubric row")
        return out
    try:
        g = json.load(open(p))
        got = g["rows"]
        assert isinstance(got, dict)
    except (ValueError, KeyError, TypeError, AssertionError):
        bad.append("grade.json is not readable as {video_sha256, rows}: run grade.py new")
        return out
    if g.get("video_sha256") != sha256(video):
        bad.append("grade.json was made on a different file than this video: grade the exact file that goes on the page and uploads")
    scores, seen = {}, {}
    for n, name in rows.items():
        r = got.get(n) if isinstance(got.get(n), dict) else {}
        s, ev = r.get("score"), str(r.get("evidence") or "").strip()
        if type(s) is not int or s not in (0, 1, 2):
            bad.append(f"row {n} {name}: no score of 0, 1 or 2")
            continue
        if len(ev.split()) < 3:
            bad.append(f"row {n} {name}: no evidence (say what you saw, and at what second)")
        elif ev.lower() in seen:
            bad.append(f"row {n} {name}: same evidence as row {seen[ev.lower()]}; each row is looked at on its own")
        seen.setdefault(ev.lower(), n)
        scores[n] = (s, ev)
    cp = _checks_path(video, g)
    try:
        ck = json.load(open(cp)) if cp else None
    except (OSError, ValueError):
        ck = None
    if not isinstance(ck, dict) or "longest_frozen" not in ck or "fails" not in ck:
        bad.append('no finished checks.json from run.py step 8 (looked beside the video and in work/; or name it in grade.json "checks")')
    else:
        if ck["fails"]:
            bad.append("run.py's own checks failed: " + "; ".join(map(str, ck["fails"])))
        if ck["longest_frozen"] > FROZEN_TARGET and scores.get("12", (0,))[0] == 2:  # the measurement outranks the reviewer
            scores["12"] = (1, f"measured: nothing moves for {ck['longest_frozen']} s from {ck.get('frozen_at')} s (a 2 needs {FROZEN_TARGET} s or less)")
    if bad:
        return out
    out["total"] = sum(s for s, _ in scores.values())
    out["low"] = [f"row {n} {rows[n]} {s}/2: {ev}" for n, (s, ev) in scores.items() if s < 2]
    zero = any(s == 0 for s, _ in scores.values())
    out["letter"] = ("A+" if not out["low"] else "A" if out["total"] >= A_TOTAL and not zero else
                     "B" if out["total"] >= B_TOTAL and not zero else "below B")
    return out


def label(video):
    """The grade as Max reads it on the videos page, or None when no grade was made for this file."""
    if not os.path.isfile(grade_path(video)):
        return None
    a = assess(video)
    if a["invalid"]:
        return "Not graded yet"
    return f"Grade {a['letter']} ({a['total']} of {a['of']})" + ("" if a["letter"] == "A+" else ", not the A+ you asked for: " + "; ".join(a["low"]))


def problems(video):
    """Why this file may not upload as a Deep Dive video; empty means A+."""
    a = assess(video)
    if a["invalid"]:
        return ["Deep Dive grade: " + x for x in a["invalid"]]
    if a["letter"] != "A+":
        return [f"Deep Dive grade is {a['letter']} ({a['total']}/{a['of']}), needs A+, every row a 2 (Max 2026-12-23): " + "; ".join(a["low"])]
    return []


def new(video):
    p, d = grade_path(video), os.path.dirname(os.path.abspath(video))
    old = {}
    if os.path.isfile(p):
        try:
            old = json.load(open(p))
        except ValueError:
            pass
        if old.get("video_sha256") == sha256(video):
            sys.exit(f"grade: {p} already grades this file; edit its rows")
        os.replace(p, p[:-5] + f"-{str(old.get('video_sha256'))[:8]}.json")  # the earlier cut's grade is kept, never overwritten
    g = {"video_sha256": sha256(video), "rows": {n: {"row": name, "score": None, "evidence": ""} for n, name in rubric_rows().items()}}
    cp = _checks_path(video, {})
    if cp or old.get("checks"):
        g["checks"] = os.path.relpath(cp, d) if cp else old["checks"]
    json.dump(g, open(p, "w"), indent=1, ensure_ascii=False)
    print(f"grade: wrote {p}: score each row 0, 1 or 2 with evidence, then grade.py check")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("new", "check") or not os.path.isfile(sys.argv[2]):
        print(__doc__); sys.exit(2)
    video = sys.argv[2]
    if sys.argv[1] == "new":
        return new(video)
    a = assess(video)
    if a["invalid"]:
        print("grade: NOT GRADED\n  " + "\n  ".join(a["invalid"])); sys.exit(2)
    if a["letter"] == "A+":
        print(f"grade: PASS A+ ({a['total']}/{a['of']})"); return
    print(f"ALERT Deep Dive video: full video graded {a['letter']} ({a['total']} of {a['of']}), not A+, so it is on the page and not uploaded\n  "
          + "\n  ".join(a["low"]))
    sys.exit(1)


if __name__ == "__main__":
    main()
