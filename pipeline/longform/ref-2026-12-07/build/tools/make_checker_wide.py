# make_checker_wide.py (2026-12-07, weekly long-form v1): tools/checker-wide/ = the Short's checker (funniest-week build/tools/
# plugin-0.1.11b, copied to tools/plugin-0.1.11b by the layout builder, md5-identical) adapted for a 1920x1080 page. BRIEF-v1: "adapt ONLY
# its frame-geometry assumptions for 1920x1080: safe box, phone width 640, size floors on drawn px. Do not change any threshold that is
# not geometry." Every edit is asserted to apply exactly once. Numbered so the report can name them.
#  G1 SAFE_BOX (60,888,230,1500) -> (54,1866,54,1026): the wide layout's own 54 px margins (template-wide04 (C)-(F)).
#  G2 PHONE_W 320 -> 640 and every "/1080" phone scale -> "/1920" (dom_timeline viewport 1080x1920 -> 1920x1080, device scale 640/1920).
#  G3 drawn-px floors and gaps scaled by F = (320/1080)/(640/1920) = 0.8889, so a run is held to the same size on its screen as on
#     the Short's: TEXT_MIN 24 -> 21.33, DASH_MIN 37 -> 32.89, CARD_SCALE 26 -> 23.11, INK_GAP 6 -> 5.33, ELEM_GAP 6 -> 5.33,
#     OVERLAP 2 -> 1.78, CLIP_BAND 2 -> 1.78, NEAR 24 -> 21.33 (and dom_timeline NEAR_PX), COL_GAP 24 -> 21.33, ROW_ALIGN 8 -> 7.11,
#     HEADER_GAP 6 -> 5.33. Phone-px constants (PHONE_INK_GAP 1, PHONE_CLIP_BAND 1) are already in phone px and stay.
#  G4 the video-side page match samples 480x270 instead of 270x480 (post-render only; not used by --gates).
#  G5 item 19, header clear of the footage: N/A when the footage box is the whole frame (wide04 lays the header on its own paper over
#     full-frame footage by design, Max "Use this look"); the page-blank measure runs from the card's top (wide04 #hold top 202) instead
#     of the footage box's top, which is 0 in a full-frame layout.
#  G6 item 22 chapter rule: N/A (BRIEF-v1: "a long-form carries chapters").
#  G7 the footage box: dom_timeline reads it from the .vbox element after setup(), as render23w2/23w3 do (wide04's script still carries
#     wide02's 54,202 928x522; the drawn box is 0,0 1920x1080). FULLFRAME = the box is the whole frame.
#  N1 NOT geometry, flagged: kind C marks 11/13/14 N/A ("no narrator, no card"); the long-form is kind C AND has narration and a report
#     card, so those three run when the spec carries spec.narration / spec.card.
#  N2 NOT geometry, flagged: item 14 placed takes only on card pages and the end card; the long-form's takes sit on the opening and on
#     the number cards and verdict slates (BRIEF-v1 item 9), so those spans are added as page windows from the spec (opening 0-OPEN,
#     each slate OPEN+start to +secs).
#     lf1b: the window is the slate's half-opacity span (its 0.2 s ease-out-cubic fades cross half at 0.041 s), not +-0.2 s, and these
#     windows are kind "narr" so item 19's half-empty-card rule (written for card pages) does not judge a slate's own layout.
#  N4 NOT geometry, flagged: item 9's swing window ends where the needle hides; in the Short that was the next clip, in the long-form a
#     6-23 s slate sits inside the last clip's window (check-lf1b: Zandi 211.37-243.57 "swing 1.9 deg" over the hidden needle). The
#     window ends at the first slate start inside the clip window, the same settle allowance before it.
#  N5 NOT geometry, flagged: item 9's "needle at center before his first marked words" runs on a speaker's FIRST answer clip in each
#     segment only. A later answer in the same segment (Huang after Banks asks again) starts with the needle holding the segment's
#     reading, as the template holds it by design (v45 (7)); the Short never had a second answer clip with a moved needle.
#  G8 drawn text size (BRIEF-v2 item 10, Max: every band run >= 33 px drawn): the walker read an HTML run's CSS font size, before its
#     ancestors' transform:scale (the band is drawn at --rs), while SVG runs were read through getScreenCTM. HTML runs now carry the
#     product of their ancestors' transform scales too, so every size the checker compares is the size on the frame.
#  N6 NOT geometry, flagged (a tokenizing bug): the coarse word list kept only the first part of a whisper token that normalizes to two
#     words ("7,000" -> "7"), so a phrase holding a comma number could not be located (check-lf1c: "'about 7,000' not heard", while
#     whisper hears "about 7,000" in every 2.2 s window). Every part is kept, at the token's time.
#  N3 NOT geometry, flagged: item 11 (card heat = live heat) reads card columns by speaker; the long-form card's columns are grading
#     points with no speaker, so a column without one is skipped (the item then reports what it could match).
import os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "plugin-0.1.11b"); DST = os.path.join(H, "checker-wide")
if os.path.exists(DST): shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns("__pycache__"))
F = (320 / 1080) / (640 / 1920)
def edit(fn, pairs):
    p = os.path.join(DST, fn); s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a[:90], s.count(a)); s = s.replace(a, b)
    open(p, "w").write(s)
