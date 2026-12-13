# make_wide04_lf1.py (2026-12-07, weekly long-form v1, spec builder): template/template-wide04-lf1.html = template-wide04.html (the
# layout builder's, Max "Use this look (Recommended)", BRIEF-v2 item 1) plus four edits, each asserted to apply exactly once. wide04 is
# not edited (BRIEF-v1: copy to a new versioned name before any change).
#  (M1) Report card "points" page: one page (spec.card.pages [{id:"points"}]) whose columns are the six panels of BRIEF-v1 item 10
#       (Ducked, Played it up, Played it down, Hottest line, Leaned on, Faulty reasoning), from spec.card.columns [{title, big, small,
#       items:[{who, w, q}]}]. pageCol answers "points" before it reads spec.report (the long-form has no per-speaker report), and the
#       page div carries its id as a class so the six panels sit 3 x 2. Type sizes 28 px and up (wide04's smallest is 27).
#  (M2) End slate (lead relay 2026-12-07, BRIEF-v2 item 4): 20 s for YouTube's end-screen elements (a video tile left of center, a
#       subscribe circle right of center, both around mid-height). The mark and the tagline sit at the top (about y 90-330), the
#       address and the credit line at the bottom (about y 850-1030); y 360-820 stays clear. Same words, fonts and fit as wide04.
#  (M3) No. 5 (BRIEF-v2 item 2, Max approved with the look): the text box's notes may wrap to two lines inside a narrower box so the
#       longest note no longer reaches over Trump's hair; the tag and chips are unchanged.
#  (M4) No. 1 (BRIEF-v2 item 2: "check No. 1's text box over the man to the right of Trump: if it covers a face, move it"): it did
#       (stills-lf1a t457.5333: the notes and tag sat on McLaurin's face, x 1380-1600, y 210-370). The header stays top right as the
#       layout builder's (L) put it; the chips, tag and notes move left so their right edge is x 1180 (over the flags, between the two
#       men) was tried first (stills-lf1b) and failed: at 483.5 s the camera is closer and the tag sat on Trump's chin. Kept: the chips,
#       tag and notes stay flush right but drop to tops 400 / 460 / 510, under McLaurin's face in both framings (wide, y 210-370;
#       close, y 100-300), over his jacket.
#  (M5) The call badge is not laid out while its opacity is 0 (it waited invisible on its paper strip, leaving an empty paper box
#       left of the first chip, stills-lf1a t55.5333 and t267.5333).
#  (M6) The page's segment tag is cleared once the card is up (t >= T.cut), so the report card's header sits top left, not where
#       (L) puts No. 1's.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04.html")).read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
# (M1)
one('$("hold").innerHTML=pages.map((p,k)=>`<div class=page id=pg${k}>', '$("hold").innerHTML=pages.map((p,k)=>`<div class="page ${p.id}" id=pg${k}>')
one('function pageCol(id,col){', '''function pointsCol(c){   /* lf1 (M1) */
  return`<div class=pt><div class=nm>${esc(c.title)}</div>${c.big!=null?`<div class=pbig>${esc(String(c.big))}${c.small?`<small>${esc(c.small)}</small>`:""}</div>`:""}${(c.items||[]).map(it=>`<div class=pit>${it.who?`<b>${esc(it.who)}</b>`:""}${it.w?`<span class=pw>${esc(it.w)}</span>`:""}${it.q?`<span class=pq>${esc(it.q)}</span>`:""}</div>`).join("")}</div>`;}
function pageCol(id,col){if(id==="points")return pointsCol(col);''')
one('document.body.dataset.seg=SEG??"";', 'document.body.dataset.seg=t>=T.cut?"":(SEG??"");')   # (M6)
css = '''
/* ===== lf1 (make_wide04_lf1.py): report card points page, end slate, No. 5 notes ===== */
.page.points .cols{grid-template-columns:repeat(3,minmax(0,1fr));gap:34px 54px;margin-top:22px}   /* (M1) */
.page.points .col{min-height:300px}
.pt .nm{font-size:34px}
.pt .pbig{font-family:M;font-weight:800;font-size:84px;line-height:1;margin:10px 0 6px}
.pt .pbig small{font-size:34px;margin-left:6px;color:var(--mute)}
.pt .pit{font-size:30px;line-height:1.25;margin-top:12px}
.pt .pit b{display:block;font-family:A;font-weight:800;font-stretch:85%;font-size:30px;letter-spacing:.02em}
.pt .pit .pw{display:block;font-family:N;font-style:italic;font-weight:500;font-size:32px}
.pt .pit .pq{display:block;font-size:28px;color:var(--mute)}
.end{justify-content:flex-start;padding-top:96px;gap:22px}   /* (M2) */
.end #endurl{position:absolute;left:0;right:0;top:846px}
.end #endsrc{position:absolute;left:0;right:0;top:952px;margin:0 auto}
body[data-seg="1"] .chips{top:400px}   /* (M4) */
body[data-seg="1"] .tag{top:460px}
body[data-seg="1"] .note{top:510px}
.chips .chip.call[style="opacity:0"]{display:none}   /* (M5) */
body[data-seg="5"] .note{width:640px;height:auto;max-height:250px}   /* (M3) */
body[data-seg="5"] .note div{height:auto;min-height:30px;white-space:normal;text-align:right;line-height:1.08;padding:1px 12px}
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf1.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
# render23w3 reads the template from its own folder (tools/), as the layout builder placed template-wide04.html there too
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf1.html"), "w").write(s); print("and tools/template-wide04-lf1.html")
