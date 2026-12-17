#!/usr/bin/env python3
"""punct: captions and voiced lines carry real punctuation (Max, 2026-12-17: "for future videos, we need accurate punctuation.
Periods, question marks, all that stuff.").

Whisper -ml 1 word lists and hand-typed specs lose it (the Bessent spec had 6 punctuated words in 20 caption pages), so a
caption reads as one run-on. Two jobs:
  problems(pages)   -> failures for a dash-spec / spec "pages" list (role interviewer|guest, words [{w,...}]): every speaker turn
                       ends with . ? ! or an ellipsis; a long turn has a sentence end every 40 words at most; a host sentence
                       that opens like a question (who/what/why/did/do/is...) ends in a question mark.
  line_problems(s)  -> the same for one voiced line of prose (headlines beats, signoff): ends with terminal punctuation, a
                       question-shaped sentence ends with ?.
  apply(pages, transcript) -> copies punctuation (and capitals) from the punctuated transcript text (Whisper without -ml 1) onto the page
                       words by matching words in order; never changes a word's letters. Unmatched words stay as they were.
CLI: punct.py <dash-spec.json> [--transcript clip.txt --write]  exit 1 on any problem. Future videos only; nothing runs on cuts already made.
"""
import json, re, sys

END = re.compile(r"""[.?!…]["'”’)\]]*$""")
QOPEN = {"who", "whom", "whose", "what", "when", "where", "why", "how", "which", "did", "do", "does", "is", "are", "was", "were", "can",
         "could", "will", "would", "should", "shall", "have", "has", "had", "isn't", "aren't", "wasn't", "don't", "doesn't", "didn't",
         "won't", "wouldn't", "can't", "couldn't", "shouldn't", "haven't", "hasn't"}
SUBORD = {"when", "where"}   # also open a subordinate clause; a question has an auxiliary right after them ("When did you ...")
AUX = {"did", "do", "does", "is", "are", "was", "were", "can", "could", "will", "would", "should", "shall", "have", "has", "had",
       "isn't", "aren't", "wasn't", "don't", "doesn't", "didn't", "won't", "wouldn't", "can't", "couldn't", "shouldn't"}
MAX_RUN = 40          # words allowed between sentence ends
QMAX = 30             # a question sentence is shorter than this; a longer "How ..." opener is a statement
SPLIT = re.compile(r"(?<=[.?!…])[\"'”’)\]]*\s+")


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def sentences(text):
    return [s.strip() for s in SPLIT.split(text.strip()) if s.strip()]


def _question_shaped(s):
    ws = s.split()
    if ":" in " ".join(ws[:6]):  # "What comes next: Vance ..." is a label, not a question
        return False
    if len(ws) > 1 and norm(ws[0]) in SUBORD and norm(ws[1]) not in AUX:
        return False  # "When the rule was finally issued, you put out a press release." is a statement (Cantor 2026-12-17)
    if norm(ws[0]) == "which" and len(ws) > 8:
        return False  # "Which is the fancy DC way of saying it was your job ..." is a statement (Bessent 2026-12-17)
    return bool(ws) and norm(ws[0]) in QOPEN and len(ws) <= QMAX


def line_problems(text, who="line", question_only_if=True):
    t = (text or "").strip()
    out = []
    if not t:
        return [f"{who}: empty"]
    if not END.search(t):
        out.append(f"{who}: does not end with . ? or ! ('...{t[-30:]}')")
    for s in sentences(t):
        if _question_shaped(s) and not re.search(r"\?[\"'”’)\]]*$", s) and re.search(r"[.!]$", s):
            out.append(f"{who}: reads as a question but ends '{s[-1]}' ('{s[:60]}')")
    return out


def turns(pages):
    cur = None
    for p in pages:
        if p.get("ack"):
            continue
        if cur and cur["role"] == p["role"] and cur["speaker"] == p.get("speaker"):
            cur["words"] += [w["w"] for w in p["words"]]
            cur["t1"] = p["t1"]
        else:
            if cur:
                yield cur
            cur = {"role": p["role"], "speaker": p.get("speaker"), "t0": p["t0"], "t1": p["t1"], "words": [w["w"] for w in p["words"]]}
    if cur:
        yield cur


def problems(pages):
    out = []
    for t in turns(pages):
        ws, where = t["words"], f"{t['speaker']} turn at {t['t0']:.1f} s"
        if not ws:
            continue
        if not END.search(ws[-1]):
            out.append(f"{where}: ends '{' '.join(ws[-4:])}' with no . ? or !")
        run = 0
        for w in ws:
            run = 0 if END.search(w) else run + 1
            if run > MAX_RUN:
                out.append(f"{where}: {MAX_RUN}+ words in a row with no sentence end (no periods or question marks in the captions)")
                break
        if t["role"] != "guest":
            for s in sentences(" ".join(ws)):
                if _question_shaped(s) and re.search(r"[.!]$", s):
                    out.append(f"{where}: reads as a question but ends '{s[-1]}' ('{s[:60]}')")
    return out


def apply(pages, transcript):
    """Copy punctuation/capitalisation from a punctuated transcript onto page words, in order. Returns the number of words changed."""
    toks = transcript.split()
    j = changed = 0
    for p in pages:
        for w in p["words"]:
            n = norm(w["w"])
            if not n:
                continue
            for k in range(j, min(j + 6, len(toks))):
                if norm(toks[k]) == n:
                    if toks[k] != w["w"]:
                        w["w"] = toks[k]
                        changed += 1
                    j = k + 1
                    break
    return changed


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    spec = json.load(open(argv[1]))
    if "--transcript" in argv:
        n = apply(spec["pages"], open(argv[argv.index("--transcript") + 1]).read())
        print(f"punctuation copied onto {n} words")
        if "--write" in argv:
            json.dump(spec, open(argv[1], "w"), indent=1)
    bad = problems(spec["pages"])
    for b in bad:
        print("FAIL", b)
    print("punct ok" if not bad else f"{len(bad)} punctuation problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
