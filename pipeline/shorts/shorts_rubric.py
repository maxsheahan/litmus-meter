#!/usr/bin/env python3
"""Graded rubric for LITMUS Shorts (Max 2026-12-17: "The deep dive has a rubric and a grade. It has to reach an A to get
published. Do we have anything like this for these shorts?" Until now: only check_short pass/fail items).

20 rows x 2 points = 40. A = 36+ with no zero and every row measured. Only an A reaches Max, and upload_youtube.py refuses a
video whose rubric.json is not an A for those exact bytes. 17 rows are scripted ([S]); 3 are judged ([J]) by a BLIND subagent
that gets judge-packet.md (transcript, cover, caption, title; never REPORT.md or the builder's notes) and writes judged.json.
A row whose evidence is missing is NOT MEASURED and scores 0: the grader never gives credit for a file it could not read.

Usage:
  shorts_rubric.py <run-dir> [--fonts DIR] [--judged FILE] [--out DIR] [--packet] [--check-inputs]
    <run-dir> holds final.mp4, REPORT.md, caption.txt, thumb.jpg, thumb-tiktok.jpg (+ .stamp.json), package.json and either
    a run/ folder or the files themselves: dash-spec.json, spec-v1.json, check-spotlight.json, end-data.json, thumb.json.
    --fonts   fontsource dir ($F from pipeline/setup.sh); runs scripts/shorts/caption-qa.mjs for rows 6-8
    --packet  write judge-packet.md for the blind judge and stop (rows 9, 18, 19, 20 plus the cover and body still paths: one judge pass)
    --check-inputs  list every input file the grade reads that is missing, up front, and stop (exit 1 if any; Massie Short 2026-12-19:
              rows failed late for thumb-tiktok.jpg, REPORT.md and host-ref.jpg / guest-ref.jpg of a host who is not Warren)
  writes rubric.json + RUBRIC.md in --out (default: the run dir). Exit 0 only for an A.
Plugin doc: plugins/litmus/skills/shorts/rubric.md (rows, one-shots, anti-patterns).
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, "..", "tools")
sys.path.insert(0, TOOLS)

VERSION = "shorts-rubric/1"
A_MIN = 36
SAFE = (60, 860, 270, 1500)              # TikTok house box (pipeline/analysis/safe-areas/profiles.json house_box)
INTRO_MIN = 1.32                          # two beats of the theme before any voice (Max 2026-12-16)
MAX_HASHTAGS = 5                          # TikTok caption (headlines check_production uses the same ceiling)
LEN_A, LEN_B = 105.0, 120.0               # seconds: a proposed ceiling set from the 97-107 s Warren cuts, not a Max ruling; one constant to change
OPEN_DIFF_A, OPEN_DIFF_B = 10.0, 25.0     # mean gray difference, opening frame vs thumb.jpg (0-255, 108x192)
BAND_FILL = 90                            # quarter-size ink pixels outside the box that count a frame as spilling
BANNED = ("accurate", "calibrated", "unproven")   # tagline rule (producer.md)
DASHES = ("\u2014", "\u2013")

ROWS = [
    (1, "intro", "Two beats of theme, then the story", "S"),
    (2, "open_frame", "Opening frame is the thumbnail design", "S"),
    (3, "thumb_file", "Thumbnail is the exact file that uploads", "S"),
    (4, "tiktok_cover", "TikTok cover is that thumbnail inside the 3:4 TikTok keeps", "S"),
    (5, "safe_box", "Everything read sits inside the TikTok box", "S"),
    (6, "captions", "Captions fill two lines, then page; none clipped", "S"),
    (7, "blank_band", "No blank band under the captions", "S"),
    (8, "underlines", "Underlines are solid and land on the played words", "S"),
    (9, "speaker_turns", "Speaker turns match the audio", "S"),
    (10, "question", "The whole question is shown, with its context", "S"),
    (11, "labels", "Cover, body, end and caption give the same count", "S"),
    (12, "facts", "Just the facts card leads (who is who, sourced)", "S"),
    (13, "caption_txt", "caption.txt: litmusreport link, at most 5 hashtags, clean words, a punchline first line", "S"),
    (14, "title", "Title names the people (and the outlet on a friendly) and carries their own line", "S"),
    (15, "audio_length", "Loudness, music tail, length", "S"),
    (16, "end_screen", "End screen readable, on the beat, litmusreport.com", "S"),
    (17, "gates", "Every gate ran and is recorded", "S"),
    (18, "cut_end", "The cut ends on a whole sentence that lands the point", "J"),
    (19, "accuracy", "Names, quotes and framing are accurate and fair", "J"),
    (20, "hook", "A cold viewer gets it: question, dodge, payoff", "J"),
]
KIND = {k: v for k, _, _, v in ROWS}


class Missing(Exception):
    """Evidence this row needs is not in the run folder: the row is NOT MEASURED and scores 0."""


# ---------------------------------------------------------------------------------------------------------------------
class Ctx:
    """Everything a row may read. Tests build one over plain dicts; the CLI builds it over a run folder."""

    def __init__(self, d, fonts=None, judged=None):
        self.dir = d
        self.run = os.path.join(d, "run") if os.path.isdir(os.path.join(d, "run")) else d
        self.fonts = fonts or os.environ.get("F")
        self._judged = judged
        self.cache = {}

    def path(self, name, run=False):
        bases = (self.run, self.dir) if run else (self.dir, self.run)
        for base in bases + (os.path.join(self.dir, "out"),):
            p = os.path.join(base, name)
            if os.path.isfile(p):
                return p
        return None

    def need(self, name, run=False):
        p = self.path(name, run)
        if not p:
            raise Missing(f"{name} is not in the run folder")
        return p

    def json(self, name, run=True, required=True):
        key = ("j", name)
        if key not in self.cache:
            p = self.path(name, run)
            self.cache[key] = json.load(open(p)) if p else None
        if self.cache[key] is None and required:
            raise Missing(f"{name} is not in the run folder")
        return self.cache[key]

    def text(self, name, run=False, required=True):
        p = self.path(name, run)
        if not p:
            if required:
                raise Missing(f"{name} is not in the run folder")
            return None
        return open(p, encoding="utf8", errors="replace").read()

    # ---- spotlight items
    def spot(self):
        cs = self.json("check-spotlight.json")
        return {i["item"]: i for i in cs["items"]}

    def intro_secs(self):
        m = re.search(r"intro ([\d.]+)", self.spot()["S1"]["note"])
        if not m:
            raise Missing("check-spotlight S1 does not state the intro length")
        return float(m.group(1))

    def cold_secs(self):
        """Seconds of cold open before the intro (Max 12-19: interview Shorts open on the source footage); 0.0 when S1 states none."""
        m = re.search(r"cold open ([\d.]+)", self.spot()["S1"]["note"])
        return float(m.group(1)) if m else 0.0

    def lead_secs(self):
        """Where the body starts in final.mp4: cold open + intro."""
        return self.cold_secs() + self.intro_secs()

    def body_close(self):
        m = re.search(r"body close ([\d.]+)", self.spot()["S1"]["note"])
        if not m:
            raise Missing("check-spotlight S1 does not state the body length")
        return float(m.group(1))

    def duration(self):
        if "dur" not in self.cache:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", self.need("final.mp4")],
                                 capture_output=True, text=True).stdout.strip()
            self.cache["dur"] = float(out)
        return self.cache["dur"]

    # ---- pixels and audio (overridden in tests)
    def frame(self, t):
        """RGB frame at t seconds of final.mp4, 270x480, as an int array."""
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", self.need("final.mp4"), "-frames:v", "1", "-vf", "scale=270:480",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(raw) < 270 * 480 * 3:
            raise Missing(f"no frame at {t} s")
        return np.frombuffer(raw, np.uint8).reshape(480, 270, 3).astype(int)

    def body_frames(self, t0, t1, step=1.0):
        import numpy as np
        out, t = [], t0
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", self.need("final.mp4"), "-vf",
                              f"fps={1.0 / step},scale=270:480", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        n = 270 * 480 * 3
        for i in range(len(raw) // n):
            out.append((t0 + i * step, np.frombuffer(raw[i * n:(i + 1) * n], np.uint8).reshape(480, 270, 3).astype(int)))
        return out

    def audio(self):
        import numpy as np
        if "audio" not in self.cache:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", self.need("final.mp4"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                 capture_output=True).stdout
            self.cache["audio"] = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        return self.cache["audio"]

    def audio_wav(self):
        """final.mp4's audio as int16 (the scale check_turns.py reads from a wav)."""
        import numpy as np
        return (self.audio() * 32768).astype(np.int16)

    def image(self, name, size=None):
        from PIL import Image
        im = Image.open(self.need(name)).convert("RGB")
        return im if size is None else im.resize(size)

    def caption_qa(self):
        """scripts/shorts/caption-qa.mjs on the dash spec: run it when fonts are known, else read a saved caption-qa.json."""
        if "cqa" not in self.cache:
            saved = self.path("caption-qa.json", run=True)
            spec = self.path("dash-spec.json", run=True)
            if self.fonts and spec:
                out = os.path.join(self.run, "caption-qa.json")
                subprocess.run(["node", os.path.join(HERE, "..", "..", "scripts", "shorts", "caption-qa.mjs"), spec, self.fonts, out],
                               capture_output=True, text=True)
                saved = out if os.path.isfile(out) else saved
            if not saved:
                raise Missing("caption-qa.json is missing (run with --fonts so caption-qa.mjs can measure the real template)")
            self.cache["cqa"] = json.load(open(saved))
        return self.cache["cqa"]

    def judged(self):
        if self._judged is not None:
            return self._judged
        p = self.path("judged.json")
        return json.load(open(p)) if p else None


