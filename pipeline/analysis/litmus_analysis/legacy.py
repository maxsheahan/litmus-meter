"""Adapters from pre-v1 Shorts specs (template-meter <= 67) into the v1 model. Nothing here deletes or rewrites a
legacy file; old specs keep rendering with their old template."""
from __future__ import annotations

from . import ph
from .conversation import clip_to_src


def meter_scores(spec: dict, conv: dict, edits: list[list[float]]) -> dict:
    """Map the meter's per-line p/H scores (legacy field `heat`) onto source utterances.
    A legacy line is matched to the utterance that contains its clip midpoint (converted to source time)."""
    out = {}
    lead = spec.get("voice", {}).get("start", 0.0)
    for line in spec.get("lines", []):
        r = ph.from_legacy_heat(line)
        if not r:
            continue
        mid = (line["at"] + line["until"]) / 2 - lead
        src = clip_to_src(mid, edits)
        for u in conv["utterances"]:
            if u["t0"] - 0.3 <= src <= u["t1"] + 0.3 and u["role"] == "guest":
                prev = out.get(u["id"])
                if not prev or r["raw"] > prev["raw"]:
                    out[u["id"]] = dict(r, legacy_line=line.get("id"))
                break
    return out
