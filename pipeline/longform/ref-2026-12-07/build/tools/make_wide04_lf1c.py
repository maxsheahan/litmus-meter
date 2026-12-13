# make_wide04_lf1c.py (2026-12-07, weekly long-form v1): template/template-wide04-lf1c.html = template-wide04-lf1b.html (make_wide04_lf1b.py)
# plus BRIEF-v2 item 10 (Max, 2026-12-07 ~17:00: "Enlarge all to 33 px (Recommended)", supersedes item 9): every text run in the band
# drawn at >= 33 px, no exception. lf1b is not edited.
#  (M12) The band's drawing scale --rs 0.735 -> 0.892 (the meter's smallest band text, 37 px, is 33.0 px drawn; 27.2 before). The band
#        stays 1920 wide: its own width 2612.24 -> 1920/0.892 = 2152.47 px and its side padding 73.47 -> 54/0.892 = 60.54 px, so its
#        content still runs x 54-1866; the sound bar's column (1fr) takes the narrower width (the bar's viewBox is measured, wide02 (w2)).
#        The call box keeps its place right of the gauge: left 60.54 + 362. The band's top 853.16 -> 816 so the CALM / HOT line still
#        ends above y 1026 (item 17's safe box; drawn 233 px x 0.892 = 208 below the top); it is 231.6 px tall drawn (190.8 before) and
#        the paper behind it runs 816-1080 (264 px). The name line and caption panel move up with it, 37.16 px (Max: "Move the caption
#        panel up with the band"): name line 707.16 -> 670, caption 743.16 -> 706 (still 110 px, ending on the band's top).
#        --rs is read by every rule that draws the band, so nothing else changes size.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1b.html")).read()
assert s.count(":root{--hs:1.125;--ls:1.125;--cs:1.0;--ts:1.03865;--rs:0.735}") == 1
RS = 0.892; W = 1920 / RS; P = 54 / RS
css = '''
/* ===== lf1c (make_wide04_lf1c.py): BRIEF-v2 item 10, every band text run >= 33 px drawn ===== */
:root{--rs:%.3f}   /* (M12) */
.dash{top:816px;width:%.2fpx;padding:12px %.2fpx 32.65px %.2fpx}
.vbx{left:%.2fpx}
.who{top:670px}
.cap{top:706px}
body{background:linear-gradient(var(--paper),var(--paper)) 0 100%%/100%% 264px no-repeat transparent}
''' % (RS, W, P, P, P + 362)
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf1c.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1c.html"), "w").write(s); print("and tools/template-wide04-lf1c.html")