# ---------------------------------------------------------------------------------------------------------------------
def r1_intro(c):
    s = c.spot()
    secs = c.intro_secs()
    bad = [k for k in ("S1", "S2", "S4") if s.get(k, {}).get("verdict") != "PASS"]
    if secs < INTRO_MIN:
        return 0, f"the intro is {secs:.2f} s, under the {INTRO_MIN} s of theme before any voice"
    if bad:
        return 0, f"check_spotlight {', '.join(bad)} not PASS (bed under the intro not the Straight bed from file 0, or parts out of order)"
    s10 = s.get("S10")
    if s10 and s10.get("verdict") != "PASS":     # Max 12-19: an interview Short opens on a 3-5 s cold open (check_spotlight S10)
        return 0, "no valid cold open: " + s10.get("note", "check_spotlight S10 FAIL")
    cold = f" after a {c.cold_secs():.1f} s cold open" if s10 else ""
    return 2, f"intro {secs:.2f} s on the Straight bed{cold} (S1, S2, S4 PASS)"


def r2_open_frame(c):
    import numpy as np
    a = c.frame(0.0).mean(2)
    b = np.asarray(c.image("thumb.jpg", (270, 480))).astype(int).mean(2)
    d = float(np.abs(a - b).mean())
    if d < OPEN_DIFF_A:
        return 2, f"frame 0 equals thumb.jpg (mean difference {d:.1f})"
    if d < OPEN_DIFF_B:
        return 1, f"frame 0 is close to thumb.jpg but not it (mean difference {d:.1f})"
    return 0, f"frame 0 is not the thumbnail design (mean difference {d:.1f}); run thumb_open.py"


