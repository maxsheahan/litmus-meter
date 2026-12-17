#!/usr/bin/env python3
"""check_marks: fail when an underline's colour contradicts the call the meter gave that line.

Max 12-17 (Cantor v6b): "there's a blue underline in the Cantor one, and then it says it's played up." The body underline
comes from the dash2 analysis (`highlights` kind downplay = blue, overplay = orange) while the counters, end card and
caption come from the meter spec (spec-v1 `call`, merged in with `dashboard --meter-spec`). "Stop quoting fake news." was
`downplay` in the analysis (it shrinks the allegation) and `overplaying` in the meter (it inflates the questioner's offence), so
the render showed blue under a line the counter scored UP. Check: every downplay/overplay highlight that falls inside a meter
line's [at, until] must point the same way as that line's call, and every tally step must go the way its line's call says.
A highlight outside every meter line, or a line the meter marked straight/unscored, is not judged.

Usage: check_marks.py <dash-spec.json> <spec-v1.json>. Exit 1 on a contradiction.
"""
import json, sys

DIR = {"downplay": "down", "overplay": "up"}
CALL = {"downplaying": "down", "overplaying": "up"}


def problems(dash, meter, slack=0.25):
    out = []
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
