# make_wide04_lf2.py (2026-12-07, render-2 fix pass, BRIEF-v4 + BRIEF-v4b): template/template-wide04-lf2.html = template-wide04-lf1f.html
# plus the edits below, each asserted to apply exactly once. lf1f is not edited.
#  (M15) BRIEF-v4 item 2 (Max: "Facts and process (Recommended)"): the logos appeal reads "Facts and process" in the band's Leaned on
#        readout (was "Reasoning"); Trust and Emotion unchanged. The readout may wrap to two lines inside its 290 px column (one line
#        does not fit at its own size); its type size is unchanged (40 px x 0.892 = 35.7 px drawn).
#  (M16) BRIEF-v4 item 3 (Max: "Move them by the caption (Recommended)"): the chips row (call chip, fallacy / device chip) sits just above
#        the band, beside the caption panel: left x 1124 (the panel ends at 1100, 24 px gutter), bottom 12 px above the band's top (816):
#        top 748 (54 px row drawn at 1.0386 = 56). Every segment, No. 1 included (M4's top 400 for No. 1 is overridden). The tag line and
#        the notes stay top right where they were.
#  (M17) BRIEF-v4b 5' (Max: "Report card is good", "I like the tell"): a slate of kind "ledger" draws the five-row report card of
#        report-card-mock/ledger-v5.html at 1920x1080 (no slate zoom): kicker, title, a header row and one row per number (No., a clean
#        thumbnail, Who + title, Asked, Call chip, The tell). Fixes against the mock: every text >= 33 px drawn (the mock's 24 px headers
#        and 28 px titles grow to 33), and the Call column is 310 px (the widest chip, "Played it down" at 36 px, plus 24 px) so the chip
#        no longer touches The tell. Rows slide in one by one, 5 to 1, at spec slate.rows_at (seconds into the slate), 0.35 s each.
#  (M18) The slate's kind becomes a class on it (slate ledger / slate button), so a kind can be styled without touching the others.
import os, sys
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "template")
s = open(os.path.join(T, "template-wide04-lf1f.html")).read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
one('logos:["#2F7F86","Reasoning"]', 'logos:["#2F7F86","Facts and process"]/* lf2 (M15) */')
one('d.className="slate";d.id="sl"+i;', 'd.className="slate"+(sl.kind?" "+sl.kind:"");d.id="sl"+i;/* lf2 (M18) */')
one('$("slates").appendChild(d);});', 'if(sl.kind==="ledger")d.innerHTML=ledgerHTML(sl);/* lf2 (M17) */\n    $("slates").appendChild(d);});')
one('const END_W=1500;', '''function ledgerHTML(sl){   /* lf2 (M17) */
  const H=sl.cols||["No.","","Who","Asked","Call","The tell"],CC={up:"u",down:"d",duck:"k"};
  return`<div class=lg><div class=ltop><span class=lbars>${RAMP.map(c=>`<i style="background:${c}"></i>`).join("")}</span><span class=lgk>${esc(sl.kicker||"LITMUS · Report card")}</span></div>`+
    `<div class=lgt>${esc(sl.title||"")}</div><div class=lghd>${H.map(h=>`<div>${esc(h)}</div>`).join("")}</div>`+
    (sl.ledger||[]).map(r=>`<div class=lrw><div class=lnum>${esc(r.n)}</div>${r.img?`<img src="${r.img}" alt="">`:"<div></div>"}<div class=lwho><b>${esc(r.who)}</b><span>${esc(r.title||"")}</span></div>`+
      `<div class=lask>${r.asked_note?`<i>${esc(r.asked)}</i>`:esc(r.asked)}</div><div><span class="lcall ${CC[r.call]||"k"}">${esc(r.stamp)}</span></div><div class=ltell>${esc(r.tell)}</div></div>`).join("")+`</div>`;}
const END_W=1500;''')
one('document.body.classList.toggle("slated",up);', '''document.body.classList.toggle("slated",up);
  (S.slates||[]).forEach((sl,i)=>{if(sl.kind!=="ledger")return;const a=t-sl.start;document.querySelectorAll("#sl"+i+" .lrw").forEach((r,k)=>{const e=ease(clamp((a-((sl.rows_at||[])[k]??0))/0.35));r.style.opacity=String(e);r.style.transform=`translateX(${((1-e)*48).toFixed(1)}px)`;});});   /* lf2 (M17) */''')
css = '''
/* ===== lf2 (make_wide04_lf2.py): BRIEF-v4 items 2-3, BRIEF-v4b 5' ===== */
#rl{white-space:normal;line-height:1.0}   /* (M15) */
.chips,body[data-seg="1"] .chips{top:748px;left:1124px;right:auto;transform-origin:0 0}   /* (M16) */
.slate.ledger{zoom:1;padding:54px 96px;justify-content:flex-start}   /* (M17) */
.lg .ltop{display:flex;align-items:center;gap:28px;border-top:10px solid var(--ink);padding-top:16px}
.lg .lbars{display:flex;gap:5px}.lg .lbars i{display:block;width:9px;height:32px}
.lg .lgk{font-family:A;font-weight:800;font-size:33px;letter-spacing:.16em;text-transform:uppercase}
.lg .lgt{font-family:A;font-weight:900;font-stretch:78%;font-size:64px;line-height:1;text-transform:uppercase;margin-top:12px}
.lg .lghd,.lg .lrw{display:grid;grid-template-columns:64px 196px 300px 340px 310px minmax(0,1fr);column-gap:26px;align-items:center}
.lg .lghd{margin-top:22px;padding-bottom:8px;border-bottom:3px solid var(--ink);font-family:A;font-weight:700;font-size:33px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.lg .lrw{height:142px;border-bottom:2px solid var(--line);opacity:0}
.lg .lnum{font-family:A;font-weight:900;font-size:84px;line-height:1}
.lg .lrw img{display:block;width:196px;height:110px;object-fit:cover;border-radius:4px}
.lg .lwho b{display:block;font-family:A;font-weight:800;font-stretch:80%;font-size:38px;line-height:1.05;text-transform:uppercase}
.lg .lwho span{display:block;font-family:I;font-weight:400;font-size:33px;color:var(--mid)}
.lg .lask{font-family:N;font-weight:400;font-size:33px;line-height:1.2}.lg .lask i{color:var(--mid)}
.lg .lcall{display:inline-block;white-space:nowrap;font-family:A;font-weight:900;font-stretch:78%;font-size:36px;line-height:1.1;text-transform:uppercase;color:#fff;padding:6px 14px;border-radius:4px}
.lg .lcall.u{background:var(--up)}.lg .lcall.d{background:var(--down)}.lg .lcall.k{background:var(--ink)}
.lg .ltell{font-family:N;font-style:italic;font-weight:400;font-size:33px;line-height:1.18}
'''
i = s.rfind("</style>"); s = s[:i] + css + s[i:]
out = os.path.join(T, "template-wide04-lf2.html")
assert not os.path.exists(out) or "--force" in sys.argv, "exists: " + out
open(out, "w").write(s); print("wrote", out, len(s))
open(os.path.join(os.path.dirname(T), "tools", "template-wide04-lf2.html"), "w").write(s); print("and tools/template-wide04-lf2.html")