def r3_thumb_file(c):
    from thumb_gate import check_thumb
    p = c.need("thumb.jpg")
    if not c.path("thumb.jpg.stamp.json"):
        raise Missing("thumb.jpg.stamp.json is missing: nothing proves thumb_card.mjs drew this exact file")
    bad = check_thumb(p)
    if bad and os.path.abspath(c.dir).startswith("/mnt/project-files"):
        # the project-files mount rewrites JPEG bytes, so a sha256 mismatch here proves nothing about the file thumb_card drew
        raise Missing("graded from /mnt/project-files, which rewrites JPEG bytes: grade the local run folder (producer.md step 11b) before it is copied there")
    if bad:
        return 0, "; ".join(bad)
    return 2, "thumb.jpg matches its thumb_card.mjs stamp (sha256) and a current layout"


def r4_cover(c):
    import numpy as np
    cov = c.image("thumb-tiktok.jpg")
    if cov.size != (1080, 1920):
        return 0, f"thumb-tiktok.jpg is {cov.size[0]}x{cov.size[1]}, not 1080x1920"
    th = c.image("thumb.jpg", (810, 1440))
    inner = np.asarray(cov.crop((135, 240, 945, 1680))).astype(int)
    d = float(np.abs(inner - np.asarray(th).astype(int)).mean())
    st = c.path("thumb-tiktok.jpg.stamp.json") or c.path("thumb.jpg.stamp.json")
    if d > 14:
        return 0, f"the cover's centre is not the thumbnail that uploads (mean difference {d:.1f}): TikTok would show a different card"
    if not st:
        return 1, f"cover centre equals the thumbnail shrunk into the 3:4 box (difference {d:.1f}); no stamp to prove thumb_card drew it"
    return 2, f"cover centre 810x1440 equals the uploaded thumbnail (difference {d:.1f}): face, name and words sit inside the 3:4 TikTok keeps"


def r5_safe_box(c):
    import numpy as np
    t0, t1 = c.lead_secs(), c.lead_secs() + c.body_close()
    x0, x1, y0, y1 = (v // 4 for v in SAFE)
    worst, bad = 0, []
    frames = c.body_frames(t0 + 0.5, t1 - 0.5, 1.0)
    if not frames:
        raise Missing("no body frames to scan")
    for t, f in frames:
        bg = np.median(f.reshape(-1, 3), axis=0)
        ink = np.abs(f - bg).sum(2) > 90
        ink[y0:y1, x0:x1] = False
        n = int(ink.sum())
        worst = max(worst, n)
        if n > BAND_FILL:
            bad.append(round(t, 1))
    if bad:
        return 0, f"ink outside x {SAFE[0]}-{SAFE[1]}, y {SAFE[2]}-{SAFE[3]} in the body at {bad[:6]} s (worst {worst} px at quarter size)"
    return 2, f"{len(frames)} body frames scanned once a second: nothing drawn outside the TikTok box (intro and end are gated by their renderers)"


def _cqa_fails(c, kinds):
    q = c.caption_qa()
    return q, [f for f in q["fails"] if f["kind"] in kinds]


def r6_captions(c):
    import punct
    pp = punct.problems(c.json("dash-spec.json")["pages"])
    if pp:  # Max 2026-12-17: "we need accurate punctuation. Periods, question marks, all that stuff."
        return 0, f"{len(pp)} caption punctuation problem(s), first: {pp[0]}"
    q, f = _cqa_fails(c, ("fill", "clipped"))
    if f:
        return 0, f"{len(f)} caption pages wrong, first at {f[0]['t']} s: {f[0]['why']}"
    return 2, f"{q['pages']} caption pages measured in the real template: each fills two lines before it pages, none needs a third; every turn ends in . ? or ! and questions carry their question mark"


def r7_band(c):
    q, f = _cqa_fails(c, ("band",))
    if f:
        return 0, f"{len(f)} frames with a blank band, first at {f[0]['t']} s: {f[0]['why']}"
    return 2, "no blank band under host or guest captions"


def r8_underlines(c):
    q, f = _cqa_fails(c, ("solid",))
    if f:
        return 0, f"{len(f)} underlines are not solid, first at {f[0]['t']} s: {f[0]['why']}"
    played = 0
    try:
        sp = c.json("spec-v1.json")
        played = sum(1 for l in sp.get("lines", []) if l.get("call") in ("overplaying", "downplaying"))
    except Missing:
        pass
    if played and not q["underlines"]:
        return 0, f"{played} played up/down lines and no underline anywhere (marks never reached the video)"
    return 2, f"{q['solid']} of {q['underlines']} sampled underlines are solid"


PANE = (800, 450, 60, 442)   # the footage window of the dash2 template (template-dash2.html T.voice.video: x 60, y 442, w 800, h 450)


def _video_pane(path):
    """check_turns looks for the host's teal blazer as a share of the frame. The finished 1080x1920 file shows the footage in a small
    window under the page, so the blazer never reaches 3% of the whole frame and every host page read as 'host not on screen'
    (Cantor v6b, 2026-12-17: 20 false contradictions). Crop to the window first."""
    import tempfile
    out = os.path.join(tempfile.mkdtemp(prefix="pane-"), "pane.mp4")
    w, h, x, y = PANE
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-an", "-vf", f"crop={w}:{h}:{x}:{y},scale=320:-2",
                        "-c:v", "libx264", "-preset", "ultrafast", "-crf", "28", out], capture_output=True)
    return out if r.returncode == 0 and os.path.exists(out) else path


