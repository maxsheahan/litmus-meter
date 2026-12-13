# lf5_plan.py (2026-12-07, render 3, Max's pick via the lead: fix item 1's flash and item 33): lf4_plan with ONE change, the Zandi part
# split around the broadcast's 6-frame cut-away (check-v2 item 1: output 152.367-152.567; in the source file frames 2922-2927 =
# source 2077.400-2077.600, found by sequential frame index). The lf4 tape's Zandi piece shows file frame 1366 + j at part frame j,
# so the flash is part frames 1556-1561; 1555-1562 (8 frames, one frame margin each side) are cut. They sit in silence between
# Zandi's "Really?" (ends ~2077.2) and Sanders' next question (~2077.75). Everything after moves 8 frames (0.2667 s) earlier.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lf4_plan as P4
from lf4_plan import FPS, BUILD, ROOT, snap, up, VO_LEAD, VO_TAIL, ENDCARD, OPEN_FOOTAGE, VO, TAKE, OPEN, LEDGER, BONUS_CARD, SEGS, L1
ZCUT = (1555, 1563)   # part frames [a, b) removed from the Zandi part
CUT_S = (ZCUT[1] - ZCUT[0]) / FPS

def timeline():
    tl, end = P4.timeline(); out = []; shift = 0.0
    for p in tl:
        t0 = snap(p["t0"] - shift)
        if p["kind"] == "part" and p["seg"] == "zandi":
            a, b = ZCUT; n = p["frames"]
            out.append(dict(p, j=0, frames=a, d=a / FPS, src_out=p["src_in"] + a / FPS, t0=t0, fout=0.01, tape_frames=(0, a)))
            out.append(dict(p, j=1, frames=n - b, d=(n - b) / FPS, src_in=p["src_in"] + b / FPS, file_in=p["file_in"] + b / FPS,
                            t0=snap(t0 + a / FPS), fin=0.01, fin_j=0.01, tape_frames=(b, n)))
            shift += CUT_S; continue
        out.append(dict(p, t0=t0))
    return out, snap(end - shift)

def lf4_out_to_lf5_out(t_out):
    """output clock lf4 -> lf5: unchanged before the cut, 0.2667 s earlier after it, None inside it"""
    z = [p for p in P4.timeline()[0] if p["kind"] == "part" and p["seg"] == "zandi"][0]
    c0 = OPEN + z["t0"] + ZCUT[0] / FPS; c1 = OPEN + z["t0"] + ZCUT[1] / FPS
    if t_out < c0 - 1e-6: return t_out
    if t_out < c1 - 1e-6: return None
    return round(t_out - CUT_S, 4)

def src_to_tape(seg, src_t):
    for p in timeline()[0]:
        if p["kind"] == "part" and p["seg"] == seg and p["src_in"] - 1e-6 <= src_t <= p["src_out"] + 1e-6:
            return round(p["t0"] + (src_t - p["src_in"]), 4)
    if seg == "zandi":   # inside the cut: the next part's first frame
        for p in timeline()[0]:
            if p["kind"] == "part" and p["seg"] == "zandi" and p["j"] == 1 and P4.src_to_tape("zandi", src_t) is not None and src_t < p["src_in"]: return round(p["t0"], 4)
    return None

if __name__ == "__main__":
    tl, end = timeline()
    for p in tl: print("%-4s %-8s %-8s t0 %8.3f d %7.3f %s" % (p["kind"], p["seg"], p.get("role", p.get("j")), p["t0"], p["d"], p.get("take", "")))
    print("tape end %.3f (lf4 %.3f)" % (end, P4.timeline()[1]))
