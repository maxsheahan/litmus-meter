#!/usr/bin/env python3
"""Stack a host's STATEMENTS the way the dashboard stacks a host's question (Max 2026-12-17/18: "Kennedy's questions need to
stack. Look at Elizabeth Warren. It stacks what she does, and then it says the way she frames her question.").

A question puts three things on screen: the tag line over the footage (function, type, target), the quoted question under it
(it stays up through the guest's answer), and the host pane's QUESTION FRAMING block (head, chips, note). A host who asks no
question (Kennedy: statements, PR 128 `no_question`) gets none of them from the analysis: the pane read OWN ASSERTION, the tag
line read CONTEXT. This tool writes the same three things from stages the builder supplies, one per statement that lands.

  stack_statements.py <dash-spec.json> <stages.json> [--write]     checks and prints; --write patches the spec in place

stages.json: [{"at": <clip s, when the statement's last word lands>, "until": <optional clip s: the analysis' own question stack takes over>, "quote": "<his words, verbatim from the pages>",
               "tags": [function, type, target], "head": "...", "chips": ["DIRECT", ...], "note": "<how he frames it>"}, ...]
Gate (exit 1): `at` rising and inside the clip; the quote is a verbatim run of the host's caption words (no paraphrase);
exactly 3 tags; 1 to 3 chips; a head and a note of at most 90 characters; every host-mode state after the first stage carries
the latest stage. Labels are the builder's reading of his words, not a model call: say so in REPORT.md.
"""
import copy
import json
import re
import sys


def _norm(s):
    return re.sub(r"[^a-z0-9' ]+", " ", s.lower().replace("\u2019", "'")).split()


def host_words(spec):
    return [w["w"] for p in spec["pages"] if p["speaker"] == "host" for w in p["words"]]


def check(spec, stages):
    errs = []
    hw = _norm(" ".join(host_words(spec)))
    last = -1.0
    for n, s in enumerate(stages):
        at = s.get("at")
        if not isinstance(at, (int, float)) or not (last < at <= spec["clip_seconds"]):
            errs.append(f"stage {n}: at {at} not rising inside the clip")
        else:
            last = at
        q = _norm(s.get("quote", ""))
        if not q or not any(hw[i:i + len(q)] == q for i in range(len(hw) - len(q) + 1)):
            errs.append(f"stage {n}: quote is not a verbatim run of the host's caption words")
        if len(s.get("tags") or []) != 3:
            errs.append(f"stage {n}: needs exactly 3 tags")
        if not 1 <= len(s.get("chips") or []) <= 3:
            errs.append(f"stage {n}: needs 1 to 3 chips")
        if not s.get("head"):
            errs.append(f"stage {n}: no head")
        if not s.get("note") or len(s["note"]) > 90:
            errs.append(f"stage {n}: note missing or over 90 characters")
    return errs


def _stage_at(stages, t):
    """The stage in force at t: the latest with at <= t, unless its optional `until` has passed (the analysis' own question stack
    takes over from there: homework Short, where Kennedy's real question lands at 51.45 s)."""
    cur = [s for s in stages if s["at"] <= t + 1e-6]
    if not cur or ("until" in cur[-1] and t >= cur[-1]["until"] - 1e-6):
        return None
    return cur[-1]


def apply(spec, stages):
    tl = spec["timeline"]
    for s in stages:  # a state exactly at each stage time, copied from the state in force there
        if not any(abs(e["t"] - s["at"]) < 1e-6 for e in tl):
            prev = [e for e in tl if e["t"] < s["at"]][-1]
            e = copy.deepcopy(prev)
            e["t"] = e["src"] = s["at"]
            tl.append(e)
    tl.sort(key=lambda e: e["t"])
    for e in tl:
        s = _stage_at(stages, e["t"])
        if not s:
            continue
        e["question"] = s["quote"]
        e["qtag"] = s["tags"]
        i = e.setdefault("interviewer", {})
        i["frame"] = {"head": s["head"], "note": s["note"], "chips": s["chips"]}
        i["target"] = {"label": s["tags"][2]}
    return spec


def verify(spec, stages):
    errs = []
    for e in spec["timeline"]:
        cur = _stage_at(stages, e["t"])
        cur = [cur] if cur else []
        if cur and (e.get("question") != cur[-1]["quote"] or (e.get("interviewer") or {}).get("frame", {}).get("note") != cur[-1]["note"]):
            errs.append(f"state at {e['t']} does not carry the latest stage")
    return errs


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    stages = json.load(open(sys.argv[2]))
    errs = check(spec, stages)
    if not errs:
        apply(spec, stages)
        errs = verify(spec, stages)
    if errs:
        print("FAIL\n" + "\n".join(errs))
        sys.exit(1)
    if "--write" in sys.argv:
        json.dump(spec, open(sys.argv[1], "w"), indent=1)
    print(f"ok: {len(stages)} stages" + (" written" if "--write" in sys.argv else ""))
