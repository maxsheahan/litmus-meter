#!/usr/bin/env python3
"""Put the underlines into a Short's spec (Max, 2026-12-10: "Nothing looks underlined in those videos").

The template draws an underline only for spec.lines[].marks, and no cloud step wrote any: the 12-09 and 12-10
cloud Shorts shipped with 0 words underlined and the machine check passed "underlined 0 of 234 answer words".
This tool is that missing step. It runs on the kind A spec, after build_spec.py and before the stills check.

Usage: add_marks.py <spec.json> <words.json> <out.json> [--picks picks.json]

  words.json  whisper word times for the SAME clip the spec's times count from:
              $WHISPER -m $WHISPER_MODEL -f clip.wav -ml 1 -sow -np -oj -of words
  picks.json  optional, {"<line id>": ["exact words", ...]}; a line with no id is keyed "#<index in spec.lines>".
              [] means "no underline on this line" and is only accepted for a straight line.
  Without a pick, a line takes the meter's own quoted words (its tag's words) when they sit in the caption.

Rules checked (each is a refusal, exit 1, nothing written):
  - every line the meter called played down or played up carries at least one underline;
  - the words are in the caption exactly (a second copy is picked with {"words": ..., "nth": 2});
  - no sentence more than half underlined (a pick over half is refused; the meter's quoted words are cut
    to their last words that fit, the same cut build_spec.py makes, and the cut is reported);
  - all underlines together at most 25% of the answer's words (Max approved 22%, refused 39%);
  - every underline is timed from the heard words (at0 = first word starts, at1 = last word ends).
"""
import json, re, sys, argparse, difflib

UL_SENTENCE_MAX = 0.50
UL_SHARE_MAX = 0.25
PAD_S = 0.6          # whisper words looked at this far outside the caption's own at/until


def norm(s):
    s = s.lower().replace("’", "'")
    return [w for w in re.sub(r"[^a-z0-9' ]+", " ", s).split() if w]


def load_words(j):
    """[(word, t0, t1)] from whisper-cli -ml 1 -sow -oj output; a bare [[w, t0, t1], ...] list is taken as is."""
    if isinstance(j, list):
        return [(str(w), float(a), float(b)) for w, a, b in j]
    out = []
    for s in j.get("transcription", []):
        for w in norm(s["text"]):
            out.append((w, s["offsets"]["from"] / 1000.0, s["offsets"]["to"] / 1000.0))
    return out


def find(text, words, nth=1):
    """Character position of the nth copy of words in text (case-insensitive), or -1."""
    lt, w = text.lower(), words.lower()
    a = lt.find(w)
    for _ in range(1, nth):
        a = lt.find(w, a + 1) if a >= 0 else -1
    return a


