# lf2_plan.py (2026-12-07, weekly long-form, render-2 fix pass, BRIEF-v4 + v4b): lf1_plan's timeline plus the new ending, all on the tape
# clock so the renderer needs no change: after No. 1's verdict slate the tape carries three more gaps (gap color, silence), each under a slate:
#   ledger  the five-row report card (BRIEF-v4b 5'), under the closing narration (take 12), rows sliding in 5 to 1, then ~4 s with music
#   bonus   the BONUS card (BRIEF-v4b 6'), ~3 s, no narrator
#   bonusP  PLACEHOLDER for the Mullin bonus tape (footage being sourced into ../src/6-mullin-bonus/); a placeholder slate says so
# then the close and the 20 s end slate (spec.hold.secs 0, no #hold card). Take lengths not yet recorded are slots, marked "slot".
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lf1_plan import *            # FPS, BUILD, ROOT, snap, up, VO, VO_LEAD, VO_TAIL, card, SEGS, OPEN, OPEN_FOOTAGE, ENDCARD, src_to_tape
import lf1_plan as _L1
T12_NEW = None                     # BRIEF-v4b: a new take 12 is coming; until then its slot = the current take's length + 1 s (BRIEF-v4 item 5)
T12 = T12_NEW if T12_NEW is not None else VO["12"] + 1.0
LEDGER_HOLD = 4.0                  # BRIEF-v4b 5': "then a hold of about 4 s with music"
LEDGER = up(VO_LEAD + T12 + LEDGER_HOLD)
BONUS_CARD = 3.0                   # BRIEF-v4b 6': "Hold it about 3 s with music"
BONUS_TAPE = 30.0                  # PLACEHOLDER length until the Mullin cut exists
PLACEHOLDER = dict(t12=T12_NEW is None, bonus_tape=True, bonus_role=True, end_take=True)

def timeline():
    out, t = _L1.timeline()
    for key, d, role in (("ledger", LEDGER, "ledger"), ("bonus", BONUS_CARD, "pre"), ("bonusP", BONUS_TAPE, "placeholder")):
        out.append(dict(kind="gap", role=role, seg=key, num=key, take=None, t0=t, d=d)); t = snap(t + d)
    return out, t

if __name__ == "__main__":
    tl, end = timeline()
    for p in tl: print("%-4s %-8s %-11s t0 %8.3f d %7.3f %s" % (p["kind"], p["seg"], p.get("role", p.get("j")), p["t0"], p["d"], p.get("take", "")))
    print("tape end %.3f  open %.3f  ledger %.3f  endcard %.1f  total %.3f" % (end, OPEN, LEDGER, ENDCARD, OPEN + end - 0.4 + ENDCARD), "placeholders", PLACEHOLDER)
