#!/usr/bin/env python3
"""check_marks: fail when an underline's colour contradicts the call the meter gave that line.

Max 12-17 (Cantor v6b): "there's a blue underline in the Cantor one, and then it says it's played up." The body underline
comes from the dash2 analysis (`highlights` kind downplay = blue, overplay = orange) while the counters, end card and
caption come from the meter spec (spec-v1 `call`, merged in with `dashboard --meter-spec`). "Stop quoting fake news." was
`downplay` in the analysis (it shrinks the allegation) and `overplaying` in the meter (it inflates the questioner's offence), so
the render showed blue under a line the counter scored UP. Check: every downplay/overplay highlight that falls inside a meter
line's [at, until] must point the same way as that line's call, and every tally step must go the way its line's call says.
A highlight outside every meter line, or a line the meter marked straight/unscored, is not judged.

Second rule (Max 12-17, "If he's screaming it's fake news, he's downplaying it ... He's taking all authority from behind it"):
a line that waves the question off as fake news, a hoax, a witch hunt or a lie is DOWNPLAYING however loud it is. A meter line
whose text is such a dismissal and whose call is overplaying fails, so the rule holds for every cut, not only Cantor.

Usage: check_marks.py <dash-spec.json> <spec-v1.json>. Exit 1 on a contradiction.
"""
import json, sys

import re
DISMISS = re.compile(r"\b(fake news|hoax|witch[- ]hunt|total lie|complete lie|pack of lies|not real news|made[- ]up|smear)\b", re.I)
DIR = {"downplay": "down", "overplay": "up"}
CALL = {"downplaying": "down", "overplaying": "up"}


MARK_KINDS = ("downplay", "overplay", "ph")


def mark_range_problems(dash, slack=0.2):
    """Massie lesson 3 (v2 hand-picked underlines; v3 and Lutnick highlights not following the meter): every downplay / overplay / ph
    highlight's word range must lie inside a meter mark (dash-spec `meter_marks`, written by `meter-lines`). Skipped when the spec carries
    no `meter_marks` (a spec the meter never touched)."""
    marks = dash.get("meter_marks")
    if marks is None:
        return []
    words = {w["i"]: w for p in dash.get("pages", []) for w in p["words"]}
    out = []
    for h in dash.get("highlights", []):
        if h.get("kind") not in MARK_KINDS:
            continue
        ws = [words[i] for i in range(h["w0"], h["w1"] + 1) if i in words]
        if not ws:
            continue
        a, b = ws[0]["t0"], ws[-1]["t1"]
        if not any(m["at0"] - slack <= a and b <= m["at1"] + slack for m in marks):
            out.append(f"{a:.2f}-{b:.2f} s: highlight '{' '.join(w['w'] for w in ws)}' ({h['kind']}) is not inside any meter mark: every underline is a meter mark")
    return out


def badge_problems(dash, lead=0.1):
    """Massie lesson 18 (check_spotlight S9 reads this): a PLAYED UP / DOWN badge (a non-neutral, non-stale guest reading of unit M<k>) may not
    appear more than `lead` s before the first mark word of line k. Needs `meter_marks` with `line`."""
    first = {}
    for m in dash.get("meter_marks") or []:
        if m.get("line") is not None:
            first[m["line"]] = min(first.get(m["line"], 1e9), m["at0"])
    out = []
    for e in dash.get("timeline", []):
        g = e.get("guest") or {}
        u = (g.get("ph") or {}).get("unit") or ""
        em = g.get("emphasis") or {}
        if not u.startswith("M") or em.get("direction") not in ("downplay", "overplay") or em.get("stale"):
            continue
        k = int(u[1:]) if u[1:].isdigit() else None
        if k in first and e["t"] < first[k] - lead - 1e-6:
            out.append(f"{e['t']:.2f} s: badge for line {k} ({em['direction']}) appears {first[k] - e['t']:.2f} s before its first mark word at {first[k]:.2f} s")
    return out


def problems(dash, meter, slack=0.25):
    out = mark_range_problems(dash) + badge_problems(dash)
    lines = [l for l in meter.get("lines", []) if l.get("call") in CALL and l.get("at") is not None and l.get("until") is not None]
    for h in dash.get("highlights", []):
        want = DIR.get(h.get("kind"))
        if not want or h.get("at") is None:
            continue
        for l in lines:
            if l["at"] - slack <= h["at"] <= l["until"] + slack:
                if CALL[l["call"]] != want:
                    out.append(f"{h['at']:.2f} s: underline is {h['kind']} ({'blue' if want == 'down' else 'orange'}) "
                               f"but the meter called \"{l.get('text', '')[:50]}\" {l['call']} (counter goes {CALL[l['call']]})")
                break
    for l in meter.get("lines", []):
        if l.get("call") == "overplaying" and DISMISS.search(l.get("text", "")):
            out.append(f"{l.get('at', 0):.2f} s: \"{l['text'][:50]}\" waves the question off as fake or untrue, which is played DOWN "
                       f"(Max 2026-12-17), however loud; the meter called it overplaying")
    tally = dash.get("tally") or []
    for prev, cur in zip(tally, tally[1:]):
        moved = [k for k in ("up", "down") if cur.get(k, 0) > prev.get(k, 0)]
        ln = [l for l in lines if abs(l["until"] - cur["t"]) <= slack]
        if moved and ln and any(CALL[l["call"]] in moved for l in ln) is False:
            out.append(f"{cur['t']:.2f} s: tally rose {'/'.join(moved)} where the meter called that line {ln[0]['call']}")
    return out


def main(argv):
    p = problems(json.load(open(argv[0])), json.load(open(argv[1])))
    print(json.dumps({"mark_check": "fail" if p else "ok", "problems": p}, indent=1))
    return 1 if p else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
