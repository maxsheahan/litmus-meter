# make_wide04_lf1d.py (2026-12-07, weekly long-form v1): template/template-wide04-lf1d.html = template-wide04-lf1c.html plus one fix from
# gates check-lf1e. lf1c is not edited.
#  (M13) Item 17 (clipping): the sound bar's svg box is 170 px tall and CALM / HOT's line box runs to 175.7 px inside it, so at 0.892 the
#        caps' baseline ink sat 1.4 px above the box's bottom edge (inside the checker's 1.78 px band; at 0.735 it was 3 px clear). The
#        glyphs were not cut (23 ink rows = 0.70 x 33 px, the cap height they had at 27.2 px), but the box is grown to 176 px so it holds
#        the whole line box. Nothing moves: the box grows downward, to y 1024 drawn, inside the safe box.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1c.html")).read()
assert s.count("svg.sg{height:170px}") == 1
css = '''
/* ===== lf1d (make_wide04_lf1d.py): gates check-lf1e fix ===== */
svg.sg{height:176px}   /* (M13) */
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf1d.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1d.html"), "w").write(s); print("and tools/template-wide04-lf1d.html")