def _judge9(c):
    j = c.judged()
    r = j and (j.get("rows") or {}).get("9")
    if r and j.get("blind") is True and r.get("score") == 2 and len((r.get("evidence") or "").strip()) >= 40:
        return r
    return None


def r9_turns(c):
    """Speaker turns, judged by word times plus footage (check_turns.py), never by pitch alone: a guest's emphatic speech lifts his
    pitch (Bessent 76.8-79.2 s is Lutnick), so a pitch match is advisory. A page whose footage contradicts its label is 0 (the
    camera follows the speaker); a boundary with no pitch jump and no footage proof is 1 until a blind judge confirms it."""
    import check_turns as ct, copy
    d = c.json("dash-spec.json")
    off = c.lead_secs()
    spec = copy.deepcopy(d)
    for p in spec["pages"]:
        p["t0"] += off
        p["t1"] += off
    hr, gr = os.path.join(c.dir, "host-ref.jpg"), os.path.join(c.dir, "guest-ref.jpg")
    refs = {"host": hr, "guest": gr} if os.path.exists(hr) and os.path.exists(gr) else None   # a host who is not Warren: frames of each person
    vid = _video_pane(c.need("final.mp4"))
    bad = ct.check_footage(spec, vid, refs) if refs else ct.check_footage(spec, vid)
    j9 = _judge9(c)
    if bad and j9 and j9.get("cutaway") is True:
        # Massie 12-19 (lesson 25): podcast cameras cut to the listener. The blind judge confirmed the labels match the transcript turns
        # and that the footage shows a listener cutaway, so the footage check is not a contradiction.
        return 2, "blind judge confirms labels match the transcript turns; %d footage page(s) are listener cutaways, not contradictions: %s" % (len(bad), j9["evidence"].strip())
    if bad:
        b = bad[0]
        return 0, (f"{len(bad)} caption page(s) contradict the footage: {b['t0'] - off:.1f}-{b['t1'] - off:.1f} s is labelled {b['label']} "
                   f"but the host is on screen in {b['host_on_screen']:.0%} of its frames ('{b['text']}')")
    review, unsure = ct.check(spec, c.audio_wav(), 16000)
    if not review:
        return 2, f"every speaker change has a pitch jump of 30+ Hz and no page contradicts the footage ({len(unsure)} boundaries too quiet to read)"
    r = _judge9(c)
    if r:
        return 2, "blind judge confirms the turns: " + r["evidence"].strip()
    t = ", ".join(f"{x['t'] - off:.1f} s" for x in review[:4])
    return 1, f"footage contradicts nothing, but no pitch jump at the speaker change(s) at {t}: unproven until a blind judge confirms them (row 9 in judged.json)"


def r10_question(c):
    d = c.json("dash-spec.json")
    s = c.spot()
    pages = d["pages"]
    host = [p for p in pages if p["role"] != "guest"]
    first_guest = next((p for p in pages if p["role"] == "guest"), None)
    if not host or not first_guest:
        return 0, "the cut has no host question before the answer"
    if pages[0]["role"] == "guest" or pages[0]["t0"] > 0.6:
        return 0, f"the cut does not open on the question (first caption at {pages[0]['t0']:.1f} s, speaker {pages[0]['speaker']})"
    lead = [p for p in pages if p["t0"] < first_guest["t0"] and p["role"] != "guest"]
    gaps = [b["t0"] - a["t1"] for a, b in zip(lead, lead[1:]) if b["t0"] - a["t1"] > 1.2]
    if gaps:
        return 0, f"the question has a {max(gaps):.1f} s hole in its captions: part of it was cut"
    first_word = lead[0]["words"][0]["w"]
    if not first_word[:1].isupper():
        return 0, f"the question starts mid-sentence ('{first_word}')"
    n = sum(len(p["words"]) for p in lead)
    q_intro = s.get("S3", {}).get("verdict") == "PASS"
    ctx = bool((d.get("interview") or {}).get("background"))
    if not q_intro:
        return 0, "the question is not on the intro screen (check_spotlight S3)"
    if not ctx:
        return 1, f"the whole {n}-word question plays, but the cut carries no background line saying what came just before"
    return 2, f"the whole {n}-word question plays from 0.0 s under the host, its closing line is on the intro, and the background is carried"


