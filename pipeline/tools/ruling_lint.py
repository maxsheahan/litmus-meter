#!/usr/bin/env python3
"""Wording gate: no script, voice line or screen text may say what Max has ruled out. Run BEFORE voicing and again
BEFORE every render, on every file the cut reads words from (brief, lines/voice-lines, data, card text).

Why (Max 2026-12-15, "6 all 6", speed audit): the G20 Seven Headlines v3 was rendered with voice line b7 still saying
"Seven headlines, one speech" after Max had ruled "one speech" inaccurate ("one dinner, two stories"). The coordinator
caught it after the render; a re-render costs about 4 minutes and his attention. A ruling about wording goes into the
episode's rulings.json the moment he makes it, and this gate refuses any file that still carries it.

Rulings: pipeline/rulings/global.json (standing), the quotes Max has turned down (tiktok_gap/rejected_quotes.txt), plus any --rulings files (the episode's), each
  {"banned": [{"phrase": "one speech", "why": "Max 12-15 5:30 PM: one dinner, two stories"}]}
Matching ignores case, curly vs straight quotes and runs of spaces.
Usage: python3 ruling_lint.py [--rulings episode/rulings.json ...] <file> [<file> ...]
  .json files: every string value is checked, reported by its key path; other files: line by line.
Exit 0 prints "ruling_lint: PASS"; exit 1 lists every hit with the ruling's reason.
"""
import json, os, re, sys

TURNED_DOWN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tiktok_gap", "rejected_quotes.txt")
GLOBAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rulings", "global.json")


def norm(t):
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t).strip().lower()


def turned_down():
    """Quotes Max has turned down, one list for every video: <the opening words> | <when and why>."""
    with open(TURNED_DOWN, encoding="utf-8") as f:
        rows = [l.partition("|") for l in f if l.strip() and not l.startswith("#")]
    return [{"phrase": a.strip(), "why": f"Max turned this quote down, {b.strip()}; use another"} for a, _, b in rows]


def load_rulings(paths):
    banned = []
    for p in paths:
        with open(p) as f:
            banned += json.load(f).get("banned", [])
        if p == GLOBAL: banned += turned_down()
    return banned


def strings(obj, path=""):
    if isinstance(obj, str):
        yield path or "$", obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")


def texts(fname):
    with open(fname) as f:
        raw = f.read()
    if fname.endswith(".json"):
        yield from strings(json.loads(raw))
    else:
        for i, line in enumerate(raw.splitlines(), 1):
            yield f"line {i}", line


def lint(banned, named_texts):
    """named_texts: iterable of (file, where, text). Returns a list of problem strings."""
    out = []
    for fname, where, text in named_texts:
        t = norm(text)
        for b in banned:
            if norm(b["phrase"]) in t:
                out.append(f'{fname} {where}: says "{b["phrase"]}" ({b.get("why", "ruled out")}): {text.strip()[:120]}')
    return out


def main(argv):
    rules, files, i = [GLOBAL], [], 0
    while i < len(argv):
        if argv[i] == "--rulings":
            rules.append(argv[i + 1]); i += 2
        else:
            files.append(argv[i]); i += 1
    if not files:
        sys.exit(__doc__)
    bad = lint(load_rulings(rules), ((f, w, t) for f in files for w, t in texts(f)))
    if bad:
        print("\n".join(bad))
        sys.exit(1)
    print("ruling_lint: PASS")


if __name__ == "__main__":
    main(sys.argv[1:])