def time_mark(line, a, words, W):
    """(at0, at1) for the caption words starting at character a, from the heard words; None when they cannot be placed."""
    cap = norm(line["text"])
    i0 = len(norm(line["text"][:a])); n = len(norm(words))
    if n == 0 or i0 + n > len(cap):
        return None
    win = [x for x in W if x[2] >= line["at"] - PAD_S and x[1] <= line["until"] + PAD_S]
    heard = [x[0] for x in win]
    m = {}
    for blk in difflib.SequenceMatcher(None, cap, heard, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            m[blk.a + k] = blk.b + k
    hit = [m[i] for i in range(i0, i0 + n) if i in m]
    if len(hit) < max(1, (n + 1) // 2):          # fewer than half the marked words were heard: do not guess
        return None
    first, last = (m.get(i0), m.get(i0 + n - 1))
    if first is not None:
        t0 = win[first][1]
    else:                                         # a corrected name: start where the word before it ends
        prev = [m[i] for i in range(i0) if i in m]
        t0 = win[prev[-1]][2] if prev else win[hit[0]][1]
    if last is not None:
        t1 = win[last][2]
    else:
        nxt = [m[i] for i in range(i0 + n, len(cap)) if i in m]
        t1 = win[nxt[0]][1] if nxt else win[hit[-1]][2]
    t0 = max(t0, line["at"]); t1 = min(max(t1, t0 + 0.2), line["until"] + PAD_S)
    return round(t0, 2), round(t1, 2)


def add_marks(spec, W, picks=None):
    """Returns (spec with marks, report, problems). The input spec is not changed."""
    spec = json.loads(json.dumps(spec)); picks = picks or {}
    problems, rows, used, seen, need, have = [], [], set(), set(), {}, set()
    spk = spec.get("speaker")
    ans = [(i, l) for i, l in enumerate(spec["lines"]) if l.get("speaker") == spk]
    tot = sum(len(norm(l["text"])) for _, l in ans); ul = 0
    if not W:
        problems.append("no heard words: words.json is empty")
    for i, l in ans:
        key = l.get("id") or "#%d" % i
        if key in seen or (key not in picks and "#%d" % i in picks):   # a claim's second caption shares its id: key it by index
            key = "#%d" % i
        seen.add(l.get("id")); group = l.get("id") or key
        if key in picks:
            used.add(key)
        wc = len(norm(l["text"])); cap = max(1, int(wc * UL_SENTENCE_MAX))
        moved = l.get("call") in ("downplaying", "overplaying")
        want, src = [], None
        if key in picks:
            src = "pick"
            want = [dict(words=p) if isinstance(p, str) else dict(p) for p in picks[key]]
            if not want and moved:
                problems.append("%s: an empty pick on a line called %s; a played down or played up line carries an underline" % (key, l["call"]))
        elif (l.get("tag") or {}).get("words") and find(l["text"], l["tag"]["words"]) >= 0:
            src = "meter"; tw = l["tag"]["words"].split()
            want = [dict(words=" ".join(tw[-cap:]))]
            if len(tw) > cap:
                rows.append(dict(line=key, note="meter's words cut to their last %d (half the sentence): '%s' -> '%s'" % (cap, l["tag"]["words"], want[0]["words"])))
        l.pop("mark", None); l.pop("marks", None)
        if moved:
            need.setdefault(group, (key, l))
        if not want:
            continue
        marks, n_line, spans = [], 0, []
        for m in want:
            a = find(l["text"], m["words"], m.get("nth", 1))
            if a < 0:
                problems.append("%s: '%s' is not in the caption '%s'" % (key, m["words"], l["text"])); continue
            b = a + len(m["words"])
            if any(a < y and x < b for x, y in spans):
                problems.append("%s: '%s' overlaps another underline on the line" % (key, m["words"])); continue
            t = time_mark(l, a, m["words"], W)
            if t is None:
                problems.append("%s: '%s' could not be timed from the heard words (%.2f to %.2f)" % (key, m["words"], l["at"], l["until"])); continue
            spans.append((a, b)); n_line += len(norm(m["words"]))
            marks.append(dict(m, at0=t[0], at1=t[1]))
        if wc and n_line / wc > UL_SENTENCE_MAX:
            problems.append("%s: %d of %d words underlined (max half): '%s'" % (key, n_line, wc, l["text"]))
        if marks:
            marks.sort(key=lambda m: m["at0"]); l["marks"] = marks; ul += n_line; have.add(group)
            rows.append(dict(line=key, source=src, call=l.get("call"), marks=[(m["words"], m["at0"], m["at1"]) for m in marks]))
    for g, (key, l) in need.items():                    # one claim may run over two captions: one underline in either is enough
        if g not in have and not any(p.startswith(key + ":") for p in problems):
            problems.append("%s: called %s and has no underline; pick its words in picks.json: '%s'" % (key, l["call"], l["text"]))
    for k in sorted(set(picks) - used):
        problems.append("picks.json names '%s', which is not a line of %s" % (k, spk))
    share = ul / tot if tot else 0.0
    if share > UL_SHARE_MAX:
        problems.append("underlined %d of %d answer words = %.0f%% (max %.0f%%): shorten or drop picks on straight lines first" % (ul, tot, 100 * share, 100 * UL_SHARE_MAX))
    if not ul and tot:
        problems.append("nothing is underlined")
    return spec, dict(underlined=ul, answer_words=tot, share=round(share, 3), lines=rows), problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("words"); ap.add_argument("out"); ap.add_argument("--picks")
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    if str(spec.get("kind", "")).startswith("C"):
        sys.exit("add_marks.py runs on each segment's kind A spec, before compile_spec.py (which carries the marks over)")
    out, rep, problems = add_marks(spec, load_words(json.load(open(a.words))), json.load(open(a.picks)) if a.picks else None)
    print("underlined %d of %d answer words = %.0f%% (max %.0f%%)" % (rep["underlined"], rep["answer_words"], 100 * rep["share"], 100 * UL_SHARE_MAX))
    for r in rep["lines"]:
        print("  " + json.dumps(r, ensure_ascii=False))
    if problems:
        print("PROBLEMS:", *problems, sep="\n  "); sys.exit(1)
    json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False)
    print("no problems; wrote " + a.out)


if __name__ == "__main__":
    main()
