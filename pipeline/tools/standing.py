#!/usr/bin/env python3
"""Judge and combine the F1 left-standing reading (reference/method-F1.md) from standing-read.mjs's raw runs.

Usage: standing.py <standing-plan.json> <out.json> <standing-1.json> [<standing-2.json> ...]

Code checks every reading (words found in the line, host_words found in host_next, enums), voids what fails, and
combines the runs: a line is a claim when most runs read a claim with valid words; it is LEFT STANDING when at least
two runs (a majority) read it `let it stand`. Never says whether a claim is true. Writes per-line results plus the
group tally {claims, left_standing, checked} the friendly-interview end screen shows ("Left standing: 3 of 3")."""
import json, re, sys

CLAIMS = ("number", "cause", "charge")
HOST = ("pushed back", "asked for more", "let it stand")


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9%' ]", " ", (s or "").lower().replace("’", "'"))).strip()


def found(hay, needle):
    n = norm(needle)
    return len(n.split()) >= 1 and len(n) >= 3 and n in norm(hay)


def judge(r, text, host_next):
    """one raw reading -> {claim, host, words, host_words, voided}"""
    out = dict(claim=None, host=None, words=r.get("words"), host_words=r.get("host_words"), voided=None)
    c = r.get("claim")
    if c not in CLAIMS + ("none",):
        out["voided"] = "claim not recognized"; return out
    if c == "none":
        out["claim"] = "none"; return out
    if not found(text, r.get("words")):
        out["voided"] = "words not found in the line"; return out
    h = r.get("host")
    if h not in HOST:
        out["voided"] = "host not one of %s" % ", ".join(HOST); return out
    if h != "let it stand" and not found(host_next, r.get("host_words")):
        out["voided"] = "host_words not found in host_next"; return out
    out.update(claim=c, host=h)
    return out


def combine(plan, runs):
    res = []
    for g in plan:
        lines = []
        for l in g["lines"]:
            js = []
            for run in runs:
                rg = next((x for x in run if x.get("group") == g["group"]), {"readings": []})
                r = next((x for x in rg["readings"] if x.get("id") == l["id"]), None)
                js.append(judge(r, l["text"], g.get("host_next", "")) if r else dict(claim=None, host=None, voided="no reading"))
            valid = [j for j in js if not j.get("voided")]
            claims = [j for j in valid if j["claim"] in CLAIMS]
            is_claim = len(claims) * 2 > len(runs)
            stand = sum(1 for j in claims if j["host"] == "let it stand")
            kind = max(CLAIMS, key=lambda k: sum(1 for j in claims if j["claim"] == k)) if claims else None
            words = next((j["words"] for j in claims if j["claim"] == kind), None)
            lines.append(dict(id=l["id"], text=l["text"], claim=kind if is_claim else None, words=words if is_claim else None,
                              left_standing=bool(is_claim and stand * 2 > len(runs)), runs=js))
        n = [x for x in lines if x["claim"]]
        res.append(dict(group=g["group"], asked=g.get("asked", ""), host_next=g.get("host_next", ""), lines=lines,
                        claims=len(n), left_standing=sum(1 for x in n if x["left_standing"]),
                        checked=sum(1 for x in n if not x["left_standing"])))
    return res


def main(argv):
    if len(argv) < 3:
        print(__doc__); return 2
    plan = json.load(open(argv[0]))
    out = combine(plan, [json.load(open(p)) for p in argv[2:]])
    json.dump(out, open(argv[1], "w"), indent=1, ensure_ascii=False)
    for g in out:
        print(json.dumps({"group": g["group"], "claims": g["claims"], "left_standing": g["left_standing"], "checked": g["checked"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
