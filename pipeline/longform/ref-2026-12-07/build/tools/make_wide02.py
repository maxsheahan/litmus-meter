#!/usr/bin/env python3
"""make_wide02.py: template-meter63.html -> template-wide02.html (16:9, 1920x1080). Same DOM, ids, classes, script logic and timings;
a header comment, one appended CSS block, the #guides strips, and four script edits (each asserted to match exactly once)."""
import sys, pathlib
src = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); css = pathlib.Path(sys.argv[3]).read_text()
assert not out.exists(), "never overwrite: " + str(out)
def sub(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:60]); return s.replace(a, b)
s = src
HEAD = """<!doctype html><meta charset=utf-8><style>
/* Long-form format wide02 = wide01 rebuilt on Shorts template-meter63 (61 + needle rest inside the arc, end-card headline on two balanced lines), re-laid for 16:9 (1920x1080). 2026-12-07. Max: "Use the meter from today's short."
   Every part, color, type style, animation and rule of the text box and dashboard is template-meter63's; only the page layout moves.
   All layout is in the last <style> block ("wide02"), which overrides positions only. Script edits, each marked "wide02":
   (w1) setup(): footage box T.voice.video = {x:54,y:202,w:928,h:522}, the tape's own 16:9, no crop (61: 828x426 cropped from 828x466 at 60,344).
   (w2) setup(): the sound bar's viewBox is measured in the dashboard's own px (the right column is drawn with transform:scale(--rs), and
        getBoundingClientRect returns scaled px), so the bar, names and CALM / HOT keep their 61 geometry exactly.
   (w3) END_W 828 -> 1500: the end card's lead line is fitted to the wide frame.
   (w4) setup(): T.slates = [[start,end],...] on the body clock, so render23w can leave the footage off while a slate is up (a slate
        uses the full frame; in 61 it sat below the footage box, which the renderer laid over it).
   Geometry (frame px): margins 54. Header 54-181, full width (x 54-1866), drawn at 1.3. Footage 54,202 928x522 (16:9). Name line 731,
   caption 760-1025, its call bar at x 54 and its text from x 90 (left column x 54-982, drawn at 1.125, so the 24 px name line is 27 px). Gutter 24. Right column x 1006-1866 = the
   Short's 828 px text box and dashboard drawn at 860/828 = 1.0386: chips 202, tag 256, notes 304, dashboard 428-810.
   Slates: the Short's slate drawn at 1.4, centered on the full frame. Opening and end card: full frame, 54 px margins.
   One type size changed, outside the meter: the end card's credit line 26 -> 28 px (26 px is 8.7 px at 640 wide).
   Smallest text: 27.0 px (chips and notes 26 x 1.0386; name line 24 x 1.125) = 9.0 px when the frame is shown 640 px wide. */
/* ---- template-meter63 follows, unchanged except where marked wide02 ---- */
"""
s = sub(s, "<!doctype html><meta charset=utf-8><style>\n", HEAD)
s = sub(s, "video:{x:60,y:344,w:828,h:426,crop:{full_h:466,top:20}}", "video:{x:54,y:202,w:928,h:522}/* wide02 (w1) */")
s = sub(s, "{const r=$(\"sg\").getBoundingClientRect();GW=Math.round(r.width);GH=Math.round(r.height);",
           "{const r=$(\"sg\").getBoundingClientRect(),rs=parseFloat(getComputedStyle(document.documentElement).getPropertyValue(\"--rs\"))||1;GW=Math.round(r.width/rs);GH=Math.round(r.height/rs);/* wide02 (w2) */")
s = sub(s, "const END_W=828;", "const END_W=1500;/* wide02 (w3) */")
s = sub(s, "  T.claims=HEADS.length;return T;}", "  T.slates=(S.slates||[]).map(sl=>[sl.start,sl.start+sl.secs]);/* wide02 (w4) */\n  T.claims=HEADS.length;return T;}")
GUIDES_OLD = s[s.index("<div id=guides"):s.index("<div id=open>")]
GUIDES_NEW = '<div id=guides style="display:none;position:absolute;inset:0;pointer-events:none;z-index:9"><div style="position:absolute;left:0;right:0;top:0;height:54px;background:#ff000033"></div><div style="position:absolute;right:0;top:54px;width:54px;bottom:54px;background:#ff000033"></div><div style="position:absolute;left:0;right:0;bottom:0;height:54px;background:#ff000033"></div><div style="position:absolute;left:0;top:54px;width:54px;bottom:54px;background:#ff000033"></div></div>\n'
s = sub(s, GUIDES_OLD, GUIDES_NEW)
i = s.rindex("</style>\n<script>")
s = s[:i] + css + s[i:]
out.write_text(s); print("wrote", out, len(s))
