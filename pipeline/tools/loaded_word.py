#!/usr/bin/env python3
"""How each outlet used a story's loaded word: quoted it, attributed it, wrote it in its own voice, or left it out.

Max 2026-12-13: "globalism" was one side's boogeyman word and "that context matters too". Approved beat (coordinator
proposal, Max's go 2026-12-13): the loaded word, what it means, who uses it, and which outlets repeated it as fact versus
put it in quotes. Runs in Part A on the BUILT snapshot story, BEFORE excerpt paragraphs are dropped, and keeps only the
classification (no article text leaves the box).

Classes per outlet (its title plus excerpt paragraphs; the strongest use wins, own voice > attributed > quoted):
  quoted      the word sits inside quotation marks
  attributed  outside quotes, in a sentence that hands it to a speaker (says, said, declares, told, according to, called)
  own voice   outside quotes with no speaker: the outlet states it as its own description
  absent      not used
Usage: python3 loaded_word.py <story-with-paragraphs.json> <word> [<word> ...]  -> prints JSON {"words": [...]} for the
story's `loaded` field. Stdlib only.
"""
import json, re, sys

QUOTES = set('"“”‘’\'')
SPEAKER = re.compile(r"\b(says|said|say|declares?|declared|told|tells|according to|called|calls|argued|argues|insisted|warned|claims?|claimed)\b", re.I)
RANK = {"absent": 0, "quoted": 1, "attributed": 2, "own voice": 3}


def in_quotes(text, i):
    """True when position i is inside a quotation (apostrophes between letters do not count)."""
    open_ = False
    for j, c in enumerate(text[:i]):
        if c in QUOTES:
            prev = text[j - 1] if j else " "
            nxt = text[j + 1] if j + 1 < len(text) else " "
            if c in "'’" and prev.isalpha() and nxt.isalpha():
                continue  # apostrophe
            if c in "'’" and prev.isalpha() and not open_:
                continue  # possessive s'
            open_ = not open_
    return open_


def classify(texts, word):
    best = "absent"
    pat = re.compile(rf"\b{re.escape(word)}", re.I)
    for t in texts:
        for s in re.split(r"(?<=[.!?])\s+", t):
            for m in pat.finditer(s):
                if in_quotes(s, m.start()):
                    use = "quoted"
                elif SPEAKER.search(s):
                    use = "attributed"
                else:
                    use = "own voice"
                if RANK[use] > RANK[best]:
                    best = use
    return best


def outlet_uses(story, word):
    by = {}
    for m in story["members"]:
        texts = [m.get("title") or ""] + list((m.get("excerpt") or {}).get("paragraphs") or [])
        name = re.split(r"\s+[—–-]\s+", m["outletName"])[0].strip()
        use = classify(texts, word)
        if RANK[use] >= RANK[by.get(name, "absent")]:
            by[name] = use
    return [{"outlet": k, "use": v} for k, v in by.items()]


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: loaded_word.py <story.json> <word> [...]")
    story = json.load(open(sys.argv[1]))
    print(json.dumps({"words": [{"word": w, "outlets": outlet_uses(story, w)} for w in sys.argv[2:]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