def _nums_caption(t):
    """(n, m, direction, heat) from the first 'N of M ... up/down' in a caption text."""
    m = re.search(r"(\d+)\s+of\s+(\d+)\s+(?:scored\s+)?(?:claims|lines)?\s*(?:were\s+|was\s+)?(?:played\s+(?:it\s+)?|made\s+)?(up|down|bigger|smaller|inflated)", t, re.I)
    if not m:
        return None
    word = m.group(3).lower()
    return int(m.group(1)), int(m.group(2)), "up" if word in ("up", "bigger", "inflated") else "down"


def body_tally(dash):
    """The dashboard's own counters at the last frame (template-dash2.html tally()): down, up, straight per unit."""
    if dash.get("tally"):  # spec.tally = the meter's own counts (dashboard --meter-spec): the template shows these
        t = dash["tally"][-1]
        return {"down": t["down"], "up": t["up"], "straight": t["straight"]}
    seen = {}
    for e in dash["timeline"]:
        g = e.get("guest")
        if not g or not g.get("ph") or not g.get("emphasis") or g["emphasis"].get("pending") or not g["ph"].get("unit"):
            continue
        d = g["emphasis"]["direction"]
        if d in ("downplay", "overplay", "neutral"):
            seen[g["ph"]["unit"]] = d
    return {"down": sum(v == "downplay" for v in seen.values()), "up": sum(v == "overplay" for v in seen.values()),
            "straight": sum(v == "neutral" for v in seen.values())}


def r11_labels(c):
    got, notes = {}, []
    sp = c.json("spec-v1.json")
    calls = [l.get("call") for l in sp.get("lines", []) if l.get("call")]
    got["meter"] = {"up": calls.count("overplaying"), "down": calls.count("downplaying")}
    cap = c.text("caption.txt", required=False)
    if cap:
        n = _nums_caption(cap.split("--- YouTube")[0])
        if n:
            got["caption.txt"] = {"up": n[0], "down": None} if n[2] == "up" else {"up": None, "down": n[0]}
    d = c.json("dash-spec.json", required=False)
    if d:
        t = body_tally(d)
        got["body tally"] = {"up": t["up"], "down": t["down"]}
    th = c.json("thumb.json", required=False)
    if th:
        n = _nums_caption(re.sub(r"[*]", "", th.get("words", "")))
        if n:
            got["cover"] = {"up": n[0], "down": None} if n[2] == "up" else {"up": None, "down": n[0]}
    if "caption.txt" not in got or len(got) < 3:
        raise Missing("fewer than three of meter, caption.txt, body tally and cover carry a count: " + ", ".join(got) + " found")
    ref = got["meter"]
    diffs = []
    if d:
        import check_marks
        diffs += [f"underline vs call: {m}" for m in check_marks.problems(d, sp)]
    import blame_gate   # Max 2026-12-18: blaming another party instead of answering for his own side is a duck, never Straight
    diffs += [f"blame is a duck: {m}" for m in blame_gate.problems(sp)]
    for k, v in got.items():
        for side in ("up", "down"):
            if v[side] is not None and v[side] != ref[side]:
                diffs.append(f"{k} says {v[side]} {side} where the meter read {ref[side]}")
    if diffs:
        return 0, "the same Short states different counts: " + "; ".join(diffs)
    if "cover" not in got and th is not None:
        # lesson 24: rule 12 says a quote cover carries the speaker's own words, so it has no count; meter, body and caption agreeing is the proof
        return 2, f"meter, body tally and caption say {ref['up']} up, {ref['down']} down; the cover is a quote cover and carries no count (rule 12)"
    if "cover" not in got:
        return 1, f"meter, body and caption agree ({ref['up']} up, {ref['down']} down); the cover's words were not in the folder (thumb.json) so it was not compared"
    return 2, f"meter, body tally, caption and cover all say {ref['up']} up, {ref['down']} down"


def r12_facts(c):
    s = c.spot()
    it = s.get("S8")
    if not it:
        import facts_block
        d = c.json("dash-spec.json", required=False) or {}
        names = [os.path.basename(c.dir.rstrip("/")), (d.get("interview") or {}).get("title", ""), (d.get("interview") or {}).get("id", "")]
        if facts_block.exempt_short(*names):
            return 2, "exempt by name: made before the rule (facts_block.EXEMPT_SHORT_PATTERNS). New Shorts get no such exemption"
        raise Missing("check_spotlight has no S8 (the facts card is not measured in the finished file)")
    v = it["verdict"]
    if v == "PASS":
        return 2, "the Just the facts card is drawn for its whole dwell and equals the spec's block (S8 PASS)"
    if v == "N/A":
        return 2, "exempt by name: made before the rule (facts_block.EXEMPT_SHORT_PATTERNS). New Shorts do not get this exemption"
    return 0, f"S8 {v}: {it['note'][:140]}"


def hashtags(t):
    return re.findall(r"(?<!\w)#\w+", t)


def caption_problems(cap):
    tk = cap.split("--- YouTube")[0]
    bad = []
    if len(hashtags(tk)) > MAX_HASHTAGS:
        bad.append(f"{len(hashtags(tk))} hashtags in the TikTok caption (max {MAX_HASHTAGS})")
    if "litmusreport.com" not in cap:
        bad.append("no litmusreport.com link")
    if any(x in cap for x in DASHES):
        bad.append("an em or en dash")
    w = [x for x in BANNED if re.search(rf"\b{x}\b", cap, re.I)]
    if w:
        bad.append("banned word " + "/".join(w))
    if not tk.strip():
        bad.append("the TikTok caption is empty")
    return bad


