#!/usr/bin/env python3
"""make_wide04.py: template-wide02.html -> template-wide04.html (1920x1080, footage full frame, Max 2026-12-07).
Same DOM, ids, classes and script as wide02 (asserted byte-identical); one comment at the top, one CSS block before the script.
Usage: make_wide04.py <wide02.html> <out.html> <head-comment.txt>   (never overwrites)"""
import sys, json, pathlib
src = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); head = pathlib.Path(sys.argv[3]).read_text()
assert not out.exists(), "never overwrite: " + str(out)
M = 54
HS, LS, CS, TS, BS = 1.125, 1.125, 1.0, 1.03865, 0.735
BOT = 24                        # paper under the band's content (frame px)
BAND_DH = 227                   # band content box in the meter's own px: 8 rule + 12 pad + 207 (heading 37 + sound bar 170)
BAND_PX = round(BAND_DH * BS + BOT, 2); BAND_Y = round(1080 - BAND_PX, 2)
PW = 1100                       # name-line + caption panel width, from x 0 (frame px)
CAP_C = 110                     # caption box height (frame px): 3 lines at 32 or 2 at 46
WHO_H = 36                      # name-line strip (frame px)
CAP_Y = round(BAND_Y - CAP_C, 2); WHO_Y = round(CAP_Y - WHO_H, 2)
TW = 800                        # text box: widest strip (frame px), flush to the right margin
SEG1_Y = 178                    # No. 1: text box top, under the header
CH_Y = M; TAG_Y = CH_Y + 60; NOTE_Y = TAG_Y + 50
G = dict(SEG1_Y=SEG1_Y, BAND_Y=BAND_Y, BAND_PX=BAND_PX, CAP_Y=CAP_Y, WHO_Y=WHO_Y, PW=PW, TW=TW, TAG_Y=TAG_Y, NOTE_Y=NOTE_Y)
print(json.dumps(G))
CSS = f"""
/* ===== wide04: footage full frame, overlays on paper (Max 2026-12-07). Positions, drawing scale and paper backings only; see (A)-(J) at the top. ===== */
:root{{--hs:{HS};--ls:{LS};--cs:{CS};--ts:{TS};--rs:{BS}}}
body{{background:linear-gradient(var(--paper),var(--paper)) 0 100%/100% {BAND_PX}px no-repeat transparent}}   /* (A) */
.vbox{{top:0;left:0;width:1920px;height:1080px;background:transparent}}   /* (B) */
.asked{{top:{M}px;left:{M}px;width:max-content;max-width:{1300 / HS:.2f}px;background:var(--paper);padding:6px 20px 12px 20px}}   /* (C) */
.asked .k{{gap:48px}}
.who{{top:{WHO_Y}px;left:0;width:{PW / LS:.2f}px;height:{WHO_H / LS:.2f}px;padding:6px 0 0 {M / LS:.2f}px;background:var(--paper);transform:scale(var(--ls))}}   /* (D) */
.cap{{top:{CAP_Y}px;left:0;width:{PW / CS:.2f}px;height:{CAP_C / CS:.2f}px;padding:0 {24 / CS:.2f}px 0 {(M + 32 - 4) / CS + 4:.2f}px;justify-content:center;background:var(--paper);transform:scale(var(--cs))}}
.chips,.fpill{{top:{CH_Y}px;left:auto;right:{M}px;width:max-content;max-width:{TW / TS:.2f}px;transform:scale(var(--ts));transform-origin:100% 0}}   /* (E) */
.chips{{background:var(--paper);padding:6px 10px;height:54px}}
.chips:empty{{background:transparent}}
.tag{{top:{TAG_Y}px;left:auto;right:{M + 12 * TS:.2f}px;width:max-content;max-width:{TW / TS:.2f}px;background:var(--paper);box-shadow:-12px 0 0 var(--paper),12px 0 0 var(--paper);transform:scale(var(--ts));transform-origin:100% 0}}
.note{{top:{NOTE_Y}px;left:auto;right:{M}px;width:{TW / TS:.2f}px;align-items:flex-end;transform:scale(var(--ts));transform-origin:100% 0}}
.note div{{background:var(--paper);padding:0 12px}}
.dash{{top:{BAND_Y}px;left:0;width:{1920 / BS:.2f}px;height:{BAND_PX / BS:.2f}px;padding:12px {M / BS:.2f}px {BOT / BS:.2f}px {M / BS:.2f}px;transform:scale(var(--rs))}}   /* (F) */
.vbx{{left:{M / BS + 362:.2f}px;top:53px}}   /* (G) */
.rcol{{margin-left:362px;display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto 1fr;column-gap:28px}}   /* (H) */
.rcol>.dl{{grid-column:1;grid-row:1}}
.rcol svg.sg{{grid-column:1;grid-row:2}}
.reads{{grid-column:2;grid-row:1/span 2;grid-template-columns:170px 290px;margin-top:0;align-self:start}}
"""
HOOK_A = 'SEG=ck.seg??null;'
HOOK_B = 'SEG=ck.seg??null;document.body.dataset.seg=SEG??"";/* wide04 (K) */'
assert src.count(HOOK_A) == 1
src2 = src.replace(HOOK_A, HOOK_B)
CSS += f"""/* (L) No. 1 (Trump stands top left, White House): the header moves to the top right and the text box sits under it */
body[data-seg="1"] .asked{{left:auto;right:{M}px;transform-origin:100% 0}}
body[data-seg="1"] .chips{{top:{SEG1_Y}px}}
body[data-seg="1"] .tag{{top:{SEG1_Y + 60}px}}
body[data-seg="1"] .note{{top:{SEG1_Y + 110}px}}
"""
i = src2.rindex("</style>\n<script>")
s = src2[:i] + CSS + src2[i:]
s = s.replace("<!doctype html><meta charset=utf-8><style>\n", "<!doctype html><meta charset=utf-8><style>\n" + head.format(**G) + "\n", 1)
sc = lambda t: t[t.index("<script>"):]
assert sc(s) == sc(src).replace(HOOK_A, HOOK_B), "script changed beyond (K)"
out.write_text(s); print("wrote", out, len(s))
