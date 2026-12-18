"""Thumbnail gate for uploads (Max 2026-12-13: "I'm going to break my phone if you upload something with the wrong
thumbnail again" - five wrong thumbnails in two days; the 12-13 Pirro rebuild re-used the earlier run's thumb.jpg, drawn in
the retired two-face "stack" layout).

A thumbnail may go to YouTube only if thumb_card.mjs drew it: <thumb>.stamp.json must exist beside it, its sha256 must match
the file's bytes (so a copied, edited or re-exported image fails), and its layout must be a current one. Single Shorts use
the one-face "deepdive" layout; "lineup" stays for countdowns. "stack" and "solo" are retired.
No override: a thumbnail that fails is re-rendered with thumb_card.mjs, never pushed through.
"""
import hashlib
import json
import os

CURRENT_LAYOUTS = ("deepdive", "lineup", "seven", "headlines")  # headlines: ONE <NOUN>. <COUNT> HEADLINES. cards (Max 2026-12-16)  # seven: ONE <NOUN>. SEVEN HEADLINES. (Max 2026-12-15)


def check_thumb(path):
    """Return a list of reasons this thumbnail may not be uploaded (empty = OK)."""
    if not os.path.isfile(path):
        return [f"{path} does not exist"]
    stamp = path + ".stamp.json"
    if not os.path.isfile(stamp):
        return [f"{path} has no {os.path.basename(stamp)}: it was not drawn by thumb_card.mjs in this run; render it"]
    try:
        s = json.load(open(stamp))
    except ValueError:
        return [f"{stamp} is not JSON"]
    errs = []
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if s.get("sha256") != sha:
        errs.append(f"{path} is not the image thumb_card.mjs drew (sha256 differs from its stamp): re-render it")
    if s.get("layout") not in CURRENT_LAYOUTS:
        errs.append(f"layout {s.get('layout')!r} is retired; use one of {', '.join(CURRENT_LAYOUTS)} (single Shorts: deepdive, one face)")
    # Max 2026-12-18: punchlines, not summaries. thumb_card.mjs refuses a summary before it draws and records which proof
    # passed (quote | hook | exempt); a stamp without it was drawn before the gate existed or by something else: re-render.
    if s.get("punchline") not in ("quote", "hook", "exempt"):
        errs.append("the stamp has no punchline proof (punchline_gate.mjs): re-render with thumb_card.mjs so the card's line is checked as the speaker's own words or a flagged hook")
    return errs
