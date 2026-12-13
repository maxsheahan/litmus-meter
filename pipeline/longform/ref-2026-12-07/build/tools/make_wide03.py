#!/usr/bin/env python3
"""make_wide03.py: template-wide02.html -> template-wide03.html (1920x1080, Max's "Full-width band" pick, 2026-12-07).
Same DOM, ids, classes and script as wide02 (asserted byte-identical below); adds one comment at the top and one CSS block before
the script. Usage: make_wide03.py <wide02.html> <out.html> '<json params>'   (never overwrites)"""
import sys, json, pathlib, re
src = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); P = json.loads(sys.argv[3])
assert not out.exists(), "never overwrite: " + str(out)
M, FW, R = 54, 1812, 1866
W = P["W"]; H = round(W * 9 / 16); assert W % 16 == 0, "16:9 at whole px"
HS, CS, TS, BS = P["HS"], P["CS"], P["TS"], P["BS"]
YF = P["YF"]                                    # footage top
BAND_H = P["BAND_H"]                            # band height in its own (design) px
BAND_Y = round(1026 - BAND_H * BS, 2)           # band bottom on the 54 px margin
WHO_Y = YF + H + P["WHO_GAP"]
CAP_Y = WHO_Y + P["WHO_H"]
CAP_H = round(BAND_Y - P["BAND_GAP"] - CAP_Y, 2)
TX = M + W + 24; TW = R - TX
G = dict(W=W, H=H, YF=YF, WHO_Y=WHO_Y, CAP_Y=CAP_Y, CAP_H=CAP_H, BAND_Y=BAND_Y, BAND_PX=round(BAND_H * BS, 2), TX=TX, TW=TW)
print(json.dumps(G))
READS = P.get("READS", "1/span 2")
CSS = f"""
/* ===== wide03: Max's "Full-width band" (2026-12-07). Positions and drawing scale only; see the numbered edits at the top. ===== */
:root{{--hs:{HS};--ls:1.125;--cs:{CS};--ts:{TS};--rs:{BS}}}   /* (1) --rs is now the band's scale; wide02's (w2) reads it to keep the sound bar's own px */
.asked{{top:{M}px;left:{M}px;width:{FW / HS:.2f}px;transform:scale(var(--hs))}}   /* (2) */
.vbox{{top:{YF}px;left:{M}px;width:{W}px;height:{H}px}}   /* (3) */
.who{{top:{WHO_Y}px;left:{M}px;width:{W / 1.125:.2f}px;transform:scale(var(--ls))}}   /* (4) */
.cap{{top:{CAP_Y}px;left:{M + 28 * CS:.2f}px;width:{(W - 28 * CS) / CS:.2f}px;height:{CAP_H / CS:.2f}px;transform:scale(var(--cs));transform-origin:0 0}}   /* (4) call bar on x 54 */
.chips,.fpill{{top:{YF}px;left:{TX}px;width:{TW / TS:.2f}px;transform:scale(var(--ts))}}   /* (5) */
.tag{{top:{YF + round(54 * TS / 1.03865)}px;left:{TX}px;width:{TW / TS:.2f}px;transform:scale(var(--ts))}}
.note{{top:{YF + round(102 * TS / 1.03865)}px;left:{TX}px;width:{TW / TS:.2f}px;transform:scale(var(--ts))}}
.dash{{top:{BAND_Y}px;left:{M}px;width:{FW / BS:.2f}px;height:{BAND_H}px;transform:scale(var(--rs))}}   /* (6) */
.vbx{{left:362px;top:{P["VBX_TOP"]}px}}   /* (7) */
.rcol{{margin-left:362px;display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto 1fr;column-gap:{P["RGAP"]}px}}   /* (8) */
.rcol>.dl{{grid-column:1;grid-row:1}}
.rcol svg.sg{{grid-column:1;grid-row:2}}
.reads{{grid-column:2;grid-row:{READS};grid-template-columns:170px {P["LEANW"]}px;margin-top:0;align-self:start}}
"""
i = src.rindex("</style>\n<script>")
s = src[:i] + CSS + src[i:]
HEAD = P["HEAD"].format(**G, HS=HS, CS=CS, TS=TS, BS=BS)
assert s.startswith("<!doctype html><meta charset=utf-8><style>\n")
s = s.replace("<!doctype html><meta charset=utf-8><style>\n", "<!doctype html><meta charset=utf-8><style>\n" + HEAD + "\n", 1)
# the script is wide02's, byte for byte
sc = lambda t: t[t.index("<script>"):]
assert sc(s) == sc(src)
out.write_text(s); print("wrote", out, len(s))
