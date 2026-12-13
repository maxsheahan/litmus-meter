# lf3_plan.py (2026-12-07, render-2 fix pass): lf2_plan's ending with every card retimed to narration v2 (BRIEF-v4b addendum ~18:25 PST,
# Max "Approve, voice all 8"): takes 02 04 06 08 10 11 12 13 from ../vo-v2, 01 03 05 07 09 kept from ../vo-v1. Each card holds
# 0.4 s + its take + 1 s (BRIEF-v1 item 9); the ledger holds 0.4 s + take 12 + ~4 s with music (BRIEF-v4b 5'); the BONUS card ~3 s, no
# narrator (6'); take 13 rides the 20 s end slate (7'). The bonus tape is still a PLACEHOLDER (footage being sourced).
# The tape parts are lf1's (same cuts, same order); only the gap lengths change. lf1_plan is imported for the cuts, not its takes.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lf1_plan as L1
from lf1_plan import FPS, BUILD, ROOT, snap, up, VO_LEAD, VO_TAIL, SEGS, OPEN_FOOTAGE, ENDCARD
V2 = {l.split()[0][:-4]: float(l.split()[1]) for l in open(os.path.join(ROOT, "vo-v2/durations.txt")) if l.strip()}
VO = dict(L1.VO); VO.update(V2)
TAKE = {k: ("../vo-v2/%s.wav" % k if k in V2 else "../vo-v1/%s.wav" % k) for k in VO}
card = lambda take: up(VO_LEAD + VO[take] + VO_TAIL)
OPEN = card("01")
LEDGER_HOLD = 4.0; LEDGER = up(VO_LEAD + VO["12"] + LEDGER_HOLD)
BONUS_CARD = 3.0
BONUS_TAPE = 30.0                  # PLACEHOLDER length until the Mullin cut exists
PLACEHOLDER = dict(bonus_tape=True, bonus_facts=True)

def timeline():
    out = []; t = 0.0
    for p in L1.timeline()[0]:
        q = dict(p, t0=t)
        if p["kind"] == "gap": q["d"] = card(p["take"])
        out.append(q); t = snap(t + q["d"])
    for key, d, role in (("ledger", LEDGER, "ledger"), ("bonus", BONUS_CARD, "pre"), ("bonusP", BONUS_TAPE, "placeholder")):
        out.append(dict(kind="gap", role=role, seg=key, num=key, take="12" if key == "ledger" else None, t0=t, d=d)); t = snap(t + d)
    return out, t

def lf1_out_to_lf3_out(t_out):
    """an output-clock time on lf1's timeline (inside a tape part) -> the same picture moment on lf3's output clock"""
    a = [p for p in L1.timeline()[0]]; b = timeline()[0]; tb = t_out - L1.OPEN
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
    for p in tl: print("%-4s %-8s %-11s t0 %8.3f d %7.3f %s" % (p["kind"], p["seg"], p.get("role", p.get("j")), p["t0"], p["d"], p.get("take", "")))
    print("tape end %.3f  open %.3f  ledger %.3f  endcard %.1f  total %.3f" % (end, OPEN, LEDGER, ENDCARD, OPEN + end - 0.4 + ENDCARD))
