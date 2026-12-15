"""Observable language indicators (p/H features and emphasis markers).

These are CANDIDATES, never verdicts (methodology: docs/methodology/ph.md, emphasis.md). The lexicon finds words a
reader could point at; the exchange analysis then says, for each candidate, whether it functions that way in context
("just" in "We're just displaying it" minimizes; "just" in "I just want to end with this" does not). Only confirmed
indicators are underlined on screen or move a meter, so a word list can never move the needle on its own.

This absorbs the useful part of the retired standalone "heat" lexical work (litmus-private v2 loudness/heatq trial
scorers measured text intensity from marked spans): the same feature families are kept here as inspectable evidence
for the one canonical p/H score instead of a second number.
"""
from __future__ import annotations

import re

from .words import norm

# family -> list of phrases (lower-case, space separated, apostrophes kept). Multi-word phrases match consecutive words.
FAMILIES: dict[str, list[str]] = {
    # p/H magnitude features
    "absolute": ["always", "never", "everyone", "everybody", "nobody", "no one", "all", "every", "nothing", "everything",
                 "completely", "totally", "entirely", "absolutely", "100 percent"],
    "superlative": ["best", "worst", "greatest", "biggest", "largest", "most", "least", "highest", "lowest",
                    "first ever", "ever", "of all time", "of all people"],
    "catastrophe": ["disaster", "catastrophe", "catastrophic", "crisis", "collapse", "destroy", "destroyed", "end of",
                    "existential", "apocalypse", "nightmare", "chaos", "criminal code", "zealots"],
    "certainty": ["obviously", "clearly", "of course", "undeniably", "without a doubt", "guarantee", "certainly",
                  "make no mistake", "the fact is"],
    "either_or": ["either", "or else", "unless"],
    "hedge": ["maybe", "perhaps", "might", "could", "possibly", "probably", "i think", "i believe", "i guess",
              "seems", "it seems", "some", "a bit", "somewhat", "in part", "arguably"],
    "bounded": ["percent", "per cent", "million", "billion", "thousand", "since", "according to", "data", "report",
                "study", "law says", "statute", "section"],
    # emphasis direction markers
    "minimizer": ["just", "only", "merely", "simply", "a handful", "a few", "isolated", "minor", "a little", "barely",
                  "nothing more than", "a small", "not a big deal", "no big deal", "out there"],
    "amplifier": ["massive", "unprecedented", "devastating", "epidemic", "existential", "huge", "enormous",
                  "tremendous", "extreme", "historic", "incredible", "out of control", "skyrocketing", "very"],
}

# Phrases whose first word is too common alone: matched only as the full phrase.
_PHRASE_ONLY = {"out there", "a few", "a little", "a small", "of all people", "end of"}


def _compile() -> list[tuple[str, list[str]]]:
    out = []
    for fam, phrases in FAMILIES.items():
        for p in phrases:
            out.append((fam, [norm(x) for x in p.split()]))
    out.sort(key=lambda x: -len(x[1]))  # longest first so "of all people" wins over "all"
    return out


_PATTERNS = _compile()


def scan(words: list[dict], w0: int, w1: int) -> list[dict]:
    """Indicators inside words[w0..w1] (inclusive). Returns [{family, phrase, w0, w1}], non-overlapping (longest phrase wins)."""
    toks = [norm(words[i]["w"]) for i in range(w0, w1 + 1)]
    taken: set[int] = set()
    hits = []
    for fam, pat in _PATTERNS:
        n = len(pat)
        for k in range(0, len(toks) - n + 1):
            if toks[k:k + n] != pat:
                continue
            idx = set(range(k, k + n))
            if idx & taken:
                continue
            taken |= idx
            hits.append({"family": fam, "phrase": " ".join(pat), "w0": w0 + k, "w1": w0 + k + n - 1})
    hits.sort(key=lambda h: (h["w0"], h["family"]))
    return hits


def find_span(words: list[dict], w0: int, w1: int, quote: str) -> tuple[int, int] | None:
    """Locate a verbatim quote (punctuation/case-insensitive) inside words[w0..w1]. None when it is not verbatim."""
    q = [norm(x) for x in re.split(r"\s+", quote.strip()) if norm(x)]
    if not q:
        return None
    toks = [norm(words[i]["w"]) for i in range(w0, w1 + 1)]
    for k in range(0, len(toks) - len(q) + 1):
        if toks[k:k + len(q)] == q:
            return (w0 + k, w0 + k + len(q) - 1)
    return None
