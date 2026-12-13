# make_wide04_lf5.py (2026-12-07, render 4): template/template-wide04-lf5.html = template-wide04-lf4.html + one edit, asserted once.
#  (M22) check-v3 item 33: on the cut frame (close + 0.4) the dashboard's effective opacity read 1.00 in the DOM: --ov runs to 0 at the cut
#        and the long-form has no S.card, so nothing kept it down past the cut (it sat hidden under the hold paper). With no S.card the
#        dashboard is held at opacity 0 from the cut on.
import os
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf4.html")).read()
a = '$("askbox").style.opacity=(!S.card&&t>=T.close)?String(Math.max(0,1-(t-T.close)/0.4)):"";/* lf4 (M21) */'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, a + '$("dash").style.opacity=(!S.card&&t>=T.cut)?"0":"";/* lf5 (M22) */')
out = os.path.join(T, "template-wide04-lf5.html"); assert not os.path.exists(out), out
open(out, "w").write(s); open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf5.html"), "w").write(s); print("wrote", out)
