# make64.py: template-meter64.html = template-meter63.html (the countdown's published dashboard, YouTube 43KQipUa_Cc, md5 880050385c442971579d4626c9778b39)
# with three edits so the always-on Producer can render ONE exchange with ONE answerer on it:
#   (30) a report card with one column spans the card's width (63 draws two 1fr columns, so a lone column left half the card empty);
#   (31) a column with no duck reading (col.answers missing) draws no "Ducked: N of M" row (63 printed "undefined of undefined");
#   (32) with no slate and no next question, the needle's talk bounce eases out before the footage closes, so it is at rest 0.85 s
#        before it hides (63 settled only before a slate or a question; short-check item 9 failed the one-exchange proof:
#        "still moving, never settles over the last 0.8 s").
# Nothing else changes: gauge, needle rest inside the call's arc (28), call box, duck gray-out, name lines, end card are 63's.
# Run from scripts/shorts/: python3 make64.py
import os
src, dst = "template-meter63.html", "template-meter64.html"
assert not os.path.exists(dst), dst
s = open(src).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
rep("/* Shorts format v63 =", "/* Shorts format v64 = v63 + (30) a one-column report card spans the card; (31) no duck reading on a column, no Answers row; (32) the needle settles before the close when no slate follows (always-on Producer, one exchange, 2026-12-08).\n   Shorts format v63 =")
rep("<div class=cols>${C.columns.map(", "<div class=cols${C.columns.length===1?' style=\"grid-template-columns:1fr\"':''}>${C.columns.map(")
rep("function answersRow(A){return`<div class=ans>", "function answersRow(A){if(!A)return\"\";   /* v64 (31) */return`<div class=ans>")
rep("hd=Math.min(sl?sl.start:1e9,nx&&nx.question?nx.start:1e9),", "hd=Math.min(sl?sl.start:1e9,nx&&nx.question?nx.start:1e9,T.close),   /* v64 (32) */")
open(dst, "w").write(s); print("wrote", dst)
