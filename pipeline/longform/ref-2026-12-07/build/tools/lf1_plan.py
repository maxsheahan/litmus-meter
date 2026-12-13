# lf1_plan.py (2026-12-07, weekly long-form, builder session df2e0780 subagent): the one timeline of long-form v1, imported by
# tape_lf1.py (the joined tape), build_spec_lf1.py (the spec) and mix_lf1.py (the mix). Sources: BRIEF-v1.md items 1, 4, 9, 12;
# ../vo-v1/durations.txt; RULINGS.md 2026-12-07 (lead relay: a 20 s end slate for YouTube's end-screen elements).
# Clock: the tape (spec.voice.file) starts at body 0 (template LEAD 0); output t = OPEN + tape t.
import math, os
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(HERE); ROOT = os.path.dirname(BUILD)
snap = lambda s: round(s * FPS) / FPS
up = lambda s: math.ceil(s * FPS - 1e-6) / FPS
VO = {l.split()[0][:-4]: float(l.split()[1]) for l in open(os.path.join(ROOT, "vo-v1/durations.txt")) if l.strip()}
VO_LEAD, VO_TAIL = 0.4, 1.0          # BRIEF item 9: narration starts 0.4 s into its card; each card holds its take plus about 1 s
card = lambda take: up(VO_LEAD + VO[take] + VO_TAIL)
# BRIEF item 4 (source seconds; file = source - off)
SEGS = [
    dict(key="best", num=5, src="src/5-trump-best-ever/reagan-jn6VTOXm2Q-3210-3480.mp4", off=3210.0, parts=[(3299.667, 3353.667)], fin=0.04, fout=0.04, pre="02", post="03"),
    dict(key="zandi", num=4, src="src/4-sanders-zandi/senate-help120226-1980-2340.mp4", off=1980.0, parts=[(2025.515, 2148.360)], fin=0.04, fout=0.04, pre="04", post="05"),
    dict(key="johnson", num=3, src="src/3-johnson/thehill-7LesgV41Omo-2240-2730-streamcopy.mp4", off=0.0, parts=[(58.695, 103.46), (129.06, 150.820)], fin=0.04, fout=0.04, pre="06", post="07"),
    dict(key="banks", num=2, src="src/2-huang-banks/huang-banks-9681-10152.mp4", off=9680.981, parts=[(9703.73, 9771.48)], fin=0.04, fout=0.08, pre="08", post="09"),
    dict(key="lawn", num=1, src="src/1-trump-lawn/vimeo-1252185305-1110-1305.mp4", off=1110.0, parts=[(1164.22, 1238.15)], fin=0.04, fout=0.04, pre="10", post="11"),
]
OPEN = card("01")                    # the opening card holds narration 01
OPEN_FOOTAGE = dict(src="src/5-trump-best-ever/reagan-jn6VTOXm2Q-3210-3480.mp4", file_in=80.0, note="Reagan Foundation YouTube -jn6VTOXm2Q, Trump at the podium before No. 5's cut (source 3290.0 on), muted, as the Short's opening")
REPORT = card("12")                  # the one overall report card (spec.hold.secs) holds narration 12
ENDCARD = 20.0                       # lead relay 2026-12-07: end slate 20 s, YouTube's maximum end-screen window

def timeline():
    """tape pieces in order: dict(kind gap|part, ...) with tape start t0, length d (frame grid)."""
    out = []; t = 0.0
    for s in SEGS:
        d = card(s["pre"]); out.append(dict(kind="gap", role="pre", seg=s["key"], num=s["num"], take=s["pre"], t0=t, d=d)); t = snap(t + d)
        for j, (a, b) in enumerate(s["parts"]):
            n = round((b - a) * FPS); d = n / FPS
            out.append(dict(kind="part", seg=s["key"], num=s["num"], j=j, src=s["src"], src_in=a, src_out=a + d, file_in=a - s["off"], frames=n, t0=t, d=d,
                            fin=s["fin"], fout=s["fout"] if j == len(s["parts"]) - 1 else 0.04, fin_j=s["fin"] if j == 0 else 0.04))
            t = snap(t + d)
        d = card(s["post"]); out.append(dict(kind="gap", role="post", seg=s["key"], num=s["num"], take=s["post"], t0=t, d=d)); t = snap(t + d)
    return out, t

def src_to_tape(seg, src_t):
    """tape time of a source second inside one of seg's parts (None if it falls in a trim)."""
    for p in timeline()[0]:
        if p["kind"] == "part" and p["seg"] == seg and p["src_in"] - 1e-6 <= src_t <= p["src_out"] + 1e-6:
            return round(p["t0"] + (src_t - p["src_in"]), 4)
    return None

if __name__ == "__main__":
    tl, end = timeline()
    for p in tl: print("%-4s %-8s %-5s t0 %8.3f d %7.3f %s" % (p["kind"], p["seg"], p.get("role", p.get("j")), p["t0"], p["d"], p.get("take", "")))
    print("tape end %.3f  open %.3f  report %.3f  endcard %.1f  total %.3f" % (end, OPEN, REPORT, ENDCARD, OPEN + end + REPORT + ENDCARD))
