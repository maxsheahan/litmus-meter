#!/usr/bin/env python3
"""short-check: measure every machine-checkable item of AUDIT-CHECKLIST-shorts.md on a rendered LITMUS Short.

Max 2026-12-07: "the script must pass before any audit". The judgment audit then judges only words and story.

usage: check_short.py <short-dir> --spec <spec.json> --video <mp4> [--template <html>] [--stems <dir>]
                      [--package <PACKAGE.md>] [--social <SOCIAL.md>] [--rulings <RULINGS.md>] [--allow-mismatch] --out <report-dir>
       check_short.py <short-dir> --spec <spec.json> --stills [--source-audio <wav|mp4>] [same optional inputs] --out <report-dir>
writes <out>/check-<video-stem>.md and .json (stills: check-<spec-stem>-stills.*), each carrying video_md5 and spec_md5.
Overall and exit code:
  PASS 0          zero FAIL and zero NOT-MEASURED among the items this script owns (the only verdict a gate may accept)
  FAIL 1          any FAIL
  INCOMPLETE 3    no FAIL, but at least one owned item NOT-MEASURED
  2               usage or input error: a given path that does not exist, or a spec/template that does not draw this video
                  (--allow-mismatch downgrades the mismatch to a WARNING in Notes)
  --stills        the pre-render pass, no video: STILLS PASS 0 / STILLS FAIL 1, never plain PASS; audio and frame items
                  read NOT-MEASURED (stills)
Read only on every input. Scratch (DOM walk, page PNGs, whisper windows) goes under <out>/work-<stem>/.
"""
from concurrent.futures import ThreadPoolExecutor
import argparse, datetime as dt, difflib, glob, hashlib, importlib.util, json, os, re, subprocess, sys, tempfile, time
sys.dont_write_bytecode = True   # the script lives in a staged plugin folder; importing av must not leave a __pycache__ there
import numpy as np
import scipy.io.wavfile as wavfile
import scipy.signal as ss

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import av  # noqa: E402
import facts_block  # noqa: E402  (Max 2026-12-17: every video leads with "Just the facts")

# ======================================================================================================================
# THRESHOLDS. Each names its checklist item and where the number comes from. Nothing below this block hard-codes a limit.
# ======================================================================================================================
FPS = 30                          # render23.mjs FPS
OPEN_DEFAULT_S = 0.0              # spec.opening.secs when the spec has no opening
from safe_box import SAFE_BOX  # noqa: E402  17: x0, x1, y0, y1; one home: profiles.json house_box (Max 2026-12-16, measured TikTok)
TEXT_MIN_PX = 24                  # 17/35: precheck.mjs MIN_PX; "report every card text under 24 px"
DASH_MIN_PX = 37                  # 18: "Minimum text size 37 px" on the dashboard
CARD_SCALE_MIN_PX = 26            # 35: card scale labels ("1 calm / 5 hyperbolic") at least 26 px
OVERLAP_MIN_PX = 2                # 17: precheck.mjs; rect intersection deeper than 2 px on both axes is an overlap
INK_GAP_MIN_PX = 6                # 17 "touching", text ink to text ink at 1080: AUDIT-v14 FAILed the tag/note caps 5 px apart; AUDIT-v15 PASSed
                                  #    the name line 8 px over the caption and the tag/note caps 16 px apart. Fails under 6 (set from those audits only)
INK_DELTA = 60                    # 17: a pixel this far (0-255 luma) from its region's background is ink
CLIP_BAND_PX = 2                  # 17: ink inside this band at a clipping edge means the glyphs are cut
NEAR_PX = 24                      # 17: line boxes closer than this get an ink measurement (dom_timeline.mjs NEAR_PX)
ELEM_GAP_MIN_PX = 6               # 17 "touching", painted overlay boxes (chip borders, tag and note accent bars) at 1080, the same floor as
                                  #    text ink: AUDIT-v14 FAILed the tag and note bars 3 px apart at 29.23-31.37 (DOM boxes 2.5 px);
                                  #    AUDIT-v14 PASSed the chip row 10 px above the tag
PHONE_W = 320                     # 17: Max's iPhone width in CSS px (tech-stack.md); dom_timeline.mjs renders the page at this width
PHONE_INK_GAP_MIN_PX = 1          # 17 at 320: two texts whose ink has no clear phone pixel between them read as one blot
PHONE_CLIP_BAND_PX = 1            # 17 at 320: ink in this band at a clipping edge means the glyphs are cut on the phone
COL_GAP_MIN_PX = 24               # 38: text in two card columns on one line >= ~24 px apart
ROW_ALIGN_PX = 8                  # 29: matching rows in the two card columns start within 8 px (lead, 2026-12-07; v15 FAIL was 185 px)
HEADER_GAP_MIN_PX = 6             # 19: header ink clear of the footage box (lead, 2026-12-07; v10 minor (d) touching, v14 37 px PASS)
PAGE_BLANK_MAX = 0.40             # 19: AUDIT-v14 FAILed 47% blank for 19.5 s; AUDIT-v15 PASSed 36% ("not half")
PAGE_BLANK_MIN_S = 5.0            # 19: "for long stretches"
EARLY_TOL_S = 0.10                # 5: "lands on or after the words it names (tolerance 0.1 s early)"
UL_LATE_TOL_S = 0.25              # 6: underline must START on its words; AUDIT-v10 F4 failed one starting 0.59 s late, mid-word
UL_SHARE_MAX = 0.25               # 6 / WORKFLOW rule 23: "near 20%" (Max approved 22% at 18:50, refused 39%)
UL_SENTENCE_MAX = 0.50            # 6 / RULINGS 18:25: "no sentence over half"
CHIP_GAP_S = 0.30                 # 7/40: chip-row items >= 0.3 s apart (Max 2026-12-06 ~21:07, "Chips can stack")
VIS_OP = 0.05                     # an element counts as on screen above this effective opacity (first visible frame, as the audits)
READ_OP = 0.50                    # readable
FULL_OP = 0.95                    # "full opacity" (33)
READ_WPS = 3.5                    # 25: precheck.mjs READ_WPS
READ_MIN_S = 0.8                  # 25: precheck.mjs MIN_TAG
LAST_FULL_MIN_S = 1.2             # 33: last chip/tag at full opacity >= 1.2 s before the fade (lead 2026-12-06 ~20:35)
FADE_SYNC_MAX = 0.20              # 33: footage vs overlay opacity during the hand-off (AUDIT-v15 FAIL: 0.91 vs 0.34)
ALPHA_MIN_CONTRAST = 20.0         # 33: footage opacity is solved only where footage and the page under it differ by this much luma
DARK_MARGIN = 30                  # 33/1: box mean luma may not dip more than this under min(footage, paper) (AUDIT-v14: 141 -> 29)
SHIFT_MAX_PX = 1.5                # 26: an element's box may not move while it is up
HOLD_MIN_S = 0.9                  # 14/36: ">= ~1 s hold after the last word", ~ read as 0.1 s (AUDIT-v10 F6 failed 0.48 and 0.77 s)
FADE_MAX_S = 0.5                  # 36: music audible until a fade of <= 0.5 s
FADE_REF_DB = 3.0                 # 36: the fade starts where the 50 ms level last sits within 3 dB of the hold's median
TAIL_SILENT_MAX_S = 0.5           # 20/36: "ending not silent for more than ~0.5 s"
BED_AUDIBLE_LUFS = -40.0          # 31/37: a page with no speech passes when its bed is at least this loud (kind C end card)
AUDIBLE_DBFS = -45.0              # 36: 50 ms RMS at or above this counts as audible (AUDIT-v14: -49 to -94 dBFS "effectively inaudible")
LUFS_MIN, LUFS_MAX = -15.5, -13.5 # 20: "about -14 to -15 LUFS" (every audited version measured -15.0/-15.1 and passed)
TP_MAX = -2.0                     # 20: "true peak <= -2.0 dBTP"
BED_MIN_LU, BED_MAX_LU = 17.0, 22.0   # 31/37: bed 17-22 LU under speech
GAP_SWELL_MAX_LU = 8.0            # 37: AUDIT-CHECKLIST item 37, "do not swell above the page's bed by more than ~8 LU" (was 10 after comparing
                                  #    with the audits, which was tuning to the answer key; back to the checklist number 2026-12-07)
STEM_MATCH_R = 0.80               # 31/37: a speech stem is used for a window only if it correlates with the mix at least this well
FLASH_MAX_FRAMES = 2              # 1: a shot this short between two cuts, at a join, is a foreign/flash frame
CUT_DIFF = 20.0                   # 1: mean abs luma step (0-255, footage box at 1/4 scale) that is a picture cut (talking heads: p99 3-4)
INITIALS_OK = {"US", "USA", "UK", "EU", "UN", "CEO", "TV", "AI", "FBI", "CIA", "ICE", "GOP", "NATO", "NFL", "NBA", "ABC", "CBS", "NBC", "CNN", "PBS", "NPR", "LITMUS", "CALM", "HOT", "OK"}
                                  # 42: initials a viewer who follows no politics still reads; anything else needs a plain name or spec.plain_words_ok {term: reason}
NEEDLE_SWING_MIN_DEG = 4.0        # 9: typical swing (10th to 90th percentile) while an answer plays; countdown v13 No. 4 measured ~2 and Max saw it still (lead's threshold, 2026-12-07, not Max's)
NEEDLE_CENTER_DEG = 10.0          # 9: a needle within this of center is "at rest"; one held further out is showing its reading
NEEDLE_SETTLE_S = 0.8             # 9: the needle is still for this long before it hides at a segment's end (Max on v13: "doesn't settle anywhere")
NEEDLE_STILL_DEG = 0.5            # 9: largest frame-to-frame move that still counts as still
ABA_STEP = 10.0                   # 1: a luma step this big inside the footage box is a picture change (talking heads p99 3-4)
ABA_MAX_S = 0.5                   # 1: a cut away and straight back within this is a switcher flash the viewer sees (countdown v13 34.23 s, 6 frames, 2026-12-07)
ABA_BACK_FRAC = 0.5               # 1: "straight back": the frame after the flash differs from the frame before it by under half the cut step
JOIN_WIN_FRAMES = 3               # 1: frames either side of a join searched for a flash
WORD_CLOSE = 0.75                 # 4/5: two spellings of one long word whisper may confuse (purview/preview 0.86; record/report 0.67 stays apart)
NEAR_STATIC_SRC = 0.2             # 28: a source step under this is a near-still shot; the encoder may flatten it under FREEZE_DIFF (countdown v13, 2026-12-07)
EDGE_QUIET_DBFS = -50.0           # 1: speech stem this quiet over +-0.5 s around an edit = no word there to cut
FREEZE_DIFF = 0.03                # 28: frame-to-frame mean abs diff under this is a repeated frame (body footage p0.5 is 0.05-0.08)
SYNC_MAX_FRAMES = 1               # 1: tape audio vs picture against the source, in frames
SRC_MATCH_MARGIN = 1.0            # 1: a nearby source frame must beat the expected one by this much (luma) to count as a slip
CLICK_RATIO = 2.0                 # 1/20: 10 ms block first-difference over 2x the local p99.9 (AUDIT-v14/v15 method)
CLICK_EDIT_WIN_S = 0.03           # 1: click scan window either side of an edit point
EDGE_SPEECH_DBFS = -30.0          # 1: speech-stem RMS over +-20 ms at an audio edit above this = an edit inside a word
NEEDLE_STEP_MAX_DEG = 20.0        # 9: "no wild jumps" (AUDIT-v14/v15 measured 14-16 deg max on the first swing, PASS)
NEEDLE_ARC_DEG = 30.7            # 9 (0.1.12, countdown v17 audit): the colored arcs start 30.7 deg either side of center (template 44A+ gauge SVG,
                                  #   arc ends at (139.9,36.9) about (100,104)); a needle resting under a "Played it up/down" box sits beyond this
NEEDLE_REST_DEG = 2.0             # 9: "center until the first marked words"
PEAK_RIDE_MIN = 0.60              # 10: peak box within 1 segment of the top lit segment "most of the time" (v15 PASS at 73-74%)
MARK_HEAT_SLACK_SEG = 1           # 10: while a mark with its own heat is spoken, lit segments <= that heat's segments + 1 (AUDIT-v10 F5)
WHISPER_JOBS = int(os.environ.get("SHORT_CHECK_JOBS", "4"))   # parallel whisper-cli processes (each runs 4 threads)
ONSET_WIN_S = 2.2                 # 4: whisper sliding window length (AUDIT-v12 method)
ONSET_SEARCH_S = 0.8              # 4: search either side of whisper's coarse word start (default starts run up to 0.6 s early)
ONSET_STEP_S = 0.05               # 4: sliding precision
ONSET_RMS_BACK_S = 0.45           # 4: RMS onset searched this far before the latest hearing window start
ONSET_RMS_FWD_S = 0.03            # 4: an RMS onset later than whisper's latest hearing start + this is discarded
ONSET_FW_CHECK_S = 0.15           # 4 (0.1.12, from the countdown v17 check; Max 2026-12-07 "Fix both checker rules"): an RMS rise more than this before whisper's
                                  #   latest hearing start is checked against a second model's word start (faster-whisper medium.en, local, $0)
ONSET_FW_TOL_S = 0.10             # 4: an RMS rise earlier than that word start minus this is inside the word before; the word start is used
ONSET_FW_MODEL = "medium.en"
ONSET_STOP = {"a", "an", "the", "of", "to", "and", "or", "in", "on", "at", "is", "it", "that", "which", "was", "so", "i", "we"}   # 4: too short to time;
                                  #    a phrase's onset is measured on its first other word (whisper drops or merges these)
ONSET_SKIP_ALLOW_S = 0.2          # 5: per untimed leading short word ("a shell"): an overlay may lead the timed word by this much more
                                  #    (inference: a short function word lasts ~0.1-0.2 s in speech; AUDIT-v14/v15 PASSed "a shell" 0.14 s before "shell")
ONSET_SCAN_S = 0.1                # 4: step of the first scan for a window that hears the word
ONSET_DIP_DB = 6.0                # 4: the gap before a word must dip this far under the word's peak
NUM_TOL = 0.05                    # 13/23/11: a spoken or written number equals the screen within this
DOM_MATCH_MAX = 12.0              # inputs: mean abs luma, page PNG vs video frame outside the footage box (a wrong spec shows tens)
BANNED = ["spy", "lied", "accurate", "calibrated", "unproven"]   # 22: AUDIT-CHECKLIST item 22
SPELLING_MODULE = os.path.expanduser("~/.claude/hooks/american_spelling.py")   # 22: Max's one shared British-spelling list
GENERIC_TAGS = {"shorts", "news", "news analysis", "political language", "how to spot spin", "litmus", "litmus meter", "litmustimes",
                "played down", "played up", "media literacy", "politics"}   # 30: category tags AUDIT-v15 accepted as not claims
DASHES = {"\u2014": "em dash", "\u2013": "en dash"}   # 22/34: no em dashes (the audits also refused en dashes)
SCORING_LINE = "better than it was, but not perfect"   # 22: Max's 2026-10-08 ruling
X_MAX_CHARS, X_URL_CHARS = 280, 23                    # 22/26 WORKFLOW: X post <= 280 with a URL counted as 23
CHECKLIST_ITEMS = 48

ITEM_TITLES = {
    1: "Clip joins: flash/foreign frames, clicks, words cut at edits, sync", 4: "Word onsets measured (sliding whisper + RMS)",
    5: "Nothing lands before its words", 6: "Underlines: right words, start/end on them, share", 7: "Chip-row: no same frame, no hiding, no covering",
    8: "Calls with their man, clear before the cut", 9: "Needle", 10: "Heat bars", 11: "Live heat equals card heat",
    13: "Spoken numbers equal the screen", 14: "Narration on its page, holds", 17: "Layout: safe box, clipping, overlap, touching (1080 and 320)",
    18: "Dashboard text >= 37 px", 19: "Header clear of footage; no half-empty page", 20: "Loudness, true peak, bed per section, ending",
    22: "Package and social lints", 23: "Description numbers equal the video", 25: "Nothing on screen under its read time",
    26: "No element shifts when another arrives", 28: "No frozen or held frames", 29: "Card columns line up",
    30: "Package names the version", 31: "Bed per card page", 33: "Footage-to-card switch", 34: "Dated notes no later than write time",
    35: "Card scale labels >= 26 px; card text >= 24 px", 36: "End card hold, music audible, fade <= 0.5 s", 37: "Bed under the voice; gap swell", 38: "Just the facts: sourced who-is and fact lines on the opening card",
    38: "Card column gutter >= 24 px", 39: "Item 34 on RULINGS.md", 40: "Chips >= 0.3 s apart on their words", 41: "Header stays until its footage is gone",
}
NOT_COVERED = {44: "audit: empty footage box on slates (rendered video)", 46: "audit: the running count is drawn outside the fields short-check reads", 47: "judgment: header facts need a spec.sources line",
               
    42: "plain words on screen, no initials or signed numbers (judgment; litmus-short references/plain-words.md)",
    43: "every segment shows its header label while footage plays", 44: "no empty footage box on slates (video)", 45: "each caption under its own speaker's name line",
    46: "running count settles >= 1 s before the slate (audit)", 47: "headers add no unsourced fact (judgment)", 48: "name-line credits are venues a viewer knows",
    2: "questions on screen vs tape (wording judgment)", 3: "real parallel (judgment)", 12: "narration true to tape, sources (judgment)",
    15: "card shows only what the Short shows (judgment + rulings)", 16: "style lines plain and not disprovable (judgment)",
    21: "thumbnail claims (judgment)", 24: "graphics self-explanatory (judgment)", 27: "captions clean verbatim (needs the source captions)",
    32: "every factual claim sourced (judgment)",
}
PARTIAL_NOTES = {
    1: "left to the judgment audit: whole thought at every in/out (judgment-items.md)", 9: "only center-before-first-mark and step size; bounce and settle are judgment",
    10: "only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment", 22: "only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit",
    29: "only row alignment; 'fits two men' wording is judgment",
    30: "left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row",
    38: "the facts-block rules only (sources, spin words, length, on the opening card); whether each fact is true stays with the audit",
    13: "decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed",
}