def punch_problems(c, fields):
    """Max 2026-12-18: punchline_gate.mjs on package.json (the same check as the thumbnail); no package = not measured."""
    import tempfile, punch_text
    pkg = c.json("package.json", required=False)
    if not pkg:
        raise Missing("no package.json to check the punchline in")
    d = tempfile.mkdtemp()
    if pkg.get("transcript"):
        name = os.path.basename(pkg["transcript"])
        t = c.text(name, required=False)
        if t is not None:
            open(os.path.join(d, name), "w").write(t)
            pkg = dict(pkg, transcript=name)
    return punch_text.package_problems(pkg, d, fields)


def r13_caption(c):
    cap = c.text("caption.txt")
    bad = caption_problems(cap) + punch_problems(c, ["social_text", "description"])
    if bad:
        return 0, "; ".join(bad)
    return 2, f"{len(hashtags(cap.split('--- YouTube')[0]))} TikTok hashtags (max {MAX_HASHTAGS}), litmusreport.com present, no dashes or banned words"


def title_of(c):
    t = (c.json("package.json", required=False) or {}).get("title")
    if t:
        return t
    cap = c.text("caption.txt", required=False)
    if cap:
        return cap.splitlines()[0].strip()
    raise Missing("no package.json title and no caption.txt")


def r14_title(c):
    t = title_of(c)
    d = c.json("dash-spec.json", required=False)
    sp = (d or {}).get("speakers") or {}
    if not sp:
        raise Missing("dash-spec.json names no speakers to look for in the title")
    last = lambda n: n.replace(".", "").split()[-1].lower()
    guest, host = last(sp["guest"]["name"]), last(sp["host"]["name"])
    low = t.lower()
    out = []
    if len(t) > 100:
        return 0, f"title is {len(t)} characters (max 100)"
    if guest not in low:
        return 0, f"the title never names {sp['guest']['name']} ({t[:60]})"
    if host not in low:
        out.append(f"does not name the asker {sp['host']['name']}")
    net = ((d.get("interview") or {}).get("network") or "")
    fmt = ((c.json("spec-v1.json", required=False) or {}).get("focus") or {}).get("format")
    if fmt == "friendly" and net and net.lower() not in low:
        out.append(f"a friendly title names the network ({net})")
    if any(x in t for x in DASHES):
        out.append("a dash")
    pb = punch_problems(c, ["title"])
    if pb:
        return 0, "; ".join(pb)[:300]
    if out:
        return 1, "title names " + sp["guest"]["name"] + " but " + "; ".join(out)
    return 2, f"title names {sp['host']['name']} and {sp['guest']['name']} ({len(t)} characters) and carries the speaker's own line"


def r15_audio(c):
    s = c.spot()
    bad = [f"{k} {s[k]['verdict']}: {s[k]['note'][:60]}" for k in ("S6", "S7") if s.get(k, {}).get("verdict") != "PASS"]
    if bad:
        return 0, "; ".join(bad)
    dur = c.duration()
    if dur <= LEN_A:
        return 2, f"{s['S6']['note']}; music runs under the end card to the end; {dur:.1f} s long"
    ex = (c.json("package.json", required=False) or {}).get("length_exemption")
    if dur > LEN_A and isinstance(ex, dict) and ex.get("approved_by") == "Max" and len(str(ex.get("quote", "")).strip()) >= 15 \
            and float(ex.get("up_to_seconds", 0)) >= dur:
        return 2, (f"{s['S6']['note']}; {dur:.1f} s is over the {LEN_A:.0f} s ceiling but Max approved this length "
                   f"(package length_exemption, up to {float(ex['up_to_seconds']):.0f} s): \"{str(ex['quote']).strip()[:120]}\"")
    if dur <= LEN_B:
        return 1, f"audio passes ({s['S6']['note']}) but the cut is {dur:.1f} s, over {LEN_A:.0f} s: cut a beat"
    return 0, f"{dur:.1f} s is over the {LEN_B:.0f} s ceiling"


def r16_end(c):
    s = c.spot()
    miss = []
    if s.get("S5", {}).get("verdict") != "PASS":
        miss.append("end-screen hits not on the music (S5)")
    url = None
    sp = c.json("spec-v1.json", required=False) or {}
    url = (sp.get("endcard") or {}).get("url")
    ed = c.json("end-data.json", required=False)
    if ed and isinstance(ed, dict):
        url = url or (ed.get("end") or {}).get("url")
    if url is None:
        raise Missing("no end-card url in spec-v1.json or end-data.json")
    if "litmusreport.com" not in url:
        miss.append(f"end card says {url}, not litmusreport.com")
    fmt = (sp.get("focus") or {}).get("format")
    hold = (ed or {}).get("hold_x") if ed else None
    if fmt == "friendly" and hold != 2:
        miss.append("friendly end beats are not held twice as long (hold_x 2)")
    if not miss:
        return 2, f"end screen on the beat (S5), card says {url}" + (", friendly beats held x2" if fmt == "friendly" else "")
    return (1 if len(miss) == 1 else 0), "; ".join(miss)


REQUIRED_PASS = ("S1", "S2", "S3", "S4", "S5", "S6", "S7")


