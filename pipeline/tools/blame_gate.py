#!/usr/bin/env python3
"""Blame is a duck (Max, 2026-12-18): asked about his own department's record, Lutnick answered by blaming the Biden
administration, and the meter called three of those lines Straight. "Kennedy asked about his own watch, and Lutnick answered by
blaming Biden, which shifts the question rather than answering it." A line that answers a question about the speaker's own
office, record or conduct by pointing at a predecessor or another party is Ducked (D1 `answers a different question`).

This is the deterministic gate (producer.md step 4b2; shorts_rubric row 11). It reads one kind A spec-v1.json:
- the question (spec.asked) must ask about the speaker's own side (`your department`, `your administration`, `how did you`...);
- the blame run starts at the first line of the answerer that names a predecessor or another party as the cause
  (`the Biden administration`, `previous administration`, `under Obama`...) and runs to the line before the first line that speaks for
  the speaker's own office (`we`, `our`, `I`, `this department`...), which ends the run;
- every line in that run that the meter called Straight must carry a duck chip. A line the meter called played down or played up
  keeps that call (it is not made a duck here: Max 2026-12-18, "keep played down where he also shrinks the problem").
- a blame line that also speaks for the speaker's own office is not forced: it is listed for a human read (`review`).

Usage: blame_gate.py <spec-v1.json> [--write]
  exit 0: nothing to fix (or --write fixed it); exit 1: lines that must be ducks and are not (listed). --write adds the chips and
  sets answer_row.ducked and card.columns[].answers.ducked to the number of duck chips. Never scores anything."""
import json, re, sys

OWN_Q = re.compile(r"\b(?:your|you've|you have|you did|you let|you allowed|did you|how did you|why did you|why have you)\b|\byou\b.*\b(?:enforc|failed|responsible|oversee|run|watch)", re.I)
OWN_Q_NOUN = re.compile(r"\byour (?:own )?(?:department|administration|agency|office|company|team|watch|record|bureau|staff|policy|policies|decision|decisions|enforcement)\b", re.I)
_PARTY = r"(?:biden|obama|trump|bush|clinton|reagan|democrats?|republicans?|congress|the (?:previous|prior|last|former|earlier|past) (?:administration|president|government|team|congress|leadership))"
BLAME = re.compile(rf"\b(?:the )?{_PARTY}(?:'s)?(?: administration| team| white house| people| officials| folks)?\b|\bunder (?:biden|obama|trump|bush|clinton)\b|\bpredecessors?\b|\bprevious (?:administration|president|secretary|team)\b|\bprior administration\b", re.I)
OWN_SIDE = re.compile(r"\b(?:we|we've|we're|our|ours|us|i|i've|i'm|my|me|this (?:department|administration|agency|office|bureau)|the department|my department)\b", re.I)


def asks_about_own_side(asked):
    return bool(asked) and bool(OWN_Q_NOUN.search(asked) or OWN_Q.search(asked))


def _ducked(line):
    return any(c.get("kind") == "duck" for c in line.get("chips") or [])


def analyse(spec):
    """-> {"run": [line ids in the blame run], "missing": [line ids that are Straight, in the run, with no duck chip], "review": [ids]}"""
    out = {"run": [], "missing": [], "review": []}
    if not asks_about_own_side(spec.get("asked") or ""):
        return out
    heads = [l for l in spec.get("lines") or [] if l.get("call") and l.get("claim") and l.get("speaker") == spec.get("speaker", l.get("speaker"))]
    started = False
    for l in heads:
        text = l.get("text") or ""
        blames, own = bool(BLAME.search(text)), bool(OWN_SIDE.search(text))
        if not started:
            if not blames:
                continue
            if own:
                out["review"].append(l.get("id")); continue
            started = True
        elif own:
            break    # a line that speaks for his own office ends the blame account
        out["run"].append(l.get("id"))
        if l.get("call") == "straight" and not _ducked(l):
            out["missing"].append(l.get("id"))
    return out


def problems(spec):
    a = analyse(spec)
    if not a["missing"]:
        return []
    return [f"{i}: asked about the speaker's own side, the line blames another party instead of answering and is called Straight with no duck chip" for i in a["missing"]]


def apply(spec):
    a = analyse(spec)
    for l in spec.get("lines") or []:
        if l.get("id") in a["missing"]:
            l["chips"] = (l.get("chips") or []) + [{"kind": "duck", "label": "Ducked the question", "source": "blame_gate.py: blames another party instead of answering for his own side"}]
    n = sum(1 for l in spec.get("lines") or [] if _ducked(l))
    spec.setdefault("answer_row", {})["ducked"] = n
    for c in (spec.get("card") or {}).get("columns") or []:
        c.setdefault("answers", {})["ducked"] = n
    return a


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    spec = json.load(open(args[0]))
    if "--write" in argv:
        a = apply(spec)
        json.dump(spec, open(args[0], "w"), indent=1)
        print(json.dumps({"fixed": a["missing"], "review": a["review"]})); return 0
    p = problems(spec)
    a = analyse(spec)
    for x in p:
        print("FAIL", x)
    for i in a["review"]:
        print("REVIEW", i, "blames another party but also speaks for his own office: read it")
    print("blame_gate:", "FAIL" if p else "PASS")
    return 1 if p else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
