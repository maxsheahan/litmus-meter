# make_wide04_lf1f.py (2026-12-07, weekly long-form v1): template/template-wide04-lf1f.html = template-wide04-lf1e.html plus BRIEF-v3
# item 2. lf1e is not edited.
#  (M14) The dot at the right end of the report card's title rule (t529.2, x ~1858 y 245) is template-meter63's page pager (.pdots: one
#        dot per card page, the current one inked), drawn on purpose for a card of several pages. This card has one page, so the pager
#        is a lone dot that says nothing, and the paired Short (countdown v18, spec-v29) has no report card at all, so no Short card
#        carries it. A pager of one page is hidden; a card of two or more pages keeps its dots.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1e.html")).read()
assert s.count(".pdots{display:flex;gap:8px}") == 1
css = '''
/* ===== lf1f (make_wide04_lf1f.py): BRIEF-v3 item 2 ===== */
.pdots i:only-child{display:none}   /* (M14) */
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf1f.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1f.html"), "w").write(s); print("and tools/template-wide04-lf1f.html")