# ======================================================================================================================
class Report:
    def __init__(self):
        self.rows = {}; self.secs = {}; self.last = time.time()

    def add(self, item, status, evidence):
        now = time.time(); self.secs[item] = self.secs.get(item, 0.0) + now - self.last; self.last = now
        r = self.rows.setdefault(item, {"item": item, "title": ITEM_TITLES.get(item, ""), "status": "PASS", "evidence": [], "fails": []})
        order = {"N/A": -1, "PASS": 0, "NOT-MEASURED": 1, "FAIL": 2}
        if status == "FAIL":
            r["fails"].append(evidence)
        if order[status] > order[r["status"]]:
            r["status"] = status
        r["evidence"].append(("%s: " % status if status != "PASS" else "") + evidence)

    def na(self, item, why):
        """the item does not apply to this kind of video: replaces a NOT-MEASURED (never a PASS or FAIL) and counts toward neither"""
        r = self.rows.get(item)
        if r is None or r["status"] == "NOT-MEASURED":
            self.rows[item] = {"item": item, "title": ITEM_TITLES.get(item, ""), "status": "N/A", "evidence": ["N/A: " + why] + ["(superseded by N/A) " + e for e in (r["evidence"] if r else [])], "fails": []}
        else:
            r["evidence"].append("N/A (this part): " + why)


def load_spelling():
    if not os.path.isfile(SPELLING_MODULE):
        return None
    s = importlib.util.spec_from_file_location("american_spelling", SPELLING_MODULE)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m.findings


def run_dom(spec_path, tpl, fonts, open_s, work, node_path):
    out = os.path.join(work, "dom")
    env = dict(os.environ, NODE_PATH=node_path)
    r = subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "dom_timeline.mjs"), spec_path, tpl, fonts, str(open_s), out],
                       capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError("dom_timeline failed: " + r.stderr[-800:])
    return json.load(open(os.path.join(out, "timeline.json"))), json.load(open(os.path.join(out, "layout.json")))


def overlay_tracks(frames):
    """key -> {"kind", "text", "frames": [(n, t, op, box, extra)], "intervals": [[n0, n1]]}; kinds: chip, badge, tag, note, u, fpill."""
    tr = {}

    def put(kind, text, f, op, box, extra=None):
        d = tr.setdefault((kind, text), {"kind": kind, "text": text, "frames": []})
        d["frames"].append((f["n"], f["t"], op, box, extra))

    for f in frames:
        for c in f["chips"]:
            if c["op"] > VIS_OP:
                put("badge" if "call" in c["cls"].split() else "chip", c["text"], f, c["op"], c["box"])
        if f["tag"] and f["tag"]["op"] > VIS_OP and f["tag"]["text"]:
            put("tag", f["tag"]["text"], f, f["tag"]["op"], f["tag"]["box"])
        for nt in f["notes"]:
            if nt["op"] > VIS_OP:
                put("note", nt["text"], f, nt["op"], nt["box"])
        for u in f["us"]:
            if u["op"] > VIS_OP and u["prog"] > 0:
                put("u", u["text"], f, u["op"], u["box"], u["prog"])
        if f.get("fpill") and f["fpill"]["op"] > VIS_OP:
            put("fpill", f["fpill"]["text"], f, f["fpill"]["op"], None)
    for d in tr.values():
        iv = []
        for (n, t, op, box, ex) in d["frames"]:
            if iv and n == iv[-1][1] + 1:
                iv[-1][1] = n
            else:
                iv.append([n, n])
        d["intervals"] = iv
    return tr


def clip_windows(tl):
    T = tl["timing"]; o = T["openFrames"] / FPS; cl = T["clips"]; out = []
    for i, c in enumerate(cl):
        out.append(dict(c, a=o + c["start"], b=o + cl[i + 1]["start"] if i + 1 < len(cl) else o + T.get("cut", T.get("videoUntil", T["close"]))))
    return out


def clip_at(clips, t):
    c = None
    for k in clips:
        if t >= k["a"] - 1e-6:
            c = k
    return c


def spec_model(spec):
    L = spec["lines"]
    heads = [l for l in L if l.get("call") and not l.get("cont")]
    for l in L:
        l["_head"] = None
    for i, l in enumerate(L):
        if l.get("cont"):
            for k in range(i - 1, -1, -1):
                h = L[k]
                if h.get("id") == l.get("id") and h.get("call") and not h.get("cont"):
                    l["_head"] = h; break
        elif l.get("call"):
            l["_head"] = l
    for h in heads:
        h["_chunks"] = [l for l in L if l.get("_head") is h]
    return L, heads


def marks_of(l):
    return l.get("marks") or ([l["mark"]] if l.get("mark") else [])


def earliest_mark(l):
    ms = [m for m in marks_of(l) if m.get("at0") is not None]
    return min(ms, key=lambda m: m["at0"]) if ms else None


def nt(s):
    return re.sub(r"\s+", " ", (s or "").replace("’", "'")).strip().lower()


def named_words(kind, text, spec, clip, out_of):
    """(phrase, anchor_out_time, how) for an overlay, or None. out_of(spec_t) maps spec time to output time."""
    L, heads = spec_model(spec)
    if kind == "u":
        for l in L:
            for m in marks_of(l):
                if nt(m["words"]) == nt(text) and m.get("at0") is not None:
                    return text, out_of(m["at0"]), "its own words"
        return text, None, "its own words (no spec time)"
    if kind == "note":
        for l in L:
            if l.get("note") and nt(l["note"]) == nt(text):
                m = earliest_mark(l)
                if m:
                    return m["words"], out_of(m["at0"]), "the note's first underlined words"
                return " ".join(l["text"].split()[:2]), out_of(l["at"]), "its sentence start (no underline)"
        return None
    if kind == "fpill":
        for l in L:
            if l.get("fallacy"):
                return l["fallacy"]["words"], out_of(l["at"]), "fallacy words"
        return None
    hs = [h for h in heads if h["speaker"] == clip["speaker"] and clip["a"] - 1e-6 <= out_of(h["at"]) < clip["b"]]
    for h in hs:
        ch = h["_chunks"]

        def callwords():
            if h.get("call_at") is not None and h.get("call_at_words"):
                return re.sub(r"[\"“”]", "", h["call_at_words"]).strip(), out_of(h["call_at"]), "the call's scored words (call_at_words)"
            last = ch[-1] if ch else h
            return last["text"].split()[-1], out_of(last.get("until", last["at"])), "the claim's last word"
        if kind == "badge":
            return callwords()
        if kind == "tag" and (nt(h.get("calltag")) == nt(text) or nt(h.get("calltag_short")) == nt(text)):
            return callwords()
        if kind == "chip":
            for c in h.get("chips", []):
                if nt(c["label"]) != nt(text):
                    continue
                if c.get("kind") in ("duck", "half"):
                    ms = [earliest_mark(x) for x in L if x["speaker"] == clip["speaker"] and earliest_mark(x) and clip["a"] - 1e-6 <= out_of(x["at"]) < clip["b"]]
                    if ms:
                        m = min(ms, key=lambda m: m["at0"])
                        return m["words"], out_of(m["at0"]), "the dodge it names (first underlined words of the answer)"
                    return " ".join(h["text"].split()[:2]), out_of(h["at"]), "the answer's start"
                for x in ch:
                    if x.get("tag") and nt(x["tag"].get("label")) == nt(text) and x["tag"].get("words"):
                        return x["tag"]["words"], out_of(c.get("at", x["at"])), "the chip's own words (lines[].tag.words)"
                if c.get("at") is not None:
                    for x in ch:
                        for m in marks_of(x):
                            if m.get("at0") is not None and abs(m["at0"] - c["at"]) < 0.05:
                                return m["words"], out_of(c["at"]), "the words underlined at the chip's time"
                return None
            for x in ch:
                if x.get("fallacy") and nt(x["fallacy"]["name"]) == nt(text):
                    return x["fallacy"]["words"], out_of(x["at"]), "fallacy words"
    return None


def same_word(a, b):
    """exact, or a close spelling for a long word: whisper writes 'purview' as 'preview' (countdown v13, 2026-12-07); the phrase match around it already placed it"""
    return a == b or (min(len(a), len(b)) >= 5 and difflib.SequenceMatcher(None, a, b).ratio() >= WORD_CLOSE)


class Onsets:
    """Word onsets: whisper's coarse word list, then the latest sliding 2.2 s window start that still hears the word first or second
    (AUDIT-v12 method), then the RMS rise just before it on the speech audio."""

    def __init__(self, whisper, mix_path, speech_env_db, env_dt, t0, t1):
        self.w = whisper; self.mix = mix_path; self.edb = speech_env_db; self.dt = env_dt; self.cache = {}
        wav = os.path.join(whisper.tmp, "coarse.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", "%.3f" % t0, "-t", "%.3f" % (t1 - t0), "-i", mix_path, "-ac", "1", "-ar", "16000", wav], check=True)
        toks = [(av.norm_words(w), a + t0) for (w, a, b) in whisper.words(wav)]
        self.toks = [(w[0], t) for (w, t) in toks if w]

    def locate(self, phrase, anchor):
        pw = av.norm_words(phrase)
        if not pw:
            return None
        best = None
        for i, x in enumerate(self.toks):
            if anchor is not None and not (anchor - 3.5 <= x[1] <= anchor + 4.5):
                continue
            seg = [y[0] for y in self.toks[i:i + len(pw)]]
            sc = difflib.SequenceMatcher(None, " ".join(seg), " ".join(pw)).ratio() - (0.15 if seg[0] != pw[0] else 0)
            key = (round(sc, 3), -(abs(x[1] - anchor) if anchor is not None else 0))
            if best is None or key > best[0]:
                best = (key, i)
        if not best or best[0][0] < 0.6:
            return None
        i = best[1]; j = min(len(self.toks) - 1, i + len(pw) - 1)
        k = next((q for q, w in enumerate(pw) if w not in ONSET_STOP), 0)
        fi = min(len(self.toks) - 1, i + k)
        return dict(first=(pw[k], self.toks[fi][1], pw[k + 1] if k + 1 < len(pw) else None), last=(pw[-1], self.toks[j][1], None), score=best[0][0], skipped=pw[:k])

    def hears(self, word, nxt, s, close=False):
        txt = av.norm_words(self.w.text_of(self.mix, s, ONSET_WIN_S))
        if not close:
            return word in txt[:2] and (not nxt or nxt in txt[:5])
        return any(same_word(word, t) for t in txt[:2]) and (not nxt or any(same_word(nxt, t) for t in txt[:5]))


    def onset(self, word, nxt, coarse):
        key = (word, nxt, round(coarse, 2))
        if key in self.cache:
            return self.cache[key]
        res = self._onset(word, nxt, coarse, False)
        if res is None:   # only when the exact word is never heard: whisper's close spelling of a long word (purview -> preview)
            res = self._onset(word, nxt, coarse, True)
            if res is not None:
                res = dict(res, close_spelling=True)
        self.cache[key] = res
        return res

    def _onset(self, word, nxt, coarse, close):
        lo = None
        n = int(round(ONSET_SEARCH_S / ONSET_SCAN_S))
        for s_ in [coarse - k * ONSET_SCAN_S for k in range(0, n + 1)] + [coarse + k * ONSET_SCAN_S for k in range(1, n // 2 + 1)]:
            if self.hears(word, nxt, s_, close):
                lo = s_; break
        if lo is None:
            return None
        hi = lo + ONSET_SEARCH_S
        for _ in range(2):
            if not self.hears(word, nxt, hi, close):
                break
            lo, hi = hi, hi + ONSET_SEARCH_S
        while hi - lo > ONSET_STEP_S:
            mid = (lo + hi) / 2
            if self.hears(word, nxt, mid, close):
                lo = mid
            else:
                hi = mid
        rms = self.rms_onset(lo)
        if rms is not None and rms > lo + ONSET_RMS_FWD_S:
            rms = None   # the RMS rise refines whisper's estimate backwards, never later than the latest window that still hears the word
        res = dict(whisper_latest=round(lo, 3), rms=round(rms, 3) if rms is not None else None, onset=round(rms if rms is not None else lo, 3))
        if rms is not None and lo - rms > ONSET_FW_CHECK_S:
            # 0.1.12 (countdown v17): the backward RMS walk can stop on a stop closure inside the word before ("people" -> "has", crowd noise);
            # a word-timestamp model decides whether the rise belongs to this word. Word not found: the RMS onset stands (strict).
            fs = self.fw_start(word, lo)
            if fs is not None and rms < fs - ONSET_FW_TOL_S:
                res = dict(res, onset=round(fs, 3), fw_start=round(fs, 3), rms_rejected=round(rms, 3))
            elif fs is not None:
                res = dict(res, fw_start=round(fs, 3))
        return res

    _fw_model = None

    def fw_start(self, word, near):
        """Start of `word` nearest `near` on the mix by faster-whisper word timestamps (local model, no network)."""
        key = ("fw", word, round(near, 2))
        if key in self.cache:
            return self.cache[key]
        try:
            from faster_whisper import WhisperModel
            if Onsets._fw_model is None:
                Onsets._fw_model = WhisperModel(ONSET_FW_MODEL, device="cpu", compute_type="int8", local_files_only=True)
            t0 = max(0.0, near - 3.0)
            wav = os.path.join(self.w.tmp, "fw-%d.wav" % int(near * 1000))
            subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", "%.3f" % t0, "-t", "5.0", "-i", self.mix, "-ac", "1", "-ar", "16000", wav], check=True)
            sr_, pcm = wavfile.read(wav)   # samples, not a path: this folder's av.py shadows PyAV, which faster-whisper's file decoder imports
            pcm = pcm.astype(np.float32) / (32768.0 if pcm.dtype == np.int16 else 1.0)
            segs, _ = Onsets._fw_model.transcribe(pcm, word_timestamps=True, language="en", beam_size=5)
            cands = [t0 + w_.start for sg in segs for w_ in (sg.words or []) for n_ in [av.norm_words(w_.word)] if n_ and same_word(word, n_[0])]
        except Exception as e:   # the second model is a cross-check; if it cannot run, say so and keep the strict RMS onset
            print("short-check: faster-whisper cross-check unavailable for %r at %.2f (%s); RMS onset kept" % (word, near, e.__class__.__name__), file=sys.stderr)
            cands = []
        fs = min(cands, key=lambda t: abs(t - near)) if cands else None
        if fs is not None and abs(fs - near) > 0.6:
            fs = None   # a different instance of the word, not this one
        self.cache[key] = fs
        return fs

    def rms_onset(self, w):
        e = self.edb; d = self.dt
        i1 = min(len(e) - 2, int((w + 0.03) / d)); i0 = max(1, int((w - ONSET_RMS_BACK_S) / d))
        for i in range(i1, i0 - 1, -1):
            if e[i] <= e[i - 1] and e[i] <= e[i + 1]:
                pk = e[i:min(len(e), int((w + 0.15) / d) + 1)].max()
                if pk - e[i] >= ONSET_DIP_DB:
                    j = i
                    while j < len(e) - 1 and e[j] < e[i] + ONSET_DIP_DB:
                        j += 1
                    return j * d
        return None


def words_count(s):
    return len([w for w in re.split(r"\s+", (s or "").strip()) if re.search(r"[A-Za-z0-9]", w)])


ONES = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                                    "seventeen eighteen nineteen".split())}
TENS = {w: 10 * (i + 2) for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}
SCALES = {"thousand": 10 ** 3, "million": 10 ** 6, "billion": 10 ** 9, "trillion": 10 ** 12}
DIGIT_WORDS = dict(ONES, oh=0)
NUM_UNPARSED = ("not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years "
                "(twenty twenty-six is read as 20 and 26)")


def flat_words(words):
    """whisper [(w, t0, t1)] -> [(word, t, digits, pct)]: a digit token keeps its digits ('2,000' -> '2000', '40%' -> pct); a spelled
    token is split the way av.norm_words splits it ('twenty-two' -> twenty, two), every piece carrying the token's start."""
    out = []
    for (w, a, b) in words:
        raw = w.strip()
        m = re.fullmatch(r"[$(\"'“]*(\d[\d,]*(?:\.\d+)?)(%?)[.,!?;:)\"'”]*", raw)
        if m:
            out.append(("#", a, m.group(1).replace(",", ""), bool(m.group(2)))); continue
        for x in av.norm_words(raw.replace("%", " percent")):
            out.append((x, a, None, False))
    return out


def cardinal(fw, i):
    """A spelled cardinal starting at fw[i]: (value, next index, text) or None. 'twenty two', 'one hundred and five', 'two thousand'."""
    total = cur = 0; j = i; seen = False
    while j < len(fw):
        w = fw[j][0]
        if w in ONES:
            if seen and cur % 100 and not (cur % 10 == 0 and cur % 100 >= 20 and ONES[w] < 10):
                break
            cur += ONES[w]; seen = True
        elif w in TENS:
            if seen and cur % 100:
                break
            cur += TENS[w]; seen = True
        elif w == "hundred":
            cur = (cur or 1) * 100; seen = True
        elif w in SCALES:
            total += (cur or 1) * SCALES[w]; cur = 0; seen = True
        elif w == "and" and seen and (total + cur) >= 100 and j + 1 < len(fw) and (fw[j + 1][0] in ONES or fw[j + 1][0] in TENS):
            pass
        elif w == "a" and not seen and j + 1 < len(fw) and (fw[j + 1][0] == "hundred" or fw[j + 1][0] in SCALES):
            pass
        else:
            break
        j += 1
    if not seen:
        return None
    return total + cur, j, " ".join(x[0] for x in fw[i:j])