def r17_gates(c):
    rep = c.text("REPORT.md")
    s = c.spot()
    fails = [k for k in REQUIRED_PASS if s.get(k, {}).get("verdict") not in ("PASS", "N/A")]
    if fails:
        return 0, f"check_spotlight {', '.join(fails)} not PASS"
    low = rep.lower()
    need = {"upload preflight": r"preflight[^\n]{0,30}ok|preflight ok", "social_text": r"social_text[^\n]{0,30}(exit 0|ok|pass)",
            "thumb gate": r"thumb_(card|gate|open)[^\n]{0,60}(ok|exit 0|pass)", "dash-qa or stills gate": r"dash-qa[^\n]{0,40}(failures 0|0 failures)|stills check[^\n]{0,20}pass"}
    absent = [k for k, rx in need.items() if not re.search(rx, low)]
    if absent:
        return 0, "REPORT.md does not record: " + ", ".join(absent)
    if not re.search(r"dash2: yes", low) and "meter66" not in low:
        return 0, "REPORT.md has no `dash2: yes (...)` line saying which body ran"
    return 2, "spotlight S1-S7 PASS and the preflight, social_text, thumbnail and layout gates are recorded in REPORT.md"


# ---- inputs ------------------------------------------------------------------------------------------------------------
REQUIRED_INPUTS = ("final.mp4", "REPORT.md", "caption.txt", "thumb.jpg", "thumb-tiktok.jpg", "package.json", "dash-spec.json",
                   "spec-v1.json", "check-spotlight.json", "end-data.json", "thumb.json")
DEFAULT_HOST = "elizabeth warren"   # host-ref.jpg / guest-ref.jpg are needed for every other host (row 9 footage check)


def missing_inputs(c):
    """Every file the 20 rows read, listed before grading so a Short is not found incomplete row by row (lesson 20)."""
    miss = [n for n in REQUIRED_INPUTS if not c.path(n, run=n.endswith(".json"))]
    d = c.json("dash-spec.json", required=False) or {}
    host = ((d.get("speakers") or {}).get("host") or {}).get("name", "").lower()
    if host and host != DEFAULT_HOST:
        miss += [n for n in ("host-ref.jpg", "guest-ref.jpg") if not c.path(n)]
    return miss


# ---- judged rows -------------------------------------------------------------------------------------------------------
JUDGE_FORBIDDEN = ("REPORT.md", "builder", "my notes")


def judged_row(c, n):
    j = c.judged()
    if not j:
        raise Missing(f"judged.json is missing: the blind judge has not scored row {n}")
    if j.get("blind") is not True:
        raise Missing("judged.json is not marked blind (the judge must see judge-packet.md only, never REPORT.md)")
    r = (j.get("rows") or {}).get(str(n))
    if not r or r.get("score") not in (0, 1, 2) or len((r.get("evidence") or "").strip()) < 40:
        raise Missing(f"judged.json has no scored row {n} with an evidence line of at least 40 characters")
    return r["score"], "blind judge: " + r["evidence"].strip()


def r18_cut_end(c):
    d = c.json("dash-spec.json", required=False)
    cap = ""
    if d:
        last = d["pages"][-1]
        end = last["words"][-1]["w"]
        if not re.search(r"[.?!][\"'\u201d)]*$", end):
            return 0, f"the cut's last word '{end}' carries no sentence end: it stops mid-sentence (scripted cap on this row)"
        cap = f"scripted: the last word ends the sentence ('{end}'). "
    s, e = judged_row(c, 18)
    return s, cap + e


def r19_accuracy(c):
    return judged_row(c, 19)


def r20_hook(c):
    return judged_row(c, 20)


FUNCS = {1: r1_intro, 2: r2_open_frame, 3: r3_thumb_file, 4: r4_cover, 5: r5_safe_box, 6: r6_captions, 7: r7_band, 8: r8_underlines,
         9: r9_turns, 10: r10_question, 11: r11_labels, 12: r12_facts, 13: r13_caption, 14: r14_title, 15: r15_audio, 16: r16_end,
         17: r17_gates, 18: r18_cut_end, 19: r19_accuracy, 20: r20_hook}


def grade(c):
    rows, total = [], 0
    for n, key, title, kind in ROWS:
        try:
            score, ev = FUNCS[n](c)
            measured = True
        except Missing as e:
            score, ev, measured = 0, "NOT MEASURED: " + str(e), False
        except Exception as e:  # a crashing row is a zero with its reason, never a silent pass
            score, ev, measured = 0, f"NOT MEASURED: row crashed ({type(e).__name__}: {e})", False
        rows.append({"n": n, "key": key, "title": title, "kind": kind, "score": score, "measured": measured, "evidence": ev})
        total += score
    zeros = [r["n"] for r in rows if r["score"] == 0]
    unmeasured = [r["n"] for r in rows if not r["measured"]]
    g = "A" if total >= A_MIN and not zeros else "B" if total >= 30 and not zeros else "C" if total >= 24 else "F"
    return {"version": VERSION, "total": total, "of": 40, "grade": g, "zeros": zeros, "unmeasured": unmeasured, "rows": rows}


def lifts(res):
    """What lifts each row below 2 (the instruction to production, not to Max)."""
    return [f"row {r['n']} ({r['title']}): {r['evidence']}" for r in res["rows"] if r["score"] < 2]


