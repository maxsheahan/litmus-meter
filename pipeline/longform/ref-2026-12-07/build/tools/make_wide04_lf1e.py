# make_wide04_lf1e.py (2026-12-07, weekly long-form v1): template/template-wide04-lf1e.html = template-wide04-lf1d.html with M13 made
# effective. lf1d is not edited.
#  (M13b) lf1d's "svg.sg{height:176px}" lost to the template's own ".rcol svg.sg{height:170px}" (more specific), so the box did not grow
#         (check-lf1f item 17, same clip box 867-1018). Same rule at the template's specificity. CALM / HOT do not move: their baseline is
#         the script's fixed yCH = 168 in a viewBox measured from the box (wide02 (w2)), so only the box's bottom edge moves down 6 px.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1d.html")).read()
assert s.count(".rcol svg.sg{height:170px}") == 1
css = '''
/* ===== lf1e (make_wide04_lf1e.py) ===== */
.rcol svg.sg{height:176px}   /* (M13b) */
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf1e.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1e.html"), "w").write(s); print("and tools/template-wide04-lf1e.html")