def spoken_numbers(words):
    """[dict(kind, val, t, text)] from a whisper word list. kind: 'dec' (two point two, 2.2), 'pct' (forty percent, 40%), 'of' (three of
    four, 3 out of 4), 'int' (any other cardinal, spelled beyond ten or in digits)."""
    fw = flat_words(words); out = []; i = 0

    def number(i):
        w = fw[i]
        if w[0] == "#":
            v = float(w[2]); return (v if "." in w[2] else int(v)), i + 1, w[2] + ("%" if w[3] else ""), w[3]
        if w[0] in DIGIT_WORDS and i + 2 < len(fw) and fw[i + 1][0] == "point" and fw[i + 2][0] in DIGIT_WORDS:
            j = i + 2; frac = ""
            while j < len(fw) and fw[j][0] in DIGIT_WORDS and len(frac) < 3:
                frac += str(DIGIT_WORDS[fw[j][0]]); j += 1
            return float("%d.%s" % (DIGIT_WORDS[w[0]], frac)), j, " ".join(x[0] for x in fw[i:j]), False
        c = cardinal(fw, i)
        return (c[0], c[1], c[2], False) if c else None

    while i < len(fw):
        n = number(i)
        if not n:
            i += 1; continue
        v, j, txt, pct = n; t = fw[i][1]
        if not pct and j < len(fw) and fw[j][0] in ("percent", "per") :
            pct = True; j += 2 if (fw[j][0] == "per" and j + 1 < len(fw) and fw[j + 1][0] == "cent") else 1; txt += " percent"
        if pct:
            out.append(dict(kind="pct", val=float(v), t=t, text=txt)); i = j; continue
        k = j + 1 if (j < len(fw) and fw[j][0] == "of") else j + 2 if (j + 1 < len(fw) and fw[j][0] == "out" and fw[j + 1][0] == "of") else None
        if k is not None and k < len(fw) and isinstance(v, int):
            m = number(k)
            if m and isinstance(m[0], int):
                out.append(dict(kind="of", val=(v, m[0]), t=t, text="%s %s %s" % (txt, " ".join(x[0] for x in fw[j:k]), m[2]))); i = m[1]; continue
        out.append(dict(kind="dec" if isinstance(v, float) else "int", val=v, t=t, text=txt)); i = j
    return out


def screen_has(kind, val, screen):
    """(ok, what the screen shows) for one spoken number against the card text on screen."""
    if kind == "dec":
        raw = re.findall(r"\d+\.\d+", screen)
        return any(abs(float(x) - val) <= NUM_TOL for x in raw), ", ".join(dict.fromkeys(raw)) or "no decimal number"
    if kind == "pct":
        nums = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\s?(?:%|percent)", screen, re.I)]
        return any(abs(x - val) <= NUM_TOL for x in nums), ", ".join("%g%%" % x for x in nums) or "no percentage"
    if kind == "of":
        pats = [r"\b%d\s*(?:of|out of|/)\s*%d\b" % val]
        ok = any(re.search(p_, screen, re.I) for p_ in pats)
        return ok, "'%d of %d' %s" % (val[0], val[1], "found" if ok else "not found")
    nums = [int(x.replace(",", "")) for x in re.findall(r"(?<![\d.])\d[\d,]*(?![\d.]*\d)", screen)]
    return val in nums, ", ".join(str(x) for x in sorted(set(nums))) or "no whole number"


