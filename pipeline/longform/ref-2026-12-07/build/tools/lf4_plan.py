# lf4_plan.py (2026-12-07, render 2, BRIEF-v4b Addendum 2 + BRIEF-v5): lf3_plan with narration v3 (../vo-v3 02 04 06 08 10 11 12; 13 from
# ../vo-v2; 01 03 05 07 09 from ../vo-v1) and the Mullin bonus tape in place of the 30 s placeholder: BONUS card 3 s (no narrator), then
# Mullin's cut A (../src/6-mullin-bonus/EXCHANGE.md: source 2463.52-2478.40, window file = source - 2280.000) cold, then the end slate.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lf1_plan as L1
from lf1_plan import FPS, BUILD, ROOT, snap, up, VO_LEAD, VO_TAIL, ENDCARD, OPEN_FOOTAGE
rd = lambda d: {l.split()[0][:-4]: float(l.split()[1]) for l in open(os.path.join(ROOT, d, "durations.txt")) if l.strip()}
V2, V3 = rd("vo-v2"), rd("vo-v3")
VO = dict(L1.VO); VO["13"] = V2["13"]; VO.update(V3)
TAKE = {k: ("../vo-v3/%s.wav" % k if k in V3 else "../vo-v2/%s.wav" % k if k == "13" else "../vo-v1/%s.wav" % k) for k in VO}
card = lambda take: up(VO_LEAD + VO[take] + VO_TAIL)
OPEN = card("01")
LEDGER_HOLD = 4.0; LEDGER = up(VO_LEAD + VO["12"] + LEDGER_HOLD)
BONUS_CARD = 3.0
MULLIN = dict(key="mullin", num=None, src="src/6-mullin-bonus/dhs-WheCXZQFY2s-3800-4400-v1.mp4", off=2280.0, parts=[(2463.52, 2478.40)], fin=0.04, fout=0.04)
SEGS = L1.SEGS + [MULLIN]
PLACEHOLDER = dict(bonus_tape=False, bonus_facts=False)

def timeline():
    out = []; t = 0.0
    for p in L1.timeline()[0]:
        q = dict(p, t0=t)
        if p["kind"] == "gap": q["d"] = card(p["take"])
        out.append(q); t = snap(t + q["d"])
    out.append(dict(kind="gap", role="ledger", seg="ledger", num="ledger", take="12", t0=t, d=LEDGER)); t = snap(t + LEDGER)
    out.append(dict(kind="gap", role="pre", seg="bonus", num="bonus", take=None, t0=t, d=BONUS_CARD)); t = snap(t + BONUS_CARD)
    s = MULLIN
    for j, (a, b) in enumerate(s["parts"]):
        n = round((b - a) * FPS); d = n / FPS
        out.append(dict(kind="part", seg=s["key"], num=None, j=j, src=s["src"], src_in=a, src_out=a + d, file_in=a - s["off"], frames=n, t0=t, d=d,
                        fin=s["fin"], fout=s["fout"], fin_j=s["fin"])); t = snap(t + d)
    return out, t

def lf1_out_to_lf4_out(t_out):
    a = L1.timeline()[0]; b = timeline()[0]; tb = t_out - L1.OPEN
    for p, q in zip(a, b):
        if p["kind"] == "part" and p["t0"] - 1e-6 <= tb <= p["t0"] + p["d"] + 1e-6:
            return round(OPEN + q["t0"] + (tb - p["t0"]), 4)
    return None

def src_to_tape(seg, src_t):
    for p in timeline()[0]:
        if p["kind"] == "part" and p["seg"] == seg and p["src_in"] - 1e-6 <= src_t <= p["src_out"] + 1e-6:
            return round(p["t0"] + (src_t - p["src_in"]), 4)
    return None

if __name__ == "__main__":
    tl, end = timeline()
    for p in tl: print("%-4s %-8s %-8s t0 %8.3f d %7.3f %s" % (p["kind"], p["seg"], p.get("role", p.get("j")), p["t0"], p["d"], p.get("take", "")))
    print("tape end %.3f  open %.3f  ledger %.3f  total %.3f" % (end, OPEN, LEDGER, OPEN + end - 0.4 + ENDCARD)); print(TAKE)