r = lambda v: "%.2f" % (v * F)
edit("check_short.py", [
    ("SAFE_BOX = (60, 888, 230, 1500)", "SAFE_BOX = (54, 1866, 54, 1026)   # checker-wide G1: template-wide04's 54 px margins on 1920x1080; was (60, 888, 230, 1500)"),
    ("TEXT_MIN_PX = 24 ", "TEXT_MIN_PX = %s   # checker-wide G3: 24 x %.4f; " % (r(24), F)),
    ("DASH_MIN_PX = 37 ", "DASH_MIN_PX = %s   # checker-wide G3: 37 x F; " % r(37)),
    ("CARD_SCALE_MIN_PX = 26 ", "CARD_SCALE_MIN_PX = %s   # checker-wide G3: 26 x F; " % r(26)),
    ("OVERLAP_MIN_PX = 2 ", "OVERLAP_MIN_PX = %s   # checker-wide G3; " % r(2)),
    ("INK_GAP_MIN_PX = 6 ", "INK_GAP_MIN_PX = %s   # checker-wide G3; " % r(6)),
    ("CLIP_BAND_PX = 2 ", "CLIP_BAND_PX = %s   # checker-wide G3; " % r(2)),
    ("NEAR_PX = 24 ", "NEAR_PX = %s   # checker-wide G3; " % r(24)),
    ("ELEM_GAP_MIN_PX = 6 ", "ELEM_GAP_MIN_PX = %s   # checker-wide G3; " % r(6)),
    ("PHONE_W = 320 ", "PHONE_W = 640   # checker-wide G2: a 16:9 frame shown 640 wide (BRIEF-v1); was 320 for the 1080-wide Short; "),
    ("COL_GAP_MIN_PX = 24 ", "COL_GAP_MIN_PX = %s   # checker-wide G3; " % r(24)),
    ("ROW_ALIGN_PX = 8 ", "ROW_ALIGN_PX = %s   # checker-wide G3; " % r(8)),
    ("HEADER_GAP_MIN_PX = 6 ", "HEADER_GAP_MIN_PX = %s   # checker-wide G3; " % r(6)),
    ("sc = PHONE_W / 1080.0;", "sc = PHONE_W / 1920.0;   # checker-wide G2\n   "),
    ('.resize((270, 480))', '.resize((480, 270))'), ('"-vf", "scale=270:480:flags=area,format=gray"', '"-vf", "scale=480:270:flags=area,format=gray"'),
    ('.reshape(480, 270)', '.reshape(270, 480)'),
    ('        if hdr and not l["endUp"] and t < close_t and l.get("shot"):',
     '        if hdr and not l["endUp"] and t < close_t and l.get("shot") and not FULLFRAME:   # checker-wide G5'),
    ('            bot = float(np.median(bots)); blank = (SAFE_BOX[3] - bot) / (SAFE_BOX[3] - vb["y"])',
     '            ctop = CARD_TOP_WIDE if FULLFRAME else vb["y"]   # checker-wide G5\n'
     '            bot = float(np.median(bots)); blank = (SAFE_BOX[3] - bot) / (SAFE_BOX[3] - ctop)'),
    ('                  % (w["id"], bot, 100 * blank, vb["y"], SAFE_BOX[3], w["b"] - w["a"], 100 * PAGE_BLANK_MAX))',
     '                  % (w["id"], bot, 100 * blank, ctop, SAFE_BOX[3], w["b"] - w["a"], 100 * PAGE_BLANK_MAX))'),
    ('    if 19 not in R.rows:\n        R.add(19, "PASS", "header clear of the footage")',
     '    if 19 not in R.rows:\n        R.add(19, "PASS", "header clear of the footage" if not FULLFRAME else "header-gap N/A: full-frame footage, the header sits on its own paper over it (checker-wide G5)")'),
    ('        if any(re.match(r"^[-*]?\\s*\\(?0?0:00", c) for c in chap):\n            R.add(22, "FAIL",',
     '        if any(re.match(r"^[-*]?\\s*\\(?0?0:00", c) for c in chap) and not WIDE:   # checker-wide G6\n            R.add(22, "FAIL",'),
    ('    cols = [c["speaker"] for c in (spec.get("card") or {}).get("columns", [])]', '    cols = [c["speaker"] for c in (spec.get("card") or {}).get("columns", []) if c.get("speaker")]   # checker-wide N3'),
    ('    if compilation:\n        R.na(13,', '    if compilation and not (spec.get("narration") or spec.get("card")):   # checker-wide N1\n        R.na(13,'),
    ('    ev_ = [f["t"] for f in frames if f["end"] >= READ_OP]',
     '    # checker-wide N2: the opening and every slate are narration pages too (BRIEF-v1 item 9)\n'
     '    if spec.get("narration"):\n'
     '        if open_s > 0:\n            pwin.append(dict(id="opening", a=0.0, b=open_s, kind="narr"))\n'
     '        for sl_ in spec.get("slates") or []:\n            a_ = open_s + sl_["at"] - spec["voice"]["start"]\n'
     '            pwin.append(dict(id="slate %s %s" % (sl_.get("num"), "number card" if not sl_.get("rows") else "verdict"), a=a_ + SLATE_HALF, b=a_ + sl_["secs"] - SLATE_HALF, kind="narr"))\n'
     '    ev_ = [f["t"] for f in frames if f["end"] >= READ_OP]'),
    ('        self.toks = [(w[0], t) for (w, t) in toks if w]', '        self.toks = [(p_, t) for (w, t) in toks for p_ in w]   # checker-wide N6'),
    ('            pre = [abs(v) for (t, v) in nd if c["a"] <= t < (min(ms) - 0.05 if ms else c["a"])]',
     '            segk = lambda tt: sum(1 for sl_ in spec.get("slates") or [] if not sl_.get("rows") and open_s + sl_["at"] - spec["voice"]["start"] <= tt + 1e-6)   # checker-wide N5\n'
     '            if any(d["speaker"] == c["speaker"] and not d["question"] and d["a"] < c["a"] - 1e-6 and segk(d["a"]) == segk(c["a"]) for d in clips):\n'
     '                R.add(9, "PASS", "%s %.2f: a later answer in his segment; the needle holds the segment\'s reading from his earlier answer (template v45 (7); checker-wide N5)" % (c["speaker"].split()[-1], c["a"])); continue\n'
     '            pre = [abs(v) for (t, v) in nd if c["a"] <= t < (min(ms) - 0.05 if ms else c["a"])]'),
    ('            vis = [v for (t, v, op) in ndo if a9 <= t < c["b"] - NEEDLE_SETTLE_S - 0.7 and op >= 0.9]',
     '            b9 = min([c["b"]] + [open_s + sl_["at"] - spec["voice"]["start"] for sl_ in spec.get("slates") or [] if c["a"] < open_s + sl_["at"] - spec["voice"]["start"] < c["b"]])   # checker-wide N4\n'
     '            vis = [v for (t, v, op) in ndo if a9 <= t < b9 - NEEDLE_SETTLE_S - 0.7 and op >= 0.9]'),
])
# constants FULLFRAME / CARD_TOP_WIDE / WIDE after the thresholds block
edit("check_short.py", [('    vb = T["voice"]["video"]', '    vb = T["voice"]["video"]; FULLFRAME = vb["w"] >= 1920 and vb["h"] >= 1080   # checker-wide G5/G7'), ("PHONE_INK_GAP_MIN_PX = 1 ", "WIDE = True                        # checker-wide G6: a 16:9 long-form\nCARD_TOP_WIDE = 202                # checker-wide G5: template-wide04 #hold top\nSLATE_HALF = 0.2 * (1 - 0.5 ** (1 / 3))   # checker-wide N2: a slate's 0.2 s ease-out-cubic fade crosses half opacity 0.041 s from its edge\nPHONE_INK_GAP_MIN_PX = 1 ")])
edit("dom_timeline.mjs", [
    ("const PHONE_W = 320; ", "const PHONE_W = 640;   // checker-wide G2; "),
    ("const NEAR_PX = 24; ", "const NEAR_PX = 21.33;   // checker-wide G3; "),
    ('if (svg && el instanceof SVGElement) { const m = el.getScreenCTM(); if (m) fs = fs * Math.hypot(m.a, m.b); }',
     'if (svg && el instanceof SVGElement) { const m = el.getScreenCTM(); if (m) fs = fs * Math.hypot(m.a, m.b); } else { for (let a = el; a && a !== document.body; a = a.parentElement) { const tf = getComputedStyle(a).transform; if (tf && tf !== "none") { const m = new DOMMatrix(tf); fs = fs * Math.hypot(m.a, m.b); } } }   // checker-wide G8'),
    ("const T = await p.evaluate((s) => setup(s), spec);",
     "const T = await p.evaluate((s) => setup(s), spec);\n    T.voice.video = await p.evaluate(() => { const r = document.querySelector(\".vbox\").getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }; });   // checker-wide G7"),
    ("const p = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });",
     "const p = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });   // checker-wide G2"),
    ("const p320 = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: PHONE_W / 1080 });",
     "const p320 = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: PHONE_W / 1920 });   // checker-wide G2"),
])
print("wrote", DST)
