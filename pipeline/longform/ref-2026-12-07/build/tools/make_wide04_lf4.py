# make_wide04_lf4.py (2026-12-07, render 3): template/template-wide04-lf4.html = template-wide04-lf3.html + one edit, asserted once.
#  (M21) stills contact-lf5b.jpg (572.6 s): with no S.card (the long-form has no #hold report card), the header box (#askbox: "Bonus ·
#        Asked", the question) kept the last clip's text after the cut and stood on the paper over the fading-in end slate, because only
#        the footage box (.vbox) and the dashboard fade at the close. The header now fades with the footage: 1 - (t - close) / 0.4.
import os
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf3.html")).read()
a = 'document.querySelector(".vbox").style.opacity=t>=T.close?Math.max(0,1-(t-T.close)/0.4):1;'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, a + '$("askbox").style.opacity=(!S.card&&t>=T.close)?String(Math.max(0,1-(t-T.close)/0.4)):"";/* lf4 (M21) */')
out = os.path.join(T, "template-wide04-lf4.html"); assert not os.path.exists(out), out
open(out, "w").write(s); open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf4.html"), "w").write(s); print("wrote", out)