def md(res, name=""):
    out = [f"# Shorts rubric: {name}", "", f"**Grade {res['grade']}  {res['total']}/40**" + ("" if res["grade"] == "A" else "   (under an A: back to production, not to Max)"),
           "", "| # | Row | Kind | Score | Evidence |", "|---|---|---|---|---|"]
    for r in res["rows"]:
        out.append(f"| {r['n']} | {r['title']} | {r['kind']} | {r['score']} | {r['evidence'].replace('|', '/')} |")
    if res["unmeasured"]:
        out += ["", f"Not measured (scored 0): rows {', '.join(map(str, res['unmeasured']))}."]
    if res.get("judge_packet") and {9, 18, 19, 20} & set(res["unmeasured"]):
        out += ["", f"Judge packet written: {res['judge_packet']}. Give ONLY it (plus thumb.jpg and the stills sheet) to a subagent that did not build the Short; it writes judged.json; re-run with --judged."]
    if res["grade"] != "A":
        out += ["", "What lifts it:"] + [f"- {x}" for x in lifts(res)]
    return "\n".join(out) + "\n"


def packet(c):
    d = c.json("dash-spec.json")
    sp = d["speakers"]
    lines = ["# Judge packet (blind): grade rows 9, 18, 19 and 20 of the LITMUS Shorts rubric", "",
             "You did not build this Short. You see the transcript, the title, the caption and the cover only. Do not read REPORT.md or any builder note.",
             "Score each row 0, 1 or 2 with an evidence line of at least 40 characters that quotes the transcript. Write judged.json:",
             '`{"blind": true, "judge": "<model>", "rows": {"9": {"score": 2, "evidence": "...", "cutaway": false}, "18": {"score": 2, "evidence": "..."}, "19": {...}, "20": {...}}}`', "",
             "- Row 9, speaker turns match the audio: every caption label (host or guest) matches who speaks in the transcript turns below; read the stills for the footage. Camera cutaways to the listener while the other person speaks are normal on podcast footage and are NOT a contradiction: add \"cutaway\": true to the row if you saw one. 0 = a label names the wrong speaker; 1 = cannot tell; 2 = every label matches.",
             "- Row 18, the cut ends on a whole sentence that lands the point: the last sentence is complete, it is the funniest or most damning line (humor-guide: the humor is in the dodges), nothing trails. 0 = stops mid-thought or on a throwaway; 1 = whole sentence but the point sits earlier; 2 = lands it.",
             "- Row 19, names, quotes and framing are accurate and fair: every name, title and party label is right as printed; quotes are word for word; the title and caption do not say more than the exchange shows; the framing judges the writer's words, never quoted speakers; no spin added. 0 = a wrong or invented fact; 1 = a loose phrase; 2 = clean.",
             "- Row 20, a cold viewer gets it: someone who follows no politics can say who asked what, what the answer dodged or claimed, and why it matters, from the title, the question and the answer alone. 0 = needs outside knowledge; 1 = gets it after a re-read; 2 = immediate.", "",
             "## Files to open (judge-visible only)", *[f"- {n}: {c.path(n) or 'MISSING'}" for n in ("thumb.jpg", "thumb-tiktok.jpg", "stills-contact-sheet.jpg")], "",
             f"## Title\n{title_of(c)}", "", "## Caption", (c.text("caption.txt", required=False) or "").strip(), "",
             f"## Speakers\nhost {sp['host']['name']} ({sp['host'].get('affiliation', '')}); guest {sp['guest']['name']} ({sp['guest'].get('affiliation', '')})",
             f"## Background\n{(d.get('interview') or {}).get('background', '')}", "", "## Transcript (machine, Whisper small.en)"]
    for p in d["pages"]:
        lines.append(f"[{p['t0']:.1f}s {p['speaker']}] " + " ".join(w["w"] for w in p["words"]))
    return "\n".join(lines) + "\n"


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    d = os.path.abspath(argv[1])
    opt = lambda k: argv[argv.index(k) + 1] if k in argv else None
    judged = json.load(open(opt("--judged"))) if opt("--judged") else None
    c = Ctx(d, fonts=opt("--fonts"), judged=judged)
    out = opt("--out") or d
    os.makedirs(out, exist_ok=True)
    if "--check-inputs" in argv:
        miss = missing_inputs(c)
        print(json.dumps({"missing": miss}))
        return 1 if miss else 0
    if "--packet" in argv:
        open(os.path.join(out, "judge-packet.md"), "w").write(packet(c))
        print(os.path.join(out, "judge-packet.md"))
        return 0
    res = grade(c)
    if c.path("dash-spec.json", run=True) and not judged:
        open(os.path.join(out, "judge-packet.md"), "w").write(packet(c))  # rows 18-20 need a blind judge: the packet is made on every grade
        res["judge_packet"] = os.path.join(out, "judge-packet.md")
    try:
        res["video_sha256"] = hashlib.sha256(open(c.need("final.mp4"), "rb").read()).hexdigest()
    except Missing:
        res["video_sha256"] = None
    json.dump(res, open(os.path.join(out, "rubric.json"), "w"), indent=1)
    open(os.path.join(out, "RUBRIC.md"), "w").write(md(res, os.path.basename(d.rstrip("/"))))
    print(json.dumps({"grade": res["grade"], "total": res["total"], "zeros": res["zeros"], "unmeasured": res["unmeasured"], "judge_packet": res.get("judge_packet")}))
    return 0 if res["grade"] == "A" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
