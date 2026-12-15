"""LITMUS p/H: the one canonical measure of rhetorical intensity and proportionality.

Internal resolution: the validated 1.0-5.0 scale, one decimal, scored by the meter's rubric (server/rubric.ts, itself
adapted from litmus-private calibration.ts). Every historical score, scoring key and accuracy sample is on this scale,
so it stays the stored value.

Display resolution: 0-14 on the strip, midpoint 7, by a fixed linear map  display = (raw - 1.0) * 3.5.
  raw 1.0 -> 0, 3.0 -> 7 (midpoint, centre of Mixed Signals), 5.0 -> 14. 41 raw steps map to 41 positions; the map is
  invertible, so any historical 1-5 score has an exact strip position and nothing new is claimed. The strip shows a
  position and a band word, never a decimal: one decimal on a 0-14 scale would claim precision the scorer does not have
  (repeatability on speech: rank agreement 0.63, same band 60 of 126; vault LITMUS hub).

Heat consolidation (docs/methodology/heat-consolidation.md): the number the Shorts dashboard showed as "HEAT" was this
same score under another name. From schema v1 the field is `ph`; legacy specs are read through `from_legacy_heat`.
"""
from __future__ import annotations

import re
from pathlib import Path

RUBRIC_TS = Path(__file__).resolve().parents[3] / "server" / "rubric.ts"

# Band boundaries: a band holds raw < below. Kept equal to server/rubric.ts BANDS (tests/test_ph.py parses rubric.ts).
# Names follow litmus-private calibration.ts since 2026-12-06 (low band "Calm"; the meter's rubric.ts still says
# "Proportionate": the audit lists that as a naming conflict, not a scale difference).
BANDS = [(1.5, "Calm"), (2.5, "Grounded"), (3.5, "Mixed Signals"), (4.5, "Running Hot"), (float("inf"), "Hyperbolic")]
LOW_END, HIGH_END = "PRACTICAL", "HYPERBOLIC"  # strip endpoint words (Max, 2026-12-15 brief)


def clamp_raw(x: float) -> float:
    return round(min(5.0, max(1.0, float(x))), 1)


def to_display(raw: float) -> float:
    return round((clamp_raw(raw) - 1.0) * 3.5, 2)


def from_display(d: float) -> float:
    return clamp_raw(d / 3.5 + 1.0)


def band(raw: float) -> str:
    r = clamp_raw(raw)
    for below, name in BANDS:
        if r < below:
            return name
    return BANDS[-1][1]


def reading(raw: float | None, source: str) -> dict | None:
    if raw is None:
        return None
    return {"raw": clamp_raw(raw), "display": to_display(raw), "band": band(raw), "scale": "1-5 internal, 0-14 display",
            "source": source}


def from_legacy_heat(line: dict) -> dict | None:
    """Adapter for pre-v1 Shorts specs (template-meter <= 67): line['heat'] is a p/H raw score."""
    h = line.get("heat")
    if h is None or line.get("status") == "noclaim" or line.get("claim") is False:
        return None
    return reading(h, "legacy-spec heat field (meter rubric.ts score)")


def rubric_bands() -> list[tuple[float, str]]:
    """Parse BANDS from server/rubric.ts (for the consistency test)."""
    src = RUBRIC_TS.read_text()
    return [(float("inf") if b == "Infinity" else float(b), n)
            for b, n in re.findall(r"below:\s*([\d.]+|Infinity),\s*label:\s*\"([^\"]+)\"", src)]