# ======================================================================================================================
def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def input_error(msg):
    print("check_short.py: input error (exit 2): " + msg, file=sys.stderr)
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("short_dir"); ap.add_argument("--spec", required=True); ap.add_argument("--video")
    ap.add_argument("--gates", action="store_true", help="pre-render gate: the stills pass plus the FINAL MIX (--mix, on the output clock) encoded as the render encodes it; "
                    "measures word onsets (items 4-6), cuts and clicks at edits (1), loudness and the bed (20, 31, 36, 37) before any render; an unmeasured word is a FAIL; verdict GATES PASS/GATES FAIL")
    ap.add_argument("--mix", help="with --gates: the final mix the render will mux, starting at output 0 (opening included), wav or m4a")
    ap.add_argument("--stills", action="store_true", help="pre-render pass: spec + template DOM only, no video; verdict STILLS PASS/STILLS FAIL")
    ap.add_argument("--source-audio", help="with --stills: the source footage audio (wav/mp4, spec voice time) to measure word onsets on")
    ap.add_argument("--allow-mismatch", action="store_true", help="check a video the spec/template does not draw (WARNING, not exit 2)")
    ap.add_argument("--template"); ap.add_argument("--stems"); ap.add_argument("--package"); ap.add_argument("--social")
    ap.add_argument("--rulings"); ap.add_argument("--out", required=True)
    ap.add_argument("--fonts", default=os.environ.get("SHORT_CHECK_FONTS"))
    ap.add_argument("--node-path", default=os.environ.get("SHORT_CHECK_NODE_PATH", "/Users/maxsheahan/Code/ff/ff-assistant/node_modules"))
    ap.add_argument("--whisper-model", default=os.environ.get("SHORT_CHECK_WHISPER_MODEL", "/Users/maxsheahan/litmus-shorts-work/huang-long/models/ggml-small.en.bin"))
    a = ap.parse_args()
    if a.gates:
        if a.video:
            input_error("--gates is the pre-render gate and reads no video; drop --video")
        if not a.mix:
            input_error("--gates needs --mix: the final mix the render will mux (without it, word onsets come from the spec and prove nothing)")
        a.stills = True
    elif a.mix:
        input_error("--mix goes with --gates")
    a.out = os.path.abspath(a.out)   # the DOM walk loads file:// URLs under it; a relative path gave net::ERR_INVALID_URL
    V = not a.stills; GATES = bool(a.gates); AUD = V or GATES
    if V and not a.video:
        input_error("--video is required (or --stills for the pre-render pass)")
    if a.stills and a.video:
        input_error("--stills is the pre-render pass and reads no video; drop --video or drop --stills")
    if a.source_audio and V:
        input_error("--source-audio goes with --stills; with a video the onsets are measured on the video's own audio")
    for flag, p_ in (("--spec", a.spec), ("--video", a.video), ("--template", a.template), ("--package", a.package), ("--social", a.social),
                     ("--rulings", a.rulings), ("--source-audio", a.source_audio), ("--mix", a.mix)):
        if p_ is not None and not os.path.isfile(p_):
            input_error("%s %s does not exist (or is not a file)" % (flag, p_))
    if a.stems is not None and not os.path.isdir(a.stems):
        input_error("--stems %s does not exist (or is not a directory)" % a.stems)
    for flag, p_ in (("--fonts (or SHORT_CHECK_FONTS)", a.fonts), ("--whisper-model", a.whisper_model)):
        if not p_ or not os.path.exists(p_):
            input_error("%s %s does not exist" % (flag, p_))
    t_start = time.time()
    spec = json.load(open(a.spec)); compilation = str(spec.get("kind", "")).strip().upper().startswith("C"); short = os.path.abspath(a.short_dir); specdir = os.path.dirname(os.path.abspath(a.spec))
    tpl = a.template or next((c for c in [os.path.join(short, "meter-wt/scripts/shorts", spec.get("template", "")),
                                          os.path.join(specdir, "meter-wt/scripts/shorts", spec.get("template", ""))] if os.path.isfile(c)), None)
    if not tpl or not os.path.isfile(tpl):
        input_error("template not found; pass --template (spec.template = %r)" % spec.get("template"))
    stem = os.path.splitext(os.path.basename(a.video))[0] if V else os.path.splitext(os.path.basename(a.spec))[0] + ("-gates" if GATES else "-stills")
    os.makedirs(a.out, exist_ok=True)
    work = os.path.join(a.out, "work-" + stem); os.makedirs(work, exist_ok=True)
    def newest_by_version(prefix):
        # the package and social files by convention: <short>/package/PREFIX-vN.md or <short>/PREFIX-vN.md, highest N
        # (countdown v11: 5 rows NOT-MEASURED because nobody passed --package/--social)
        c = [p_ for d_ in (os.path.join(short, "package"), short) if os.path.isdir(d_) for p_ in glob.glob(os.path.join(d_, prefix + "-v*.md"))]
        num = lambda p_: [int(x) for x in re.findall(r"\d+", os.path.basename(p_))] or [0]
        return max(c, key=num) if c else None

    conv_notes = []
    for attr, prefix in (("package", "PACKAGE"), ("social", "SOCIAL")):
        if getattr(a, attr) is None:
            found = newest_by_version(prefix)
            if found:
                setattr(a, attr, found)
                conv_notes.append("--%s not given: using %s, the highest-numbered %s-v*.md under the short folder (pass --%s to check another)" % (attr, found, prefix, attr))
    rulings = a.rulings or (os.path.join(short, "RULINGS.md") if os.path.isfile(os.path.join(short, "RULINGS.md")) else None)
    R = Report(); notes = list(conv_notes); timing = []
    A_SRC = a.video if V else None
    if GATES:
        # measure what the viewer will hear: the render muxes the mix as AAC 160k, and AAC thins a bed under loud speech (countdown: 19.5 LU in the stem read 22-24 encoded)
        A_SRC = os.path.join(work, "mix-aac160.m4a")
        codec_ = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name", "-of", "csv=p=0", a.mix],
                                capture_output=True, text=True).stdout.strip()
        if codec_ == "aac":   # 0.1.12 (countdown v17): the render muxes an AAC mix with -c copy; encoding it again read -1.6 dBTP against -4.1 shipped
            subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", a.mix, "-map", "0:a:0", "-c", "copy", A_SRC], check=True)
            notes.append("gates: the mix is already AAC; audio items measured on it as muxed (stream copy, no second encode): %s" % A_SRC)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", a.mix, "-c:a", "aac", "-b:a", "160k", A_SRC], check=True)
            notes.append("gates: audio items measured on %s encoded as the render encodes it (AAC 160k): %s" % (a.mix, A_SRC))
        _add = R.add

        def strict_add(item, status, text):
            # a word the gate could not hear blocks the render (v12: green on measured words, silent on the two it missed)
            if item in (4, 5, 6) and status == "NOT-MEASURED":
                status, text = "FAIL", text + " [--gates: an unmeasured word blocks the render; fix the words, the spec or the listen]"
            _add(item, status, text)
        R.add = strict_add
    video_md5 = md5_of(a.video) if V else None; spec_md5 = md5_of(a.spec)
    open_s = (spec.get("opening") or {}).get("secs", OPEN_DEFAULT_S)
    SR = av.SR

    def stills_nm(item, what):
        R.add(item, "NOT-MEASURED", "(stills) " + what)

    # ---------------- DOM timeline ----------------
    tl, lay = run_dom(a.spec, tpl, a.fonts, open_s, work, a.node_path)
    T = tl["timing"]; frames = tl["frames"]; OPENF = T["openFrames"]; O = OPENF / FPS
    out_of = lambda st: O + (st - spec["voice"]["start"])
    T["cut"] = T.get("cut", T.get("videoUntil", T["close"]))   # templates before 43A remove the footage at videoUntil (= close)
    close_t, cut_t, endcard_t = O + T["close"], O + T["cut"], O + T["endcard"]
    clips = clip_windows(tl)
    # a clip with no src of its own, or with continues_take: true, sits in the previous clip's take (a caption or speaker change, not an edit)
    sc = spec.get("clips", [])
    cont = [i < len(sc) and (bool(sc[i].get("continues_take")) or not sc[i].get("src")) for i in range(len(clips))]
    joins = [O] + [c["a"] for i, c in enumerate(clips) if i and not (cont[i] and c["file"] == clips[i - 1]["file"])
                   and (c["src"] != clips[i - 1]["src"] or c["file"] != clips[i - 1]["file"])]
    fr_at = lambda t: frames[min(len(frames) - 1, max(0, int(round(t * FPS)) - OPENF))]
    vb = T["voice"]["video"]
    close_f = int(round(close_t * FPS)); cut_f = int(round(cut_t * FPS))
    from PIL import Image
    mismatch = []
    if V:
        vinfo = av.probe(a.video); dur = vinfo["duration"]
        notes.append("video %dx%d %.2f fps %.3f s; template %s; opening %.3f s = %d frames; footage fade starts %.3f, cut %.3f, end card %.3f; page timeline %.3f s"
                     % (vinfo["w"], vinfo["h"], vinfo["fps"], dur, os.path.basename(tpl), open_s, OPENF, close_t, cut_t, endcard_t, O + T["total"]))
        if abs((O + T["total"]) - dur) > 0.1:
            mismatch.append("the page timeline (%.3f s) differs from the video (%.3f s)" % (O + T["total"], dur))
    else:
        dur = O + T["total"]
        notes.append("STILLS: no video. Template %s; opening %.3f s = %d frames; footage fade starts %.3f, cut %.3f, end card %.3f; the page timeline "
                     "(%.3f s) stands in for the file length; narration takes sit at their spec times" % (os.path.basename(tpl), open_s, OPENF, close_t, cut_t, endcard_t, dur))

    # ---------------- picture ----------------
    src = None; src_rep = set(); s0f = int(round(spec["voice"]["start"] * FPS)); mode = None; nfr = 0
    if V:
        BW, BH = vb["w"] // 4, vb["h"] // 4
        box = av.gray_frames(a.video, BW, BH, crop=(vb["w"], vb["h"], vb["x"], vb["y"])).astype(np.float32)
        nfr = len(box); bdiff = np.abs(np.diff(box, axis=0)).mean(axis=(1, 2)); bmean = box.mean(axis=(1, 2))   # bdiff[i]: frame i+1 vs i

        # inputs: the page drawn from --spec/--template vs the video, outside the footage box
        shots = [l for l in lay["layout"] if l.get("shot") and l["n"] < nfr]
        pick = [shots[int(i)] for i in np.linspace(0, len(shots) - 1, min(6, len(shots)))] if shots else []
        mdiffs = []
        for l in pick:
            dom = np.asarray(Image.open(l["shot"]).convert("L").resize((270, 480)), np.float32)
            p = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", "%.4f" % ((l["n"] + 0.5) / FPS), "-i", a.video, "-frames:v", "1",
                                "-vf", "scale=270:480:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
            vid = np.frombuffer(p.stdout, np.uint8).reshape(480, 270).astype(np.float32)
            m = np.ones_like(vid, bool); m[vb["y"] // 4:(vb["y"] + vb["h"]) // 4, vb["x"] // 4:(vb["x"] + vb["w"]) // 4] = False
            mdiffs.append(float(np.abs(dom - vid)[m].mean()))
        notes.append("inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at %d frames: %s (max %.0f)"
                     % (len(mdiffs), ", ".join("%.1f" % d for d in mdiffs), DOM_MATCH_MAX))
        if not mdiffs or max(mdiffs) > DOM_MATCH_MAX:
            mismatch.append("the page drawn from --spec/--template does not match this video outside the footage box (mean abs luma diff %s, max %.0f)"
                            % (", ".join("%.1f" % d for d in mdiffs) or "no frames", DOM_MATCH_MAX))
        if mismatch:
            if not a.allow_mismatch:
                input_error("the spec does not match the video: " + "; ".join(mismatch) + ". Check that --spec/--template made this video, "
                            "or pass --allow-mismatch to check anyway (the mismatch is then a WARNING in Notes)")
            notes.extend("WARNING (--allow-mismatch): " + m_ for m_ in mismatch)

        cuts = [i + 1 for i in range(len(bdiff)) if bdiff[i] > CUT_DIFF]
        shots_iv = []; prev = 0
        for c in cuts + [nfr]:
            shots_iv.append((prev, c - 1)); prev = c
        flashes = [(s, e) for (s, e) in shots_iv if e - s + 1 <= FLASH_MAX_FRAMES and OPENF <= s < cut_f]
        at_join = lambda s: [j for j in joins if abs(s / FPS - j) <= JOIN_WIN_FRAMES / FPS + 1e-6]
        for (s, e) in flashes:
            if at_join(s):
                R.add(1, "FAIL", "foreign/flash frame at the join %.3f: output frames %d-%d (%.3f-%.3f) are a %d-frame shot between two picture cuts (luma steps %.1f, %.1f)"
                      % (at_join(s)[0], s, e, s / FPS, e / FPS, e - s + 1, bdiff[s - 1], bdiff[e] if e < len(bdiff) else 0))
        # a cut away and straight back to the same picture inside 0.5 s: a switcher flash in the broadcast (or a bad join), seen by Max on countdown v13
        big = [i + 1 for i in range(len(bdiff)) if bdiff[i] > ABA_STEP and OPENF < i + 1 < cut_f]
        aba = []
        for x in big:
            for y in big:
                if x < y <= x + int(round(ABA_MAX_S * FPS)) and not [q for q in aba if q[0] <= x <= q[1]]:
                    back = float(np.abs(box[x - 1] - box[y]).mean())
                    if back < ABA_BACK_FRAC * min(bdiff[x - 1], bdiff[y - 1]):
                        aba.append((x, y - 1, back)); break
        for pp in spec.get("picture_patches") or []:
            notes.append("item 1: declared picture patch %s output %s (%s); the flash scan above re-measures it" % (pp.get("frames"), pp.get("output_s"), pp.get("what", "")[:80]))
        for (x, y, back) in aba:
            R.add(1, "FAIL", "picture flash: output frames %d-%d (%.3f-%.3f, %d frames) cut away and straight back (steps %.1f, %.1f; before vs after %.1f)%s. Move the clip's in/out off it, or cut around it"
                  % (x, y, x / FPS, (y + 1) / FPS, y - x + 1, bdiff[x - 1], bdiff[y], back, " at the join %.3f" % at_join(x)[0] if at_join(x) else ", inside a clip: it is in the source footage"))
        if not aba:
            R.add(1, "PASS", "no cut-away-and-back under %.1f s in the footage (steps over %.0f checked %.3f-%.3f)" % (ABA_MAX_S, ABA_STEP, OPENF / FPS, cut_f / FPS))
        other = [(s, e) for (s, e) in flashes if not at_join(s)]
        if other:
            notes.append("item 1 info: %d very short shots away from any join (source motion; not judged): %s" % (len(other), ", ".join("%.3f" % (s / FPS) for s, e in other[:8])))
        if not [f for f in flashes if at_join(f[0])]:
            R.add(1, "PASS", "no shot of <= %d frames within %d frames of a join (joins %s)" % (FLASH_MAX_FRAMES, JOIN_WIN_FRAMES, ", ".join("%.3f" % j for j in joins)))

        src_path = os.path.join(specdir, spec["voice"].get("video") or "")
        src = None; src_rep = set(); s0f = int(round(spec["voice"]["start"] * FPS)); mode = None
        if spec["voice"].get("video") and os.path.isfile(src_path):
            crop = vb.get("crop")
            pre = "scale=%d:%d" % (vb["w"], crop["full_h"] if crop else vb["h"])
            src = av.gray_frames(src_path, BW, BH, crop=(vb["w"], vb["h"], 0, crop["top"]) if crop else None, prefilter=pre).astype(np.float32)
            offs = []; slips = []
            for n in range(OPENF, min(close_f, nfr)):
                m = s0f + (n - OPENF)
                if m >= len(src):
                    break
                ds = {k: float(np.abs(box[n] - src[m + k]).mean()) for k in (-2, -1, 0, 1, 2) if 0 <= m + k < len(src)}
                b = min(ds, key=ds.get); offs.append(b)
                if b != 0 and ds[b] < ds[0] - SRC_MATCH_MARGIN:
                    slips.append((n, b))
            mode = max(set(offs), key=offs.count) if offs else None
            src_step = np.abs(np.diff(src, axis=0)).mean(axis=(1, 2))
            src_rep = set(int(i + 1) for i in np.where(src_step < FREEZE_DIFF)[0])
            if slips:
                R.add(1, "FAIL", "picture slips against the source %s: %d frames match a nearby source frame better than the expected one; first at %s"
                      % (os.path.basename(src_path), len(slips), ", ".join("frame %d (%.3f s, %+d)" % (n, n / FPS, b) for n, b in slips[:6])))
            else:
                R.add(1, "PASS", "footage frames %d-%d each match source %s frame n-%d+%d (no slip over %.1f luma)"
                      % (OPENF, min(close_f, nfr) - 1, os.path.basename(src_path), OPENF, s0f, SRC_MATCH_MARGIN))
        else:
            R.add(1, "NOT-MEASURED", "spec.voice.video not found: no frame match to the source (flash and freeze scans still ran)")

        # 28 frozen
        runs = []; i = OPENF; end_scan = min(nfr - 1, cut_f)
        while i < end_scan:
            if bdiff[i] < FREEZE_DIFF and box[i + 1].std() > 2:
                j = i
                while j + 1 < end_scan and bdiff[j + 1] < FREEZE_DIFF:
                    j += 1
                runs.append((i, j + 1)); i = j + 1
            else:
                i += 1
        for (s, e) in runs:
            why = ""
            if src is not None:
                m0 = s0f + (s - OPENF)
                if m0 + (e - s) > len(src) - 1:
                    why = " (past the source's last frame %d: a held frame)" % (len(src) - 1)
                elif all((m0 + k) in src_rep for k in range(1, e - s + 1)):
                    why = " (the source repeats these frames too)"
                elif (not [n_ for n_, b_ in slips if s <= n_ <= e]) and all(0 <= m0 + k - 1 < len(src_step) and src_step[m0 + k - 1] < NEAR_STATIC_SRC for k in range(1, e - s + 1)):
                    why = " (the source is near-still here: steps %s under %.1f, and each output frame matches its own source frame, so the encoder flattened motion, not the edit)" % (
                        ", ".join("%.3f" % src_step[m0 + k - 1] for k in range(1, e - s + 1)), NEAR_STATIC_SRC)
            inherited = why.startswith(" (the source")
            R.add(28, "PASS" if inherited else "FAIL", "footage frame repeated %d time(s): output frames %d-%d (%.3f-%.3f s), frame-to-frame diff under %.2f%s"
                  % (e - s, s, e, s / FPS, e / FPS, FREEZE_DIFF, why + ("; inherited from the broadcast, not made by the edit, listed for the audit" if inherited else "")))
        if not [r_ for r_ in runs]:
            R.add(28, "PASS", "no repeated footage frame from frame %d to %d (smallest step %.3f, threshold %.2f)" % (OPENF, end_scan, float(bdiff[OPENF:end_scan].min()), FREEZE_DIFF))

    else:
        stills_nm(1, ("flash frames, frame match to the source and sync need the rendered video (clicks and words cut at edits are measured below on the mix)" if GATES else
                      "flash frames, frame match to the source, clicks and sync need the rendered video") + "; the whole-thought judgment stays with the audit")
        stills_nm(28, "frozen or held frames need the rendered video")

    # ---------------- audio ----------------
    sp = bd = gl = mix = mix2 = None
    if AUD:
        mix2 = av.audio(A_SRC, ch=2); mix = mix2.mean(axis=1)
        if GATES and abs(len(mix) / SR - dur) > 0.5:
            input_error("--mix is %.2f s long but the spec's timeline is %.2f s: the mix must start at output 0, opening included" % (len(mix) / SR, dur))
        sp = bd = None; stem_note = "no stems given"
        if a.stems and os.path.isdir(a.stems):
            # the processed stem the mix was built from: speech.wav first, then speech-vN.wav; never an unprocessed -raw file (countdown gate-d-v12: speech-raw.wav sorted first and misread the bed by 6 LU)
            cands = sorted((f for f in os.listdir(a.stems) if f.startswith("speech") and f.endswith(".wav") and "raw" not in f.lower()), key=lambda f: (f != "speech.wav", f))
            if cands:
                x = wavfile.read(os.path.join(a.stems, cands[0]))[1].astype(np.float32) / 32768.0; sp = x.mean(axis=1) if x.ndim > 1 else x
            if os.path.isfile(os.path.join(a.stems, "bed.wav")):
                x = wavfile.read(os.path.join(a.stems, "bed.wav"))[1].astype(np.float32) / 32768.0; bd = x.mean(axis=1) if x.ndim > 1 else x
            stem_note = "stems %s: %s%s" % (a.stems, cands[0] if cands else "no speech stem", " + bed.wav" if bd is not None else "")

        def win_align(a0, b0, maxlag=1.0):
            """speech stem inside [a0,b0]: lag (stem[i - lag] ~ mix[i]), least-squares gain, correlation, aligned arrays."""
            i, j = int(a0 * SR), int(b0 * SR); Lg = int(maxlag * SR)
            mseg = mix[i:j].astype(np.float64); lo = max(0, i - Lg)
            sseg = sp[lo:min(len(sp), j + Lg)].astype(np.float64)
            if len(mseg) < SR // 4 or len(sseg) < len(mseg):
                return None
            c = ss.correlate(sseg, mseg, mode="valid", method="fft"); k = int(np.argmax(c))
            s_al = sseg[k:k + len(mseg)]
            g = float((mseg * s_al).sum() / max(1e-12, (s_al * s_al).sum()))
            r = float(np.corrcoef(mseg, s_al)[0, 1]) if s_al.std() > 0 and mseg.std() > 0 else 0.0
            return dict(lag=(i - lo) - k, g=g, r=r, s=s_al, m=mseg)

        gl = win_align(O + 0.5, min(close_t, O + 20)) if sp is not None else None
        notes.append(stem_note + ("; speech stem sits %d samples behind the mix, gain %.3f, r %.3f over the footage" % (gl["lag"], gl["g"], gl["r"]) if gl else ""))
        if gl and gl["r"] < STEM_MATCH_R:
            notes.append("WARNING: the speech stem does not match this mix (r %.2f); bed rows are NOT-MEASURED where it fails" % gl["r"]);

        def bed_speech(a0, b0):
            """(speech LUFS, bed LUFS, r): bed = mix/g - aligned speech stem. Checked on v16 against its bed.wav: within 0.9 LU on the answers, 0.3 on the card."""
            if sp is None or gl is None:
                return None
            w = win_align(a0, b0)
            if w is None or (w["r"] < STEM_MATCH_R and av.lufs(w["s"]) > -50):
                return None
            return (av.lufs(w["s"]), av.lufs(w["m"] / gl["g"] - w["s"]), w["r"])

        eb = av.ebur128(A_SRC)
        R.add(20, "PASS" if LUFS_MIN <= eb["I"] <= LUFS_MAX else "FAIL", "integrated %.1f LUFS (range %.1f to %.1f), LRA %.1f LU" % (eb["I"], LUFS_MIN, LUFS_MAX, eb["LRA"]))
        R.add(20, "PASS" if eb["TP"] is not None and eb["TP"] <= TP_MAX else "FAIL", "true peak %s dBTP (limit %.1f)" % (eb["TP"], TP_MAX))

    else:
        stills_nm(20, "loudness, true peak, the bed per section and the ending need the rendered mix")

    # narration takes: placed by envelope correlation with the mix, words from the take's own envelope
    takes = []; me = av.env(mix, win=0.01) if AUD else None
    nar = spec.get("narration") or {}
    for f, s_ in zip(nar.get("files", []), nar.get("starts_after_close", [])):
        p = next((q for q in [os.path.join(short, f), os.path.join(specdir, f)] if os.path.isfile(q)), None)
        if not p:
            notes.append("narration take %s not found" % f); continue
        x = av.audio(p, ch=1); e = av.env(x, win=0.01); edb = 20 * np.log10(e + 1e-9)
        on = np.where(edb > edb.max() - 35)[0]
        exp = close_t + s_; i0 = max(0, int((exp - 0.6) / 0.01)); best = (exp, None)
        if AUD:
            best = (exp, -2.0)
            for d in range(0, 121):
                y = me[i0 + d:i0 + d + len(e)]
                if len(y) < len(e):
                    break
                rr = float(np.corrcoef(y, e)[0, 1]) if y.std() > 0 else -1
                if rr > best[1]:
                    best = ((i0 + d) * 0.01, rr)
        st0 = best[0]
        takes.append(dict(file=f, start=st0, expected=exp, r=best[1], first=st0 + on[0] * 0.01, last=st0 + (on[-1] + 1) * 0.01, path=p, dur=len(x) / SR))
        notes.append("take %s placed at %.3f (%s): words %.3f-%.3f" % (f, st0, "spec %.3f, envelope r %.2f" % (exp, best[1]) if AUD else "stills: at the spec time, not measured",
                                                                        st0 + on[0] * 0.01, st0 + (on[-1] + 1) * 0.01))

    page_ids = [p["id"] for p in frames[-1]["pages"]] if frames and frames[-1]["pages"] else []
    pwin = []
    titles = [p.get("title", p.get("id")) for p in (spec.get("card") or {}).get("pages", [])]
    for k, pid in enumerate(page_ids):
        vis = [f["t"] for f in frames if f["pages"][k]["op"] >= READ_OP and f["end"] < READ_OP]
        if vis:
            pwin.append(dict(id=titles[k] if k < len(titles) else pid, a=vis[0], b=vis[-1] + 1 / FPS, kind="page"))
    ev_ = [f["t"] for f in frames if f["end"] >= READ_OP]
    if ev_:
        pwin.append(dict(id="end card", a=ev_[0], b=dur, kind="end"))

    # 14 / 36 holds
    for k, tk in enumerate(takes):
        if not pwin:
            R.add(14, "NOT-MEASURED", "no card page window in the DOM"); break
        pg = max(pwin, key=lambda w: max(0.0, min(w["b"], tk["last"]) - max(w["a"], tk["first"])))
        hold = pg["b"] - tk["last"]; item = 36 if pg["kind"] == "end" else 14
        if not (tk["first"] >= pg["a"] - 0.1 - 1e-3 and tk["last"] <= pg["b"] + 1e-3):   # 1 ms: the DOM reports its times rounded to 0.1 ms
            R.add(14, "FAIL", "take %s words %.3f-%.3f not inside '%s' %.3f-%.3f" % (tk["file"], tk["first"], tk["last"], pg["id"], pg["a"], pg["b"]))
        R.add(item, "FAIL" if hold < HOLD_MIN_S else "PASS", "take %s words %.3f-%.3f on '%s' (up %.3f-%.3f%s): hold after the last word %.2f s (min %.1f)"
              % (tk["file"], tk["first"], tk["last"], pg["id"], pg["a"], pg["b"], ", file end" if pg["kind"] == "end" else ", until below half opacity", hold, HOLD_MIN_S))
        if k + 1 < len(takes) and tk["last"] > takes[k + 1]["first"]:
            R.add(14, "FAIL", "takes overlap: %s ends %.3f after %s starts %.3f" % (tk["file"], tk["last"], takes[k + 1]["file"], takes[k + 1]["first"]))
        if tk["start"] + tk["dur"] > dur + 0.01:
            R.add(14, "FAIL", "take %s runs past the file end (%.3f > %.3f)" % (tk["file"], tk["start"] + tk["dur"], dur))
    if not takes:
        R.add(14, "NOT-MEASURED", "no narration takes in the spec")

    if AUD:
        if takes:
            lw = takes[-1]["last"]; r50 = av.rms_db(mix2[int(lw * SR):].mean(axis=1), win=0.05)
            if len(r50):
                aud = np.where(r50 >= AUDIBLE_DBFS)[0]
                last_aud = lw + (aud[-1] + 1) * 0.05 if len(aud) else lw; silent = dur - last_aud
                for it in (36, 20):
                    R.add(it, "FAIL" if silent > TAIL_SILENT_MAX_S else "PASS", "after the last word (%.3f) the mix is audible (>= %.0f dBFS, 50 ms RMS) until %.3f: %.2f s quiet before the end (max %.1f)"
                          % (lw, AUDIBLE_DBFS, last_aud, silent, TAIL_SILENT_MAX_S))
                ref = float(np.median(r50[:max(2, len(r50) // 2)]))
                above = np.where(r50 >= ref - FADE_REF_DB)[0]
                fstart = lw + (above[-1] + 1) * 0.05 if len(above) else lw
                R.add(36, "FAIL" if dur - fstart > FADE_MAX_S + 0.05 else "PASS", "music over the end hold: median %.1f dBFS; final fade %.2f s (%.3f to the end; max %.1f)" % (ref, dur - fstart, fstart, FADE_MAX_S))
                if ref < AUDIBLE_DBFS:
                    R.add(36, "FAIL", "music over the end hold is inaudible: median %.1f dBFS (min %.0f)" % (ref, AUDIBLE_DBFS))

        def bed_row(item, label, a0, b0):
            r = bed_speech(a0, b0)
            if r is None:
                R.add(item, "NOT-MEASURED", "%s %.2f-%.2f: no speech stem that matches the mix here (needs --stems)" % (label, a0, b0)); return None
            spL, bdL, rr = r
            if not np.isfinite(spL):
                # no voice in this window (a countdown's end card): there is no speech to sit under, so the row checks that the bed is heard; item 36 checks its fade
                R.add(item, "PASS" if bdL >= BED_AUDIBLE_LUFS else "FAIL", "%s %.2f-%.2f: no speech here; bed %.1f LUFS (audible at %.0f or louder; the ending fade is item 36)" % (label, a0, b0, bdL, BED_AUDIBLE_LUFS))
                return bdL
            gap = spL - bdL
            R.add(item, "PASS" if BED_MIN_LU <= gap <= BED_MAX_LU else "FAIL", "%s %.2f-%.2f: speech %.1f LUFS, bed %.1f LUFS, %.1f LU under (range %.0f-%.0f; stem r %.2f)"
                  % (label, a0, b0, spL, bdL, gap, BED_MIN_LU, BED_MAX_LU, rr))
            return bdL
        for c in clips:
            bed_row(20, "%s %s" % ("question" if c["question"] else "answer", c["speaker"].split()[-1]), c["a"], min(c["b"], close_t))
        under = {k: bed_row(37, "under the voice, take %s" % os.path.basename(tk["file"]), tk["first"], tk["last"]) for k, tk in enumerate(takes)}
        for w in pwin:
            bed_row(31, "page window '%s'" % w["id"], w["a"], w["b"])
        for k in range(len(takes) - 1):
            a0, b0 = takes[k]["last"] + 0.05, takes[k + 1]["first"] - 0.05
            if b0 - a0 < 0.3 or under.get(k) is None:
                continue
            w = win_align(a0 - 0.6, b0 + 0.6)
            if not w:
                continue
            i0 = int(0.6 * SR); seg = (w["m"] / gl["g"] - w["s"])[i0:-i0]
            gL = av.lufs(seg) if len(seg) >= 0.4 * SR else 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-12) - 0.691
            R.add(37, "FAIL" if gL - under[k] > GAP_SWELL_MAX_LU else "PASS", "gap %.2f-%.2f between takes: bed %.1f LUFS, %.1f LU above the bed under take %s (max %.0f)"
                  % (a0, b0, gL, gL - under[k], os.path.basename(takes[k]["file"]), GAP_SWELL_MAX_LU))
        if bd is not None and gl is not None and takes:
            w = win_align(takes[0]["first"], takes[0]["last"])
            if w:
                i, j = int(takes[0]["first"] * SR), int(takes[0]["last"] * SR)
                tb = bd[max(0, i - w["lag"]):max(0, j - w["lag"])]
                notes.append("bed.wav cross-check under take %s: bed.wav %.1f LUFS vs mix-minus-speech %.1f LUFS (a gap over ~1.5 LU means the stems are another version's)"
                             % (takes[0]["file"], av.lufs(tb), av.lufs(w["m"] / gl["g"] - w["s"])))

        # clicks at edits, words cut at audio edits, sync
        d1 = np.abs(np.diff(mix)); edits = sorted(set(joins + [cut_t] + [tk["start"] for tk in takes] + [tk["start"] + tk["dur"] for tk in takes]))
        clicks = []
        for e in edits:
            loc = d1[max(0, int((e - 1) * SR)):int((e + 1) * SR)]; w_ = d1[max(0, int((e - CLICK_EDIT_WIN_S) * SR)):int((e + CLICK_EDIT_WIN_S) * SR)]
            if not len(loc) or not len(w_):
                continue
            p999 = float(np.percentile(loc, 99.9)); ratio = float(w_.max()) / p999 if p999 > 0 else 0.0
            clicks.append((e, ratio))
            if ratio > CLICK_RATIO:
                R.add(1, "FAIL", "click at the edit %.3f: first difference %.2fx the local p99.9 (max %.1fx)" % (e, ratio, CLICK_RATIO))
        R.add(1, "PASS" if all(r <= CLICK_RATIO for e, r in clicks) else "FAIL", "click scan at %d edit points: %s" % (len(clicks), ", ".join("%.2f %.2fx" % c for c in clicks)))
        if sp is not None and gl is not None:
            for e in [j for j in joins if j > O + 0.05] + [cut_t]:
                wa = win_align(e - 1.0, e + 1.0)
                if (wa is None or wa["r"] < STEM_MATCH_R) and gl is not None:
                    gi = int(e * SR) - gl["lag"]; q = sp[max(0, gi - SR // 2):max(0, gi + SR // 2)].astype(np.float64)
                    ql = 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9) if len(q) else -120.0
                    if ql < EDGE_QUIET_DBFS:
                        R.add(1, "PASS", "speech at the audio edit %.3f: the speech stem is silent over +-0.5 s (%.1f dBFS, under %.0f), so no word is there to cut" % (e, ql, EDGE_QUIET_DBFS)); continue
                if wa is None or wa["r"] < STEM_MATCH_R:
                    R.add(1, "NOT-MEASURED", "speech at the audio edit %.3f: the speech stem does not match the mix here (r %s)" % (e, "%.2f" % wa["r"] if wa else "n/a")); continue
                i = int(e * SR) - wa["lag"]; seg = sp[max(0, i - int(0.02 * SR)):max(0, i + int(0.02 * SR))]
                lvl = 20 * np.log10(np.sqrt((seg.astype(np.float64) ** 2).mean()) + 1e-9) if len(seg) else -120.0
                R.add(1, "FAIL" if lvl > EDGE_SPEECH_DBFS else "PASS", "speech at the audio edit %.3f: %.1f dBFS over +-20 ms (a word is cut above %.0f)" % (e, lvl, EDGE_SPEECH_DBFS))
        else:
            R.add(1, "NOT-MEASURED", "no speech stem: words cut at audio edits not measured (needs --stems)")
        if src is not None and spec["voice"].get("file") and os.path.isfile(os.path.join(specdir, spec["voice"]["file"])):
            sa = av.audio(os.path.join(specdir, spec["voice"]["file"]), ch=1)
            a0 = O + 1.0; b0 = min(close_t, O + 15.0); ms_ = mix[int(a0 * SR):int(b0 * SR)].astype(np.float64)
            ei = int((a0 - O + spec["voice"]["start"]) * SR); Lg = int(0.2 * SR); lo = max(0, ei - Lg)
            c = ss.correlate(sa[lo:ei + len(ms_) + Lg].astype(np.float64), ms_, mode="valid", method="fft")
            lag = (int(np.argmax(c)) - (ei - lo)) / SR
            R.add(1, "PASS" if abs(lag * FPS - (mode or 0)) <= SYNC_MAX_FRAMES else "FAIL",
                  "sync against the source: tape audio %+.1f ms from the spec mapping, picture %+d frame(s); apart by %.2f frames (max %d)" % (lag * 1000, mode or 0, abs(lag * FPS - (mode or 0)), SYNC_MAX_FRAMES))
    else:
        stills_nm(36, "music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above)")
        stills_nm(31, "the bed per card page needs the rendered mix")
        stills_nm(37, "the bed under the voice and the gap swell need the rendered mix")

    # ---------------- overlay timing ----------------
    tracks = overlay_tracks(frames)
    W = av.Whisper(a.whisper_model, tempfile.mkdtemp(dir=work))
    if AUD:
        if sp is not None and gl is not None:
            idx = np.arange(len(mix)) - gl["lag"]; ok = (idx >= 0) & (idx < len(sp)); sh = np.zeros_like(mix); sh[ok] = sp[idx[ok]]
        else:
            sh = mix
        ons = Onsets(W, A_SRC, 20 * np.log10(av.env(sh, win=0.01) + 1e-9), 0.01, O, cut_t + 0.2)
        if sp is not None and gl is not None:
            # second listen: the speech stem alone on the output clock, used only for words the mix listen does not hear (music over a quiet word)
            stem_wav = os.path.join(work, "speech-on-output-clock.wav"); wavfile.write(stem_wav, SR, sh.astype(np.float32))
            alt_args = (W, stem_wav, 20 * np.log10(av.env(sh, win=0.01) + 1e-9), 0.01, O, cut_t + 0.2)
        onset_src = "the video's audio (RMS on the %s)" % ("speech stem" if sp is not None else "mix")
    elif a.source_audio:
        # the source footage audio laid on the output clock by the spec mapping: output t = O + (spec t - voice.start)
        sa = av.audio(a.source_audio, ch=1, start=spec["voice"]["start"], dur=cut_t - O + 0.5)
        lay_a = np.concatenate([np.zeros(int(round(O * SR)), np.float32), sa]).astype(np.float32)
        src_wav = os.path.join(work, "source-on-output-clock.wav"); wavfile.write(src_wav, SR, lay_a)
        ons = Onsets(W, src_wav, 20 * np.log10(av.env(lay_a, win=0.01) + 1e-9), 0.01, O, cut_t + 0.2)
        onset_src = "the source footage audio %s placed on the output clock by the spec mapping" % os.path.basename(a.source_audio)
    else:
        ons = None
        onset_src = "the spec's own word times (no --source-audio): not measured from any audio"
    globals_ = {"alt_args": alt_args} if AUD and sp is not None and gl is not None else {}
    lands = []
    for d in tracks.values():
        for (s, e) in d["intervals"]:
            lands.append(dict(n=s, t=s / FPS, end=(e + 1) / FPS, kind=d["kind"], text=d["text"], clip=clip_at(clips, s / FPS)))
    lands.sort(key=lambda x: x["n"])
    measured = []

    alt = {}

    def onset_of(phrase, anchor):
        o0, o1 = onset_on(ons, phrase, anchor)
        if o0 is None and ons is not None and "alt_args" in globals_:
            if "o" not in alt:
                alt["o"] = Onsets(*globals_["alt_args"])
            o0, o1 = onset_on(alt["o"], phrase, anchor)
            if o0 is not None:
                o0 = dict(o0, stem_listen=True)
        return o0, o1

    def onset_on(ons, phrase, anchor):
        if ons is None:   # stills without --source-audio: the spec's own time for the words stands in for the onset
            return (dict(onset=round(anchor, 3), whisper_latest=None, rms=None, spec=True), None) if anchor is not None else (None, None)
        loc = ons.locate(phrase, anchor)
        if not loc:
            return None, None
        w0, c0, nx = loc["first"]; o0 = ons.onset(w0, nx, c0)
        if o0 is not None and loc["skipped"]:
            o0 = dict(o0, on_word=w0, allow=ONSET_SKIP_ALLOW_S * len(loc["skipped"]), skipped=" ".join(loc["skipped"]))
        wl, cl_, _ = loc["last"]; o1 = ons.onset(wl, None, cl_) if len(av.norm_words(phrase)) > 1 else o0
        for w_, o_ in ((w0, o0), (wl, o1)):
            if o_ and (w_, o_["onset"]) not in [(m[0], m[1]["onset"]) for m in measured]:
                measured.append((w_, o_))
        return o0, o1

    if ons is not None:
        # fetch every onset the loop below will ask for, WHISPER_JOBS at a time; the loop then reads them from ons.cache
        jobs = set()
        for ev in lands:
            c = ev["clip"]
            nw = None if (c is None or (c["question"] and ev["kind"] != "u")) else named_words(ev["kind"], ev["text"], spec, c, out_of)
            loc = ons.locate(nw[0], nw[1]) if nw else None
            if loc:
                w0, c0, nx = loc["first"]; jobs.add((w0, nx, c0))
                if len(av.norm_words(nw[0])) > 1:
                    jobs.add((loc["last"][0], None, loc["last"][1]))
        t_on = time.time()
        with ThreadPoolExecutor(WHISPER_JOBS) as ex:
            list(ex.map(lambda j: ons.onset(*j), sorted(jobs, key=str)))
        timing.append("onsets: %d words in %.1f s, %d parallel" % (len(jobs), time.time() - t_on, WHISPER_JOBS))
    done_u = set()
    for ev in lands:
        c = ev["clip"]
        if ev["kind"] == "u" and ev["text"] in done_u:
            continue
        nw = None if (c is None or (c["question"] and ev["kind"] != "u")) else named_words(ev["kind"], ev["text"], spec, c, out_of)
        if not nw:
            if ev["kind"] == "chip" and c is not None and not c["question"]:
                R.add(5, "PASS", "chip '%s' lands %.3f: names no words in the spec, so it has no words to land after (by design; the audit judges its moment)" % (ev["text"][:40], ev["t"]))
            elif ev["kind"] != "u":
                R.add(5, "NOT-MEASURED", "%s '%s' lands %.3f: no named words found in the spec" % (ev["kind"], ev["text"], ev["t"]))
            continue
        phrase, anchor, how = nw
        o0, o1 = onset_of(phrase, anchor)
        if not o0:
            R.add(5, "NOT-MEASURED", "%s '%s' lands %.3f: '%s' not heard near %s" % (ev["kind"], ev["text"], ev["t"], phrase, "%.2f" % anchor if anchor else "?"))
            continue
        early = o0["onset"] - ev["t"]
        how_t = "spec time, not measured" if o0.get("spec") else "whisper %.3f%s, RMS %s" % (o0["whisper_latest"], " on the speech stem alone (the mix listen missed it)" if o0.get("stem_listen") else "", o0["rms"])
        R.add(5, "FAIL" if early > EARLY_TOL_S + o0.get("allow", 0.0) else "PASS", "%s '%s' first visible %.3f vs '%s' (%s) onset %.3f%s (%s): %s %.2f s"
              % (ev["kind"], ev["text"][:40], ev["t"], phrase[:40], how, o0["onset"], " measured on '%s', allowing %.1f s for untimed '%s'" % (o0["on_word"], o0["allow"], o0["skipped"]) if o0.get("on_word") else "", how_t, "EARLY by" if early > 0 else "after by", abs(early)))
        if ev["kind"] == "u":
            done_u.add(ev["text"])
            full = next((t for (n, t, op, bx, pr) in tracks[("u", ev["text"])]["frames"] if pr is not None and pr >= 0.99), None)
            late = ev["t"] - o0["onset"]
            if late > UL_LATE_TOL_S:
                R.add(6, "FAIL", "underline '%s' starts %.3f, %.2f s after '%s' begins (%.3f): starts mid-phrase (max %.2f late)" % (ev["text"], ev["t"], late, phrase.split()[0], o0["onset"], UL_LATE_TOL_S))
            if o1 and full is not None and full < o1["onset"] - EARLY_TOL_S:
                R.add(6, "FAIL", "underline '%s' complete at %.3f, before its last word '%s' begins (%.3f)" % (ev["text"], full, phrase.split()[-1], o1["onset"]))
            elif o1 and full is not None and late <= UL_LATE_TOL_S:
                R.add(6, "PASS", "underline '%s' %.3f -> complete %.3f; words %.3f -> last word %.3f" % (ev["text"], ev["t"], full, o0["onset"], o1["onset"]))
    if ons is None:
        stills_nm(4, "word onsets taken from %s; items 5 and 6 compare each overlay with the spec's time for its words" % onset_src)
    else:
        R.add(4, "PASS" if measured else "NOT-MEASURED", "%d word onsets on %s (latest %.1f s whisper window start that still hears the word first or second, %.2f s steps, then the RMS rise): %s; %d whisper runs"
              % (len(measured), onset_src, ONSET_WIN_S, ONSET_STEP_S, "; ".join("'%s' %.3f (w %.3f%s)" % (w_, o_["onset"], o_["whisper_latest"], ("; RMS rise %.3f is inside the word before, faster-whisper word start used" % o_["rms_rejected"]) if o_.get("rms_rejected") is not None else "") for w_, o_ in measured), W.calls))

    L_, heads = spec_model(spec)
    ans = [l for l in L_ if not l.get("question")]
    tot = sum(words_count(l["text"]) for l in ans); ul = 0
    for l in ans:
        lw_ = sum(words_count(m["words"]) for m in marks_of(l)); ul += lw_
        for m in marks_of(l):
            if m["words"].lower() not in l["text"].lower():
                R.add(6, "FAIL", "mark '%s' is not in its caption '%s...'" % (m["words"], l["text"][:50]))
        if words_count(l["text"]) and lw_ / words_count(l["text"]) > UL_SENTENCE_MAX:
            R.add(6, "FAIL", "sentence %.0f%% underlined (max %.0f%%): '%s...'" % (100 * lw_ / words_count(l["text"]), 100 * UL_SENTENCE_MAX, l["text"][:60]))
    R.add(6, "FAIL" if tot and ul / tot > UL_SHARE_MAX else "PASS", "underlined %d of %d answer words = %.0f%% (max %.0f%%)" % (ul, tot, 100 * ul / max(1, tot), 100 * UL_SHARE_MAX))
    # Max, 2026-12-10: "Nothing looks underlined in those videos": the cloud Shorts shipped with 0 marks and this item passed.
    moved_ = [l for l in ans if l.get("call") in ("downplaying", "overplaying")]
    if moved_ and not ul:
        R.add(6, "FAIL", "nothing is underlined, and %d line(s) are called played down or played up: run add_marks.py on the spec" % len(moved_))
    miss = sorted(set(m["words"] for l in L_ for m in marks_of(l)) - set(k[1] for k in tracks if k[0] == "u"))
    if miss:
        R.add(6, "FAIL", "spec marks never drawn as an underline: %s" % ", ".join(miss))

    # 7 / 40
    row_kinds = ("chip", "badge", "tag", "fpill")
    for c in [c for c in clips if not c["question"]]:
        evs = [e for e in lands if e["clip"] is c and e["kind"] in row_kinds]
        bad = [(evs[i - 1], evs[i]) for i in range(1, len(evs)) if evs[i]["t"] - evs[i - 1]["t"] < CHIP_GAP_S - 0.5 / FPS]
        for p_, q_ in bad:
            R.add(40, "FAIL", "%s '%s' lands %.3f, %.2f s after %s '%s' (min %.1f s)" % (q_["kind"], q_["text"][:30], q_["t"], q_["t"] - p_["t"], p_["kind"], p_["text"][:30], CHIP_GAP_S))
        if evs and not bad:
            R.add(40, "PASS", "%s chip row lands %s" % (c["speaker"].split()[-1], ", ".join("%s %.3f" % (e["text"][:24], e["t"]) for e in evs)))
        byn = {}
        for e in [e for e in lands if e["clip"] is c and e["kind"] in row_kinds + ("note",)]:
            byn.setdefault(e["n"], []).append(e)
        for n, es in byn.items():
            if len(es) > 1:
                R.add(7, "FAIL", "%d items land in one frame, %.3f: %s" % (len(es), n / FPS, "; ".join("%s '%s'" % (e["kind"], e["text"][:30]) for e in es)))
                R.add(40, "FAIL", "same frame %.3f: %s" % (n / FPS, "; ".join("%s '%s'" % (e["kind"], e["text"][:30]) for e in es)))
        keys = {}
        for e in evs:
            keys.setdefault((e["kind"], e["text"]), []).append(e)
        live_badge = not any(x.get("seg") is not None for x in spec.get("clips", []))   # template v66: in a single answer clip the badge follows the claim scored last, so a call may return
        for k, es in keys.items():
            if len(es) > 1 and not (k[0] == "badge" and live_badge):
                R.add(7, "FAIL", "%s '%s' hidden and shown again while %s is on camera: up %s" % (k[0], k[1][:30], c["speaker"], ", ".join("%.3f-%.3f" % (e["t"], e["end"]) for e in es)))
    cover = {}
    for f in frames:
        bx = [(c["text"], c["box"]) for c in f["chips"] if c["op"] > VIS_OP] + ([(f["tag"]["text"], f["tag"]["box"])] if f["tag"] and f["tag"]["op"] > VIS_OP else []) + [(n["text"], n["box"]) for n in f["notes"] if n["op"] > VIS_OP]
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                A, B = bx[i][1], bx[j][1]
                if min(A[2], B[2]) - max(A[0], B[0]) > OVERLAP_MIN_PX and min(A[3], B[3]) - max(A[1], B[1]) > OVERLAP_MIN_PX:
                    cover.setdefault((bx[i][0], bx[j][0]), []).append(f["t"])
    for (x, y), ts in cover.items():
        R.add(7, "FAIL", "'%s' covers '%s' %.3f-%.3f" % (x[:30], y[:30], ts[0], ts[-1]))
    if 7 not in R.rows:
        R.add(7, "PASS", "no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another")

    # 8
    for d in [d for d in tracks.values() if d["kind"] == "badge"]:
        for (s, e) in d["intervals"]:
            c0 = clip_at(clips, s / FPS)
            if c0 is None or c0["question"]:
                R.add(8, "FAIL", "call '%s' shown over a question clip at %.3f" % (d["text"], s / FPS)); continue
            after = [t for (n, t, op, bx, ex) in d["frames"] if s <= n <= e and clip_at(clips, t) is not c0]
            R.add(8, "FAIL" if after else "PASS", "call '%s' up %.3f-%.3f with %s; his clip ends %.3f" % (d["text"], s / FPS, (e + 1) / FPS, c0["speaker"], c0["b"]))
    if 8 not in R.rows:
        R.add(8, "PASS", "no call badge in this cut")

    # 25
    for d in [d for d in tracks.values() if d["kind"] in ("chip", "badge", "tag", "note", "fpill")]:
        need = max(READ_MIN_S, words_count(d["text"]) / READ_WPS)
        for (s, e) in d["intervals"]:
            rd = sum(1 for (n, t, op, bx, ex) in d["frames"] if s <= n <= e and op >= READ_OP) / FPS
            if rd + 1e-6 < need:
                R.add(25, "FAIL", "%s '%s' readable (opacity >= %.1f) %.2f s from %.3f; %d words need %.2f s" % (d["kind"], d["text"][:40], READ_OP, rd, s / FPS, words_count(d["text"]), need))
    hr = []
    for f in frames:
        h = f["header"]["text"] if f["header"]["op"] >= READ_OP else ""
        if hr and hr[-1][2] == h:
            hr[-1][1] = f["t"]
        else:
            hr.append([f["t"], f["t"], h])
    for a0, b0, h in hr:
        need = max(READ_MIN_S, words_count(h) / READ_WPS)
        if h and b0 + 1 / FPS - a0 < need and b0 + 1 / FPS < dur - 0.05:
            R.add(25, "FAIL", "header '%s' up %.2f s from %.3f; needs %.2f s" % (h[:40], b0 + 1 / FPS - a0, a0, need))
    if 25 not in R.rows:
        R.add(25, "PASS", "every chip, call, tag, note and header readable for its words / %.1f wps (min %.1f s)" % (READ_WPS, READ_MIN_S))

    # 26
    for d in [d for d in tracks.values() if d["kind"] != "fpill"]:
        for (s, e) in d["intervals"]:
            bxs = [(t, bx) for (n, t, op, bx, ex) in d["frames"] if s <= n <= e and bx]
            if not bxs:
                continue
            x0, y0 = bxs[0][1][0], bxs[0][1][1]
            mv = [(t, bx) for (t, bx) in bxs if abs(bx[0] - x0) > SHIFT_MAX_PX or abs(bx[1] - y0) > SHIFT_MAX_PX]
            if mv:
                R.add(26, "FAIL", "%s '%s' moves from (%.0f,%.0f) to (%.0f,%.0f) at %.3f" % (d["kind"], d["text"][:30], x0, y0, mv[0][1][0], mv[0][1][1], mv[0][0]))
    if 26 not in R.rows:
        R.add(26, "PASS", "no chip, call, tag, note or underline moves more than %.1f px while it is up" % SHIFT_MAX_PX)

    # 33 / 41: hand-off
    lastc = [c for c in clips if not c["question"]]
    if lastc:
        lastc = lastc[-1]; fulls = []
        for d in [d for d in tracks.values() if d["kind"] in ("chip", "badge", "tag", "fpill")]:
            fr = [t for (n, t, op, bx, ex) in d["frames"] if lastc["a"] <= t < close_t and op >= FULL_OP]
            if fr:
                fulls.append((fr[0], d["kind"], d["text"]))
        if fulls:
            t0, kd, tx = max(fulls)
            R.add(33, "FAIL" if close_t - t0 + 1e-6 < LAST_FULL_MIN_S else "PASS", "last chip-row item of the last clip, %s '%s', at full opacity from %.3f: %.2f s before the fade starts at %.3f (min %.1f)"
                  % (kd, tx[:30], t0, close_t - t0, close_t, LAST_FULL_MIN_S))
    ho = []
    if V:
        fref = float(np.median(bmean[max(OPENF, close_f - 8):max(OPENF + 1, close_f - 2)]))
        paper = float(np.median(bmean[min(nfr - 1, cut_f + 3):min(nfr, cut_f + 12)])) if cut_f + 3 < nfr else None
        # the page under the footage (DOM box PNG) vs the video once the footage is gone: one luma offset between the two pipelines
        after = [n for n in range(cut_f + 1, min(nfr, cut_f + 6)) if 0 <= n - OPENF < len(frames) and frames[n - OPENF].get("boxShot")]
        boxcorr = float(np.median([bmean[n] - np.asarray(Image.open(frames[n - OPENF]["boxShot"]).convert("L"), np.float32).mean() for n in after])) if after else 0.0
    n_end = min(nfr, cut_f + 6) if V else min(OPENF + len(frames), cut_f + 6)
    for n in range(max(OPENF, close_f - 6), n_end):
        f = frames[n - OPENF] if 0 <= n - OPENF < len(frames) else None
        if f is None:
            continue
        ovs = [c["op"] for c in f["chips"]] + ([f["tag"]["op"]] if f["tag"] and f["tag"]["text"] else []) + [x["op"] for x in f["notes"]]
        alpha = None; Bk = None
        if V and f.get("boxShot"):
            Bk = float(np.asarray(Image.open(f["boxShot"]).convert("L"), np.float32).mean())
        if src is not None and Bk is not None:
            sm = float(src[min(len(src) - 1, s0f + (n - OPENF))].mean())
            if abs(Bk + boxcorr - sm) > ALPHA_MIN_CONTRAST:
                alpha = max(0.0, min(1.0, (Bk + boxcorr - bmean[n]) / (Bk + boxcorr - sm)))
        ho.append(dict(n=n, t=n / FPS, alpha=alpha, ov=max(ovs) if ovs else None, dash=f["dash"], vbox=f["vbox"], hdr=f["header"]["text"], bm=float(bmean[n]) if V else None))
    if V:
        dips = [h for h in ho if paper is not None and h["bm"] < min(paper, fref) - DARK_MARGIN]
        if dips:
            R.add(33, "FAIL", "dark box at the hand-off: footage box mean luma %s (footage ~%.0f, paper ~%.0f)" % (", ".join("%.0f at %.3f" % (h["bm"], h["t"]) for h in dips[:5]), fref, paper))
            R.add(1, "FAIL", "foreign frame at the footage-to-card switch: dark box at %s" % ", ".join("%.3f" % h["t"] for h in dips[:5]))
        elif paper is not None:
            R.add(33, "PASS", "no dark or empty box: footage box luma goes from ~%.0f to paper ~%.0f without dipping %d under either" % (fref, paper, DARK_MARGIN))
        sr_ = [h for h in ho if h["alpha"] is not None and h["ov"] is not None and close_t - 0.01 <= h["t"] <= cut_t + 0.01]
        if sr_:
            wst = max(sr_, key=lambda h: max(abs(h["alpha"] - h["ov"]), abs(h["alpha"] - h["dash"])))
            dd = max(abs(wst["alpha"] - wst["ov"]), abs(wst["alpha"] - wst["dash"]))
            R.add(33, "FAIL" if dd > FADE_SYNC_MAX else "PASS", "fade together: worst at %.3f footage %.2f (measured from the video) vs overlays %.2f, dashboard %.2f (max gap %.2f); per frame t/footage/overlays/dashboard: %s"
                  % (wst["t"], wst["alpha"], wst["ov"], wst["dash"], FADE_SYNC_MAX, ", ".join("%.3f %.2f/%.2f/%.2f" % (h["t"], h["alpha"], h["ov"], h["dash"]) for h in sr_)))
        elif not [h for h in ho if close_t - 0.01 <= h["t"] <= cut_t + 0.01 and h["ov"]]:
            R.add(33, "PASS", "fade together: no chip, tag or note is up across the fade (%.3f to %.3f), so nothing has to fade with the footage; the dark-box scan above covers the switch" % (close_t, cut_t))
        elif compilation:
            R.na(33, "kind C compilation: overlays are up at the fade but the footage opacity cannot be measured without source frames; the dark-box scan covers the switch")
        else:
            R.add(33, "NOT-MEASURED", "footage opacity across the hand-off not measurable (no source frames to compare the footage box with)")
    else:
        stills_nm(33, "the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM)")
    bad41 = [h for h in ho if h["t"] >= close_t - 1e-6 and ((h["alpha"] if h["alpha"] is not None else (h["vbox"] or 0)) > VIS_OP) and h["hdr"] != (clip_at(clips, h["t"]) or {}).get("asked")]
    if bad41:
        h = bad41[0]
        R.add(41, "FAIL", "header reads '%s' at %.3f while the footage is still %.2f opaque (question '%s')" % (h["hdr"][:40], h["t"], h["alpha"] if h["alpha"] is not None else h["vbox"], (clip_at(clips, h["t"]) or {}).get("asked", "")[:40]))
    else:
        R.add(41, "PASS", "the question header stays until the footage is gone (%.3f-%.3f checked; footage opacity %s)" % (ho[0]["t"] if ho else 0, ho[-1]["t"] if ho else 0,
                                                                                                                       "measured from the video where it could be, else the DOM's" if V else "from the DOM (stills)"))

    # 42 plain words: initials on screen (captions and quoted words are the speaker's own and are evidence)
    ok42 = {k: "default list" for k in INITIALS_OK}; ok42.update({str(k).upper(): v for k, v in (spec.get("plain_words_ok") or {}).items()})
    seen42 = {}
    for f in frames:
        txt_ = lambda v: v.get("text") if isinstance(v, dict) and (v.get("op") or 0) > VIS_OP else (v if isinstance(v, str) else None)
        lines = [txt_(f.get("header")), (f.get("header") or {}).get("k") if isinstance(f.get("header"), dict) and (f["header"].get("op") or 0) > VIS_OP else None, txt_(f.get("who"))] + [x.get("text") for k in ("notes", "chips") for x in (f.get(k) or []) if isinstance(x, dict)] + \
                [(f.get(k) or {}).get("text") if isinstance(f.get(k), dict) else None for k in ("tag", "fpill")]
        for ln in lines:
            if not isinstance(ln, str) or not ln.strip():
                continue
            bare = re.sub(r"[“\"][^”\"]*[”\"]", " ", ln)
            for tok in re.findall(r"\b[A-Z][A-Z0-9&]{1,5}\b", bare):
                if tok not in ok42:
                    seen42.setdefault(tok, (f["t"], ln.strip()[:70]))
    # 48: a name line credits a venue the viewer knows, never a web address or transcript site (countdown v13: "FACTBA.SE")
    seen48 = {}
    for f in frames:
        w_ = f.get("who") if isinstance(f.get("who"), dict) else None
        if w_ and (w_.get("op") or 0) > VIS_OP and w_.get("text"):
            for tok in re.findall(r"\b[\w-]+\.(?:se|com|org|net|gov|io|tv|us)\b", w_["text"], re.I):
                seen48.setdefault(tok, (f["t"], w_["text"][:70]))
            for tok in re.findall(r"\b[A-Z][A-Z0-9&]{1,5}\b", re.sub(r"\b[A-Z]\.?-[A-Z.]+", " ", w_["text"])):
                if tok not in ok42:
                    seen48.setdefault(tok, (f["t"], w_["text"][:70]))
    for tok, (t_, ln) in sorted(seen48.items(), key=lambda x: x[1][0]):
        R.add(48, "FAIL", "name line from %.2f credits '%s' in '%s': name the venue a viewer knows (\"White House\", \"Senate labor committee\")" % (t_, tok, ln))
    if not seen48:
        R.add(48, "PASS", "name lines carry no web address and no initials outside the known list")

    # 43: a header label up whenever footage plays; 45: each caption sits under its own speaker's name line
    blank = []
    for f in frames:
        h_ = f.get("header") if isinstance(f.get("header"), dict) else {}
        if (f.get("vbox") or 0) >= 0.9 and f["t"] < cut_t and not ((h_.get("op") or 0) > VIS_OP and ((h_.get("k") or "").strip() or (h_.get("text") or "").strip())):
            blank.append(f["t"])
    if blank:
        runs43 = []
        for t_ in blank:
            if runs43 and t_ - runs43[-1][1] <= 1.5 / FPS:
                runs43[-1][1] = t_
            else:
                runs43.append([t_, t_])
        for (x, y) in runs43:
            if y - x >= 0.2:
                R.add(43, "FAIL", "footage plays with no header label %.2f-%.2f (%.1f s): every segment shows its label, e.g. \"No. 3 \u00b7 In a speech\"" % (x, y, y - x))
    if not R.rows.get(43, {}).get("fails"):
        R.add(43, "PASS", "a header label is up whenever footage plays (%.2f-%.2f)" % (O, cut_t))
    bad45 = {}
    for f in frames:
        cp_, w_ = f.get("cap") or {}, f.get("who") or {}
        if not (isinstance(cp_, dict) and isinstance(w_, dict) and (cp_.get("op") or 0) > 0.5 and (w_.get("op") or 0) > 0.5 and cp_.get("text")):
            continue
        c_ = clip_at(clips, f["t"])
        if c_ is None:
            continue
        if "host" in (cp_.get("cls") or "").split() and not c_["question"] and c_["speaker"].split()[-1].lower() in (w_.get("text") or "").lower():
            # countdown v13 51.4: Sanders' "The whole world is." captioned as a host line inside Zandi's answer, under Zandi's name line
            bad45.setdefault(("the host (caption '%s')" % cp_["text"][:30], w_["text"][:50]), [f["t"], f["t"]])[1] = f["t"]
            continue
        if "host" in (cp_.get("cls") or "").split() and not c_["question"]:
            # 0.1.12 (countdown v16): the host's words under the host's own name line are right; the line is found by its caption text
            hl_ = next((l for l in L_ if l["speaker"] != c_["speaker"] and l["text"].strip() == cp_["text"].strip()), None)
            if hl_ and hl_["speaker"].split()[-1].lower() in (w_.get("text") or "").lower():
                continue
        if len(c_["speaker"].split()) < 2:
            continue
        if c_["speaker"].split()[-1].lower() not in (w_.get("text") or "").lower():
            bad45.setdefault((c_["speaker"], w_["text"][:50]), [f["t"], f["t"]])[1] = f["t"]
    for (spk, wt), (x, y) in sorted(bad45.items(), key=lambda q: q[1][0]):
        R.add(45, "FAIL", "%.2f-%.2f: %s's words captioned under the name line '%s'" % (x, y, spk, wt))
    if not bad45:
        R.add(45, "PASS", "every caption sits under its own speaker's name line (unnamed speakers such as 'Reporter' not judged)")
    for tok, (t_, ln) in sorted(seen42.items(), key=lambda x: x[1][0]):
        R.add(42, "FAIL", "'%s' on screen from %.2f in '%s': initials or an insider label; say what it is (\"the jobs report\", not \"BLS\"), or clear it in spec.plain_words_ok with a reason" % (tok, t_, ln))
    if not seen42:
        R.add(42, "PASS", "no initials on screen outside %d known ones and spec.plain_words_ok %s (captions and quoted words not judged; the wording itself is still the audit's)" % (len(INITIALS_OK), sorted((spec.get("plain_words_ok") or {}).keys())))

    # 9 / 10
    nd = [(f["t"], f["needle"]) for f in frames if f.get("needle") is not None and f["t"] < cut_t]
    if nd:
        steps = []
        for i in range(1, len(nd)):
            dl = abs(nd[i][1] - nd[i - 1][1]); dl = min(dl, 360 - dl)
            if clip_at(clips, nd[i][0]) is clip_at(clips, nd[i - 1][0]):
                steps.append((dl, nd[i][0]))
        mx = max(steps) if steps else (0.0, 0.0)
        ndo = [(f["t"], f["needle"], f.get("needleOp", 1)) for f in frames if f.get("needle") is not None and f["t"] < cut_t + 0.5]
        fat = {f["t"]: f for f in frames}
        for c in [c for c in clips if not c["question"]]:
            ms9 = [out_of(m["at0"]) for l in L_ if l["speaker"] == c["speaker"] for m in marks_of(l) if m.get("at0") is not None and c["a"] <= out_of(m["at0"]) < c["b"]]
            ms9 += [max(c["a"], out_of(l["call_at"]) - 1.2) for l in L_ if l["speaker"] == c["speaker"] and l.get("call") and l.get("call_at") is not None and not marks_of(l) and c["a"] <= out_of(l["at"]) < c["b"]]   # 0.1.12 (countdown v17): a scored line with no marked words counts from its call - 1.2 s (template rule 10b)
            a9 = min(ms9) if ms9 else c["a"]   # 0.1.12 (countdown v16): checklist item 9 says the needle "moves from the first marked words"; before them it must be at center (row below), so swing is judged from there
            vis = [v for (t, v, op) in ndo if a9 <= t < c["b"] - NEEDLE_SETTLE_S - 0.7 and op >= 0.9]   # and up to where the settle before the hide begins (0.7 s ease + the still tail)
            if len(vis) < FPS:
                R.add(9, "PASS", "%s %.2f-%.2f: under 1 s between his first marked words (%.2f) and the settle before the needle hides; swing not judged there" % (c["speaker"].split()[-1], c["a"], c["b"], a9))
                continue
            sw = float(np.percentile(vis, 90) - np.percentile(vis, 10)); med = float(np.median(vis))
            if sw < NEEDLE_SWING_MIN_DEG and abs(med) >= NEEDLE_CENTER_DEG:
                R.add(9, "PASS", "%s %.2f-%.2f: needle held at its reading (median %.1f deg, swing %.1f), not dead at center" % (c["speaker"].split()[-1], c["a"], c["b"], med, sw))
                continue
            R.add(9, "FAIL" if sw < NEEDLE_SWING_MIN_DEG else "PASS", "%s %.2f-%.2f: needle swings %.1f deg (10th to 90th percentile, min %.0f) while he talks%s"
                  % (c["speaker"].split()[-1], c["a"], c["b"], sw, NEEDLE_SWING_MIN_DEG, "; it looks dead on screen" if sw < NEEDLE_SWING_MIN_DEG else ""))
        # settle: before each hide (opacity drops from >= 0.9), the last NEEDLE_SETTLE_S is still
        for i in range(1, len(ndo)):
            if ndo[i - 1][2] >= 0.9 and ndo[i][2] < 0.9:
                tail = [v for (t, v, op) in ndo[:i] if t >= ndo[i - 1][0] - NEEDLE_SETTLE_S]
                mv = max([abs(tail[k] - tail[k - 1]) for k in range(1, len(tail))] or [0.0])
                R.add(9, "FAIL" if mv > NEEDLE_STILL_DEG else "PASS", "needle before it hides at %.2f: %s over the last %.1f s (largest move %.2f deg, rests at %.1f)"
                      % (ndo[i][0], "still" if mv <= NEEDLE_STILL_DEG else "still moving, never settles", NEEDLE_SETTLE_S, mv, ndo[i - 1][1]))
                call_ = (fat.get(ndo[i - 1][0]) or {}).get("vcall") or ""   # 0.1.12: the call box's words on the last visible frame
                if re.match(r"(?i)played it (up|down)", call_):
                    up_ = call_.lower().endswith("up"); rest_ = ndo[i - 1][1]; inside_ = rest_ >= NEEDLE_ARC_DEG if up_ else rest_ <= -NEEDLE_ARC_DEG
                    R.add(9, "PASS" if inside_ else "FAIL", "needle before it hides at %.2f rests at %.1f deg under '%s': %s the %s arc (it starts at %s%.1f deg)"
                          % (ndo[i][0], rest_, call_, "inside" if inside_ else "OUTSIDE, in the gray straight band or the other side of", "up" if up_ else "down", "+" if up_ else "-", NEEDLE_ARC_DEG))
        R.add(9, "FAIL" if mx[0] > NEEDLE_STEP_MAX_DEG else "PASS", "largest needle step inside a clip %.1f deg at %.3f (max %.0f)" % (mx[0], mx[1], NEEDLE_STEP_MAX_DEG))
        for c in [c for c in clips if not c["question"]]:
            ms = [out_of(m["at0"]) for l in L_ if l["speaker"] == c["speaker"] for m in marks_of(l) if m.get("at0") is not None and c["a"] <= out_of(m["at0"]) < c["b"]]
            ms += [max(c["a"], out_of(l["call_at"]) - 1.2) for l in L_ if l["speaker"] == c["speaker"] and l.get("call") and l.get("call_at") is not None and not marks_of(l) and c["a"] <= out_of(l["at"]) < c["b"]]   # 0.1.12, as above
            pre = [abs(v) for (t, v) in nd if c["a"] <= t < (min(ms) - 0.05 if ms else c["a"])]
            if pre:
                R.add(9, "FAIL" if max(pre) > NEEDLE_REST_DEG else "PASS", "%s: needle within %.1f deg of center before his first marked words at %.3f (max %.0f)" % (c["speaker"].split()[-1], max(pre), min(ms), NEEDLE_REST_DEG))
    else:
        R.add(9, "NOT-MEASURED", "no needle in this template")
    rows = {}
    for f in frames:
        c = clip_at(clips, f["t"])
        if not c or c["question"] or f["t"] >= close_t:
            continue
        for m in f.get("meter") or []:
            if m["name"] and c["speaker"].split()[-1].upper() == m["name"] and m["peak"] is not None and m["lit"] > 0:
                rows.setdefault(m["name"], []).append((f["t"], m["lit"], m["peak"]))
    for nm, rr in rows.items():
        ride = sum(1 for (t, lit, pk) in rr if 0 <= pk - (lit - 1) <= 1) / len(rr)
        R.add(10, "FAIL" if ride < PEAK_RIDE_MIN else "PASS", "%s peak box within 1 segment of the top lit segment in %.0f%% of %d frames (min %.0f%%)" % (nm, 100 * ride, len(rr), 100 * PEAK_RIDE_MIN))
    for l in L_:
        for m in marks_of(l):
            if m.get("heat") is None or m.get("at0") is None:
                continue
            nm = l["speaker"].split()[-1].upper(); lim = int(np.floor((m["heat"] + 0.125 - 1) * 4 - 0.5)) + 1 + MARK_HEAT_SLACK_SEG
            seen = [lit for (t, lit, pk) in rows.get(nm, []) if out_of(m["at0"]) <= t <= out_of(m["at1"])]
            if seen:
                R.add(10, "FAIL" if max(seen) > lim else "PASS", "'%s' marked heat %.1f: %d-%d segments lit while spoken (max %d)" % (m["words"], m["heat"], min(seen), max(seen), lim))
    if 10 not in R.rows:
        R.add(10, "NOT-MEASURED", "no heat meter rows in this template")

    # 11 / 13
    live = {}
    for f in frames:
        c = clip_at(clips, f["t"])
        if c and not c["question"] and f["t"] < close_t and re.match(r"\d", f["rh"] or ""):
            live[c["speaker"]] = re.match(r"[\d.]+", f["rh"]).group(0)
    card_hv = {}
    for l in lay["layout"]:
        for r in l["runs"]:
            if r["region"] == "card" and r["cls"].split()[:1] == ["hv"] and r["col"] >= 0 and re.match(r"\d", r["s"]):
                card_hv[r["col"]] = r["s"]
    cols = [c["speaker"] for c in (spec.get("card") or {}).get("columns", [])]
    if live and card_hv:
        for i, spk in enumerate(cols):
            lv, cv = live.get(spk), card_hv.get(i)
            if lv is None or cv is None:
                R.add(11, "NOT-MEASURED", "%s: live %s, card %s" % (spk, lv, cv)); continue
            R.add(11, "PASS" if abs(float(lv) - float(re.match(r"[\d.]+", cv).group(0))) <= NUM_TOL else "FAIL", "%s: live HEAT %s, card heat %s" % (spk, lv, cv))
    else:
        R.add(11, "NOT-MEASURED", "live heat readout or card heat value not found in the DOM (live %s, card %s)" % (live, card_hv))
    take_words = {}; listed13 = []
    for tk in takes:
        wav = os.path.join(W.tmp, "take.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", tk["path"], "-ac", "1", "-ar", "16000", wav], check=True)
        take_words[tk["file"]] = ws = W.words(wav)
        for sn in spoken_numbers(ws):
            tt = tk["start"] + sn["t"]; f = fr_at(tt)
            screen = " ".join(p["text"] for p in f["pages"] if p["op"] >= READ_OP)
            ok, shown = screen_has(sn["kind"], sn["val"], screen)
            if sn["kind"] == "int" and not ok:
                listed13.append("'%s' (%d) at %.2f, screen shows %s" % (sn["text"], sn["val"], tt, shown)); continue
            R.add(13, "PASS" if ok else "FAIL", "spoken '%s' (%s) at %.2f; on screen then: %s" % (sn["text"], sn["kind"], tt, shown))
    if listed13:
        R.add(13, "PASS", "counting numbers with no matching number on screen, listed for the audit, not failed: " + "; ".join(listed13))
    if takes:
        R.add(13, "PASS", "parsed: decimals (two point two, 2.2), percentages (forty percent, 40%%), 'N of M' / 'N out of M', and cardinals "
              "spelled to the billions or in digits; %s" % NUM_UNPARSED)
    else:
        R.add(13, "NOT-MEASURED", "no narration takes found, so no spoken number was read")

    # ---------------- layout ----------------
    sc = PHONE_W / 1080.0; agg = {}; imgs = {}

    def lay_add(item, key, t, msg):
        if (item, key) not in agg:
            agg[(item, key)] = [t, t, msg]
        else:
            agg[(item, key)][1] = t

    def ink_any(shot, bx):
        if shot not in imgs:
            imgs[shot] = np.asarray(Image.open(shot).convert("L"), np.int16)
        im = imgs[shot]; xa, xb = int(max(0, bx[0])), int(min(im.shape[1], bx[2])); ya, yb = int(max(0, bx[1])), int(min(im.shape[0], bx[3]))
        if xb <= xa or yb <= ya:
            return False
        reg = im[ya:yb, xa:xb]
        return bool((np.abs(reg - np.median(reg)) > INK_DELTA).any())

    def ink_rows(shot, bx):
        if shot not in imgs:
            imgs[shot] = np.asarray(Image.open(shot).convert("L"), np.int16)
        im = imgs[shot]; xa, xb = int(max(0, bx[0])), int(min(im.shape[1], bx[2])); ya, yb = int(max(0, bx[1])), int(min(im.shape[0], bx[3]))
        if xb <= xa or yb <= ya:
            return None
        reg = im[ya:yb, xa:xb]; bg = np.median(np.concatenate([reg[0], reg[-1]]))
        ink = np.where((np.abs(reg - bg) > INK_DELTA).any(axis=1))[0]
        return (ya + ink[0], ya + ink[-1]) if len(ink) else None

    def ink_cols(shot, bx):
        if shot not in imgs:
            imgs[shot] = np.asarray(Image.open(shot).convert("L"), np.int16)
        im = imgs[shot]; xa, xb = int(max(0, bx[0])), int(min(im.shape[1], bx[2])); ya, yb = int(max(0, bx[1])), int(min(im.shape[0], bx[3]))
        if xb <= xa or yb <= ya:
            return None
        reg = im[ya:yb, xa:xb]; bg = np.median(np.concatenate([reg[:, 0], reg[:, -1]]))
        ink = np.where((np.abs(reg - bg) > INK_DELTA).any(axis=0))[0]
        return (xa + ink[0], xa + ink[-1]) if len(ink) else None

    def s3(bx):   # a 1080 box on the phone render: floor the start, ceil the end, so a glyph's antialiased edge stays inside
        return [np.floor(bx[0] * sc), np.floor(bx[1] * sc), np.ceil(bx[2] * sc), np.ceil(bx[3] * sc)]

    smallest320 = []

    for l in lay["layout"]:
        t = l["t"]; rs = [r for r in l["runs"] if not r.get("occ")]   # text painted over by another layer is not on screen
        for g in l.get("gfx") or []:
            sv = g["svg"]
            for rc in g["rects"]:
                b = rc["box"]
                if b[0] < sv[0] - 0.5 or b[1] < sv[1] - 0.5 or b[2] > sv[2] + 0.5 or b[3] > sv[3] + 0.5:
                    lay_add(17, "gclip:%s:%s" % (g["label"], rc["peak"]), t, "dashboard %s for %s cut by its SVG: box (%.0f,%.0f)-(%.0f,%.0f), SVG (%.0f,%.0f)-(%.0f,%.0f)"
                            % ("peak box" if rc["peak"] else "bar", g["label"], b[0], b[1], b[2], b[3], sv[0], sv[1], sv[2], sv[3]))
            lb = g["lbox"]; rs_ = [rc["box"] for rc in g["rects"] if min(rc["box"][3], lb[3]) - max(rc["box"][1], lb[1]) > 0]
            if rs_:
                gap = min(max(b[0] - lb[2], lb[0] - b[2]) for b in rs_)
                if gap < INK_GAP_MIN_PX:
                    lay_add(17, "glab:" + g["label"], t, "dashboard label '%s' %.0f px from its bars (min %d)" % (g["label"], gap, INK_GAP_MIN_PX))
        for r in rs:
            k = r["s"][:40]
            if (r["x0"] < SAFE_BOX[0] - 1 or r["x1"] > SAFE_BOX[1] + 1 or r["y0"] < SAFE_BOX[2] - 1 or r["y1"] > SAFE_BOX[3] + 1):
                lay_add(17, "out:" + k, t, "'%s' outside the safe box: (%d,%d)-(%d,%d)" % (k, r["x0"], r["y0"], r["x1"], r["y1"]))
            if r["clip"]:
                cb = r["clip"]; cut_ink = []
                if l.get("shot"):
                    xa, xb = max(r["x0"], cb[0]), min(r["x1"], cb[2]); ya, yb = max(r["y0"], cb[1]), min(r["y1"], cb[3])
                    for side, band in (("bottom", [xa, cb[3] - CLIP_BAND_PX, xb, cb[3]]), ("top", [xa, cb[1], xb, cb[1] + CLIP_BAND_PX]),
                                       ("right", [cb[2] - CLIP_BAND_PX, ya, cb[2], yb]), ("left", [cb[0], ya, cb[0] + CLIP_BAND_PX, yb])):
                        over = {"bottom": r["y1"] > cb[3] + 1, "top": r["y0"] < cb[1] - 1, "right": r["x1"] > cb[2] + 1, "left": r["x0"] < cb[0] - 1}[side]
                        if over and ink_any(l["shot"], band):
                            cut_ink.append(side)
                if cut_ink or not l.get("shot"):
                    lay_add(17, "clip:" + k, t, "'%s' clipped by its box at the %s edge%s" % (k, "/".join(cut_ink) or "?", "" if cut_ink else " (line box only, no page image)"))
            if l.get("shot320"):
                b3 = s3([r["x0"], r["y0"], r["x1"], r["y1"]]); q = ink_rows(l["shot320"], b3)
                if q is None and l.get("shot") and ink_any(l["shot"], [r["x0"], r["y0"], r["x1"], r["y1"]]):
                    lay_add(17, "wash320:" + k, t, "'%s' (%.0f px at 1080) has ink at 1080 but none on the %d px phone render (washes out)" % (k, r["fs"], PHONE_W))
                elif q is not None and len(re.sub(r"[^A-Za-z0-9]", "", k)) >= 2:   # a lone '.' or quote mark is not a text size
                    smallest320.append((q[1] - q[0] + 1, r["fs"], k, t))
                if r["clip"]:
                    cb3 = s3(r["clip"]); cut3 = []
                    for side, band, over in (("bottom", [b3[0], cb3[3] - PHONE_CLIP_BAND_PX, b3[2], cb3[3]], r["y1"] > r["clip"][3] + 1),
                                             ("right", [cb3[2] - PHONE_CLIP_BAND_PX, b3[1], cb3[2], b3[3]], r["x1"] > r["clip"][2] + 1)):
                        if over and ink_any(l["shot320"], band):
                            cut3.append(side)
                    if cut3:
                        lay_add(17, "clip320:" + k, t, "'%s' clipped at the %s edge on the %d px phone render" % (k, "/".join(cut3), PHONE_W))
            if r["region"] == "dash" and r["fs"] < DASH_MIN_PX - 0.5:
                lay_add(18, "fs:" + k, t, "dashboard '%s' at %.1f px (min %d)" % (k, r["fs"], DASH_MIN_PX))
            if r["region"] == "card" and "hfeet" in r["cls"] + " " + r["owner"] and r["fs"] < CARD_SCALE_MIN_PX - 0.5:
                lay_add(35, "sc:" + k, t, "card scale label '%s' at %.1f px (min %d)" % (k, r["fs"], CARD_SCALE_MIN_PX))
            if r["region"] == "card" and r["fs"] < TEXT_MIN_PX - 0.5:
                lay_add(35, "ct:" + k, t, "card text '%s' at %.1f px (min %d)" % (k, r["fs"], TEXT_MIN_PX))
            if r["region"] in ("live", "header") and r["fs"] < TEXT_MIN_PX - 0.5:
                lay_add(17, "lt:" + k, t, "text '%s' at %.1f px (floor %d)" % (k, r["fs"], TEXT_MIN_PX))
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                A, B = rs[i], rs[j]
                if any(min(p[2], q[2]) - max(p[0], q[0]) > OVERLAP_MIN_PX and min(p[3], q[3]) - max(p[1], q[1]) > OVERLAP_MIN_PX for p in A["rects"] for q in B["rects"]):
                    lay_add(17, "ov:%s|%s" % (A["s"][:20], B["s"][:20]), t, "'%s' overlaps '%s'" % (A["s"][:30], B["s"][:30])); continue
                hx = min(A["x1"], B["x1"]) - max(A["x0"], B["x0"]); gy = max(A["y0"], B["y0"]) - min(A["y1"], B["y1"])
                if hx > 0 and -OVERLAP_MIN_PX <= gy < NEAR_PX and l.get("shot") and A.get("comp", A["owner"]) != B.get("comp", B["owner"]):
                    top, bot = (A, B) if A["y0"] < B["y0"] else (B, A)
                    x_a, x_b = max(top["x0"], bot["x0"]), min(top["x1"], bot["x1"])
                    ra = ink_rows(l["shot"], [x_a, top["y0"], x_b, top["y1"]]); rb = ink_rows(l["shot"], [x_a, bot["y0"], x_b, bot["y1"]])
                    if ra and rb and rb[0] - ra[1] - 1 < INK_GAP_MIN_PX:
                        g = rb[0] - ra[1] - 1
                        lay_add(17, "touch:%s|%s" % (top["s"][:20], bot["s"][:20]), t, "'%s' and '%s' ink %d px apart at 1080 (%.1f px at %d; min %d)" % (top["s"][:30], bot["s"][:30], g, g * sc, PHONE_W, INK_GAP_MIN_PX))
                    if l.get("shot320"):   # the same pair on the phone render: ink with no clear phone pixel between reads as one blot
                        qa = ink_rows(l["shot320"], s3([x_a, top["y0"], x_b, top["y1"]])); qb = ink_rows(l["shot320"], s3([x_a, bot["y0"], x_b, bot["y1"]]))
                        if qa and qb and qb[0] - qa[1] - 1 < PHONE_INK_GAP_MIN_PX:
                            lay_add(17, "touch320:%s|%s" % (top["s"][:20], bot["s"][:20]), t, "'%s' and '%s' ink %d px apart on the %d px phone render (min %d)"
                                    % (top["s"][:30], bot["s"][:30], qb[0] - qa[1] - 1, PHONE_W, PHONE_INK_GAP_MIN_PX))
                vy_ = min(A["y1"], B["y1"]) - max(A["y0"], B["y0"]); gx_ = max(A["x0"], B["x0"]) - min(A["x1"], B["x1"])
                if vy_ > 4 and -OVERLAP_MIN_PX <= gx_ < NEAR_PX and l.get("shot320") and A.get("comp", A["owner"]) != B.get("comp", B["owner"]):
                    lf, rt = (A, B) if A["x0"] < B["x0"] else (B, A)
                    y_a, y_b = max(lf["y0"], rt["y0"]), min(lf["y1"], rt["y1"])
                    qa = ink_cols(l["shot320"], s3([lf["x0"], y_a, lf["x1"], y_b])); qb = ink_cols(l["shot320"], s3([rt["x0"], y_a, rt["x1"], y_b]))
                    if qa and qb and qb[0] - qa[1] - 1 < PHONE_INK_GAP_MIN_PX:
                        lay_add(17, "side320:%s|%s" % (lf["s"][:20], rt["s"][:20]), t, "'%s' and '%s' side by side, ink %d px apart on the %d px phone render (min %d)"
                                % (lf["s"][:30], rt["s"][:30], qb[0] - qa[1] - 1, PHONE_W, PHONE_INK_GAP_MIN_PX))
                vy = min(A["y1"], B["y1"]) - max(A["y0"], B["y0"]); gx = max(A["x0"], B["x0"]) - min(A["x1"], B["x1"])
                if A["region"] == B["region"] == "card" and min(A["col"], B["col"]) >= 0 and A["col"] != B["col"] and vy > 4 and 0 <= gx < COL_GAP_MIN_PX:
                    lay_add(38, "gut:%s|%s" % (A["s"][:20], B["s"][:20]), t, "'%s' and '%s' on one line %d px apart across the columns (min %d)" % (A["s"][:25], B["s"][:25], gx, COL_GAP_MIN_PX))
        hdr = [r for r in rs if r["region"] == "header"]
        if hdr and not l["endUp"] and t < close_t and l.get("shot"):
            ys = [ir[1] for ir in (ink_rows(l["shot"], [r["x0"], r["y0"], r["x1"], r["y1"]]) for r in hdr) if ir]
            if ys and vb["y"] - max(ys) - 1 < HEADER_GAP_MIN_PX:
                lay_add(19, "hdr", t, "question header ink ends y %d, %d px above the footage (min %d)" % (max(ys), vb["y"] - max(ys) - 1, HEADER_GAP_MIN_PX))
        byc = {}
        for r in rs:
            if r["region"] == "card" and r["col"] >= 0 and r["cls"]:
                byc.setdefault((r["cls"].split()[0], r["col"]), []).append(r)   # first class: 'k d' and 'k u' are the same row
        for (cls, col), lst in byc.items():
            if col == 0 and byc.get((cls, 1)):
                y0_, y1_ = min(r["y0"] for r in lst), min(r["y0"] for r in byc[(cls, 1)])
                if abs(y0_ - y1_) > ROW_ALIGN_PX:
                    lay_add(29, "row:" + cls, t, "card rows '.%s' start y %d (left) vs %d (right), %d px apart (max %d)" % (cls, y0_, y1_, abs(y0_ - y1_), ROW_ALIGN_PX))
    # 17 touching, painted overlay boxes: the chip row, the tag and the notes are drawn with borders and accent bars, so two of them can
    # touch while their text ink sits clear (AUDIT-v14, 29.23-31.37: tag and note bars 3 px apart, text 12 px apart). Every frame, at 1080.
    for f in frames:
        bx = [("chip", c["text"], c["box"]) for c in f["chips"] if c["op"] >= READ_OP] + ([("tag", f["tag"]["text"], f["tag"]["box"])] if f["tag"] and f["tag"]["op"] >= READ_OP and f["tag"]["text"] else []) \
             + [("note", n_["text"], n_["box"]) for n_ in f["notes"] if n_["op"] >= READ_OP]
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                (ka, ta, A), (kb, tb, B) = bx[i], bx[j]
                if ka == kb == "note":
                    continue   # the notes are one stacked list whose bars are drawn to run on; their text is measured above
                ox = min(A[2], B[2]) - max(A[0], B[0]); oy = min(A[3], B[3]) - max(A[1], B[1])
                g = -oy if ox > 0 else (-ox if oy > 0 else None)
                if g is not None and -OVERLAP_MIN_PX <= g < ELEM_GAP_MIN_PX:
                    lay_add(17, "elem:%s|%s" % (ta[:20], tb[:20]), f["t"], "%s '%s' and %s '%s' painted boxes (text plus border or accent bar) %.1f px apart at 1080 (%.1f px at %d; min %d)"
                            % (ka, ta[:30], kb, tb[:30], g, g * sc, PHONE_W, ELEM_GAP_MIN_PX))
    for (item, key), (t0, t1, msg) in sorted(agg.items(), key=lambda kv: (kv[0][0], kv[1][0])):
        R.add(item, "FAIL", "%s, %.2f-%.2f" % (msg, t0, t1))
    for it, msg in [(17, "no text outside the safe box, clipped, overlapping, or touching (ink < %d px; painted overlay boxes < %d px) in %d half-second frames at 1080 and on the %d px phone render; text floor %d px" % (INK_GAP_MIN_PX, ELEM_GAP_MIN_PX, len(lay["layout"]), PHONE_W, TEXT_MIN_PX)),
                    (18, "every dashboard text run >= %d px" % DASH_MIN_PX), (35, "card scale labels >= %d px, card text >= %d px" % (CARD_SCALE_MIN_PX, TEXT_MIN_PX)),
                    (38, "card column text >= %d px apart" % COL_GAP_MIN_PX), (29, "matching card rows start within %d px across the columns" % ROW_ALIGN_PX)]:
        if it not in R.rows:
            R.add(it, "PASS", msg)
    sm3 = sorted(smallest320)[:3]
    R.add(17, "PASS", "phone render: %d half-second frames rasterized at %d px wide (device scale %d/1080); smallest text there %s. Checklist 17 sets no size floor "
          "at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found"
          % (sum(1 for l in lay["layout"] if l.get("shot320")), PHONE_W, PHONE_W, "; ".join("'%s' %d px tall (%.0f px at 1080) at %.2f" % (k_, h_, fs_, t_) for h_, fs_, k_, t_ in sm3) or "none"))
    for w in [w for w in pwin if w["kind"] == "page"]:
        bots = [max([r["y1"] for r in l["runs"] if r["region"] == "card"] or [0]) for l in lay["layout"] if w["a"] <= l["t"] <= w["b"]]
        if bots:
            bot = float(np.median(bots)); blank = (SAFE_BOX[3] - bot) / (SAFE_BOX[3] - vb["y"])
            R.add(19, "FAIL" if blank > PAGE_BLANK_MAX and w["b"] - w["a"] >= PAGE_BLANK_MIN_S else "PASS", "page '%s' text ends y %.0f: %.0f%% of y %d-%d blank for %.1f s (max %.0f%%)"
                  % (w["id"], bot, 100 * blank, vb["y"], SAFE_BOX[3], w["b"] - w["a"], 100 * PAGE_BLANK_MAX))
    if 19 not in R.rows:
        R.add(19, "PASS", "header clear of the footage")

    # ---------------- text lints ----------------
    british = load_spelling()
    if british is None:
        notes.append("spelling list %s not found: British-spelling lint skipped" % SPELLING_MODULE)

    def lint(path, label, words=True):
        txt = open(path, encoding="utf-8").read()
        for i, ln in enumerate(txt.splitlines(), 1):
            for ch, nm in DASHES.items():
                if ch in ln:
                    R.add(22, "FAIL", "%s line %d has an %s: '%s'" % (label, i, nm, ln.strip()[:80]))
            if words:
                for w in BANNED:
                    if re.search(r"\b%s\b" % w, ln, re.I):
                        R.add(22, "FAIL", "%s line %d uses '%s': '%s'" % (label, i, w, ln.strip()[:80]))
                for brit, amer in (british(ln) if british else []):
                    R.add(22, "FAIL", "%s line %d spelling '%s' (US: %s)" % (label, i, brit, amer))
        return txt

    STAMP = re.compile(r"(20\d\d-\d\d-\d\d)|~\s?([01]?\d|2[0-3]):([0-5]\d)(?:\s?-\s?([01]?\d|2[0-3]):([0-5]\d))?|\b([01]?\d|2[0-3]):([0-5]\d)(?:\s?-\s?([01]?\d|2[0-3]):([0-5]\d))?\s?(?:PST|PT)\b|\b([01]?\d|2[0-3]):([0-5]\d)-([01]?\d|2[0-3]):([0-5]\d)\b")

    def stamps(path, label, item):
        mt = dt.datetime.fromtimestamp(os.path.getmtime(path)); cur = mt.date(); bad = n = 0
        for i, ln in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
            for m in STAMP.finditer(ln):
                if m.group(1):
                    cur = dt.date.fromisoformat(m.group(1)); continue
                g = [int(x) for x in m.groups()[1:] if x is not None]
                if len(g) < 2:
                    continue
                hh, mm = (g[2], g[3]) if len(g) >= 4 else (g[0], g[1])
                when = dt.datetime.combine(cur, dt.time(hh, mm)); n += 1
                if when > mt + dt.timedelta(minutes=1):
                    bad += 1
                    R.add(item, "FAIL", "%s line %d stamps %s, later than the file's write time %s: '%s'" % (label, i, when.strftime("%Y-%m-%d %H:%M"), mt.strftime("%Y-%m-%d %H:%M"), ln.strip()[:90]))
        if not bad:
            R.add(item, "PASS", "%s: %d clock stamps, none later than its write time %s" % (label, n, mt.strftime("%Y-%m-%d %H:%M")))

    cut_text = " ".join([(spec.get("opening") or {}).get("top", ""), (spec.get("opening") or {}).get("bottom", "")] + [l["text"] for l in L_] + [l.get("note") or "" for l in L_]
                        + [c.get("asked", "") for c in spec["clips"]] + [c.get("who", "") for c in spec["clips"]] + [p["text"] for p in frames[-1]["pages"]]
                        + [d["text"] for d in tracks.values()] + [w for ws in take_words.values() for (w, x_, y_) in ws])
    cut_words = set(av.norm_words(re.sub(r"<[^>]+>", " ", cut_text)))
    # 38: "Just the facts" (Max 2026-12-17: "any video from here on out gets it"): spec.justFacts is valid and the opening card shows it word for word
    st38, msgs38 = facts_block.short_row(spec, (short, os.path.basename(a.spec), spec.get("id", "")), av.norm_words)
    if st38 == "N/A": R.na(38, msgs38[0])
    else:
        for m38 in msgs38: R.add(38, st38, m38)
    if a.package and os.path.isfile(a.package):
        txt = lint(a.package, "package"); stamps(a.package, "package", 34)
        if SCORING_LINE not in txt:
            R.add(22, "FAIL", "package does not describe the scoring as '%s'" % SCORING_LINE)
        # a vertical video under 3 minutes is a Short; YouTube shows no chapters on a Short (countdown build 2026-12-07)
        chap = [ln.strip() for ln in txt.splitlines() if re.match(r"^\s*[-*]?\s*\(?\d{1,2}:\d{2}(:\d{2})?\)?\s+\S", ln)]
        if any(re.match(r"^[-*]?\s*\(?0?0:00", c) for c in chap):
            R.add(22, "FAIL", "package has a chapter list (%d timestamp lines from '%s'); a Short carries no chapters" % (len(chap), chap[0][:40]))
        if not V:
            stills_nm(30, "no rendered video yet for the package to name")
        elif stem in txt:
            R.add(30, "PASS", "package names %s" % os.path.basename(a.video))
        else:
            R.add(30, "FAIL", "package does not name %s (it names %s)" % (os.path.basename(a.video), ", ".join(sorted(set(re.findall(r"[\w-]+-v\d+[\w.-]*\.mp4", txt)))) or "no video file"))
        m = re.search(r"## Tags\s*\n(.+?)(\n##|\Z)", txt, re.S)
        if m:
            tags = [x.strip() for x in m.group(1).replace("\n", " ").split(",") if x.strip()]
            missing = [tg for tg in tags if tg.lower() not in GENERIC_TAGS and not all((w in cut_words or w.rstrip("s") in cut_words) for w in av.norm_words(tg))]
            R.add(30, "PASS", "left to the judgment audit, every tag names something in this cut: %d tags; not word-for-word in the cut (captions, overlays, card, "
                  "narration), for the audit to judge: %s" % (len(tags), ", ".join(missing) or "none"))
        else:
            R.add(30, "PASS", "left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package")
        pn = sorted(set(float(x) for x in re.findall(r"\b\d\.\d\b", txt)))
        scr = set(round(float(x), 1) for x in re.findall(r"\d+\.\d+", " ".join(p["text"] for p in frames[-1]["pages"]) + " " + " ".join(f["rh"] for f in frames)))
        for x in pn:
            R.add(23, "PASS" if round(x, 1) in scr else "FAIL", "package number %.1f %s on screen" % (x, "is" if round(x, 1) in scr else "is NOT"))
        if not pn:
            R.add(23, "PASS", "no decimal number in the package")
    else:
        for it in (22, 23, 30, 34):
            R.add(it, "NOT-MEASURED", "no --package given")
    if a.social and os.path.isfile(a.social):
        stx = lint(a.social, "social"); stamps(a.social, "social", 34)
        m = re.search(r"## X[^\n]*\n(.+?)(\n## |\Z)", stx, re.S)
        if m:
            nX = len(re.sub(r"https?://\S+", "x" * X_URL_CHARS, m.group(1).strip()))
            R.add(22, "FAIL" if nX > X_MAX_CHARS else "PASS", "X post %d characters with each URL counted as %d (max %d)" % (nX, X_URL_CHARS, X_MAX_CHARS))
    else:
        R.add(22, "NOT-MEASURED", "no --social given")
    lint(a.spec, "spec", words=False); stamps(a.spec, "spec", 34)
    if rulings:
        stamps(rulings, "RULINGS.md", 39)
    else:
        R.add(39, "NOT-MEASURED", "no RULINGS.md")

    # ---------------- kind C (compilation / countdown): no narrator (Max 2026-12-07 "No narrator for countdowns"), no pair, no card ----------------
    if compilation:
        R.na(13, "kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, \"No narrator for countdowns\")")
        R.na(14, "kind C compilation: no narrator, so no narration pages to time")
        R.na(11, "kind C compilation: no report card, so no card heat to match the live heat against")
    # ---------------- report ----------------
    for it, why in PARTIAL_NOTES.items():
        if it in R.rows:
            R.rows[it]["partial"] = why
    rows_ = [R.rows[k] for k in sorted(R.rows)]
    nfail = sum(1 for r in rows_ if r["status"] == "FAIL")
    nnm = sum(1 for r in rows_ if r["status"] == "NOT-MEASURED")
    nna = sum(1 for r in rows_ if r["status"] == "N/A")
    if GATES:
        overall, code = ("GATES FAIL", 1) if nfail else ("GATES PASS", 0)
    elif not V:
        overall, code = ("STILLS FAIL", 1) if nfail else ("STILLS PASS", 0)
    elif nfail:
        overall, code = "FAIL", 1
    elif nnm:
        overall, code = "INCOMPLETE", 3
    else:
        overall, code = "PASS", 0
    uncovered = [i for i in range(1, CHECKLIST_ITEMS + 1) if i not in R.rows]
    if compilation:
        NOT_COVERED.update({3: "N/A for a kind C compilation (no pair)", 12: "N/A for a kind C compilation (no narrator)"})
    runtime = time.time() - t_start
    res = dict(video=os.path.abspath(a.video) if V else None, video_md5=video_md5, spec=os.path.abspath(a.spec), spec_md5=spec_md5, template=tpl,
               mode="gates" if GATES else ("stills" if not V else "video"), mix=os.path.abspath(a.mix) if a.mix else None, checked_at=dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
               runtime_s=round(runtime, 1), whisper_runs=W.calls, whisper_cache_hits=W.hits, item_secs={str(k): round(v, 1) for k, v in R.secs.items()}, timing=timing, overall=overall, exit_code=code, fails=nfail, not_measured=nnm, not_applicable=nna, rows=rows_, notes=notes,
               not_covered={str(i): NOT_COVERED.get(i, "not machine-checkable here") for i in uncovered},
               thresholds={k: v for k, v in globals().items() if k.isupper() and isinstance(v, (int, float, tuple, list, str, set)) and k not in ("ITEM_TITLES",)})
    stem_out = os.path.join(a.out, "check-%s" % stem)
    json.dump(res, open(stem_out + ".json", "w"), indent=1, default=lambda o: sorted(o) if isinstance(o, set) else str(o))
    verdict_rule = ("GATES verdict: the pre-render gate on the final mix as encoded; GATES PASS means render once. Frame items (flashes, freezes, sync) still need the rendered video" if GATES else
                    "STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills)" if not V else
                    "PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3)")
    md = ["# short-check: %s" % (os.path.basename(a.video) if V else os.path.basename(a.spec) + (" (gates)" if GATES else " (stills)")), "",
          "- video: %s" % (os.path.abspath(a.video) if V else "none (stills)"),
          "- video_md5: %s" % (video_md5 or "none (stills)"),
          "- spec: %s" % os.path.abspath(a.spec),
          "- spec_md5: %s" % spec_md5, "",
          "Checked %s; spec %s; template %s; runtime %.0f s, %d whisper runs (%d cache hits). Overall: **%s** (%d item%s FAIL, %d NOT-MEASURED; exit %d). %s."
          % (res["checked_at"], os.path.basename(a.spec), os.path.basename(tpl), runtime, W.calls, W.hits, overall, nfail, "" if nfail == 1 else "s", nnm, code, verdict_rule), "",
          "| # | Item | Result | Evidence |", "|---|---|---|---|"]
    for r in rows_:
        ev = [e.replace("|", "/") for e in (r["fails"] if r["status"] == "FAIL" else r["evidence"])]
        md.append("| %d | %s%s | %s | %s |" % (r["item"], r["title"], " (partial: %s)" % r["partial"] if r.get("partial") else "", "**%s**" % r["status"] if r["status"] != "PASS" else "PASS",
                                             "<br>".join(ev[:14]) + (" <br>(+%d more in the JSON)" % (len(ev) - 14) if len(ev) > 14 else "")))
    md += ["", "## Not covered here (the judgment audit runs these)", ""] + ["- %d: %s" % (i, NOT_COVERED.get(i, "not machine-checkable here")) for i in uncovered]
    md += ["", "## Notes", ""] + ["- " + n for n in notes]
    md += ["", "## Timing (seconds spent before each item's results were added; the slow items lead)", ""] + timing + \
          ["- item %s: %.1f s" % (k, v) for k, v in sorted(R.secs.items(), key=lambda x: -x[1])[:12]]
    open(stem_out + ".md", "w").write("\n".join(md) + "\n")
    print("%s: %s (%d FAIL, %d NOT-MEASURED) in %.0f s -> %s.md; exit %d" % (stem, overall, nfail, nnm, runtime, stem_out, code))
    sys.exit(code)

if __name__ == "__main__":
    main()
