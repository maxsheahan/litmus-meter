# make_wide04_lf1b.py (2026-12-07, weekly long-form v1): template/template-wide04-lf1b.html = template-wide04-lf1.html (make_wide04_lf1.py,
# M1-M6) plus the fixes the first --gates run asked for (check-lf1b), each asserted to apply exactly once. lf1 is not edited.
#  (M7) Item 17 (safe box y 54-1026): the band's Down / Up feet ended at y 1041 and CALM / HOT at 1060 (wide04 (F) leaves 24 px of paper
#       under the band; BRIEF-v2: "leave as is unless a gate fails on it"). The band, the name line and the caption move up 36 px
#       (dash 889.16 -> 853.16, name line 743.16 -> 707.16, caption 779.16 -> 743.16); the paper band grows from 190.84 to 226.84 px so it
#       still runs to the frame's bottom edge. No size changes.
#  (M8) Item 17 (overlap): stacked notes 30 -> 32 px apart (drawn 31.2 -> 33.2): a note's quote run (serif, 4 px lower than its label)
#       overlapped the next note's label by 2.1 px; the box is 132 px tall so four rows still fit. No. 5 keeps M3's wrapping rows.
#  (M9) Item 25 (a header up for one frame): the frame at the picture cut (body 520.6667, a 1/30 s frame) fell a hair before T.cut, so the
#       slate was already off while the segment header still drew (No. 1's question for 0.03 s over the report card). A frame within half a
#       frame of the cut is drawn as the cut.
#  (M10) Items 8 and 25: spec.note_breaks [{at}] (body clock) clear the notes box without splitting the speaker's clip. lf1a split a long
#       answer into clip entries to keep <= 4 notes, which ended the clip under a call still on screen (item 8) and cut notes short (25).
#       Notes in the box are those landed since the last break; the box fades over the 0.25 s before the next break, as at a clip end.
#  (M11) Item 17 (overlap): the report card's big number sat 4 px into its panel title; 18 px above it, 8 px below.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1.html")).read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
one("function frame(t0){const L=S.lines,t=t0;", "function frame(t0){const L=S.lines,t=(T.cut-t0>0&&T.cut-t0<1/60)?T.cut:t0;   /* lf1b (M9) */")
one("if(t<end){ls=L.filter(x=>x.note&&x.speaker===ck.speaker&&x.start>=ck.start-1e-6&&x.start<end&&t>=nAt(x));op=clamp((end-t)/0.25);}",
    "if(t<end){ls=L.filter(x=>x.note&&x.speaker===ck.speaker&&x.start>=ck.start-1e-6&&x.start<end&&t>=nAt(x));op=clamp((end-t)/0.25);"
    "if(S.note_breaks){const B=S.note_breaks.map(b=>LEAD+(b.at-S.voice.start)),b0=Math.max(-1e9,...B.filter(b=>b<=t)),b1=Math.min(1e9,...B.filter(b=>b>t));"
    "ls=ls.filter(x=>nAt(x)>=b0-1e-6);op=Math.min(op,clamp((b1-t)/0.25));}}   /* lf1b (M10) */")
css = '''
/* ===== lf1b (make_wide04_lf1b.py): gates check-lf1b fixes ===== */
.dash{top:853.16px}   /* (M7) */
.who{top:707.16px}
.cap{top:743.16px}
body{background:linear-gradient(var(--paper),var(--paper)) 0 100%/100% 226.84px no-repeat transparent}
.note{height:132px}   /* (M8) */
.note div{height:32px}
.pt .pbig{margin:18px 0 8px}   /* (M11) */
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
# (M8) must not undo M3's No. 5 rows: M3's selectors (body[data-seg="5"] .note ...) outrank .note / .note div
assert 'body[data-seg="5"] .note{width:640px;height:auto' in s
out = os.path.join(T, "template-wide04-lf1b.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1b.html"), "w").write(s); print("and tools/template-wide04-lf1b.html")
