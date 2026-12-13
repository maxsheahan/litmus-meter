# make_wide04_lf3.py (2026-12-07, render 2 gates): template/template-wide04-lf3.html = template-wide04-lf2.html + two edits, each asserted once.
#  (M19) gates check-lf4b item 26: the chip row anchored at its LEFT (M16) let an arriving call chip push the device chip right (1134 -> 1329).
#        The row is anchored on the RIGHT again (right 54 px, as the approved top-right row was), at M16's new height just above the band
#        (top 748): an arriving chip extends the row leftward and nothing already shown moves. Still beside the caption panel, above the band.
#  (M20) gates check-lf4b item 9: the talk bounce settles 0.85 s before the needle hides at the next slate or question (v49 (12), v50 (15));
#        after the LAST clip there is neither, so the needle was still moving when the close hid it (the bonus ends the tape). The close
#        (T.close) is added to that minimum.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf2.html")).read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
one('.chips,body[data-seg="1"] .chips{top:748px;left:1124px;right:auto;transform-origin:0 0}   /* (M16) */',
    '.chips,body[data-seg="1"] .chips{top:748px;left:auto;right:54px;transform-origin:100% 0}   /* (M16), lf3 (M19): right-anchored */')
one('hd=Math.min(sl?sl.start:1e9,nx&&nx.question?nx.start:1e9)', 'hd=Math.min(sl?sl.start:1e9,nx&&nx.question?nx.start:1e9,T.close)/* lf3 (M20) */')
out = os.path.join(T, "template-wide04-lf3.html"); assert not os.path.exists(out), out
open(out, "w").write(s); open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf3.html"), "w").write(s); print("wrote", out)
