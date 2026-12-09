# Leverette-Gallego v2 (New Stack Rebuild)

**Status: STOPPED AT STILLS GATE**

Rebuilt from leverette-gallego-20261209 onto template-meter63. Same 3 template-level stills failures as Carter.

## Stills gate failures (template-level)

- **Item 7**: Badge cycling between 11 claims
- **Item 9**: Needle jitter without settle (non-SEGS Short)
- **Item 17**: "Reasoning", "Played it down", and long org name ("Nat'l Congress of American Indians") overflow safe box

## Scoring

- 11 claims: 1 downplaying (selective_answer), 10 straight, 0 overplaying
- Heat 1.1 Proportionate
- Duck reading: not yet run (stopped at stills gate)

## Re-run 2026-12-09 on the fixed template (main PR #10, commit 957c202)

**Status: STILL STOPPED AT STILLS GATE.** No render, no upload, no ElevenLabs spend.

`check_short.py --stills` on template-meter63.html (from main, fixes for 7/9/17): exit 1, **STILLS FAIL (1 FAIL, 16 NOT-MEASURED)**. Report: `stills-rerun/check-spec-v1-stills.md`.

- Item 7 (badge cycling): no longer fails.
- Item 9 (needle settle): no longer fails.
- **Item 17 FAIL**: `'Nat'l Congress of American Indians' outside the safe box: (369,776)-(919,802), 12.00-126.50 s` (31 px past x=888).

Content flag: that org label sits on Mitchell Leverette's lines (`who`), but the plan brief names him as BLM Eastern States State Director for the Department of the Interior. The label looks wrong as well as too long; check it before the next build.

Template not edited (per the run's instruction).

### Duck reading (run here for the first time)

`duck-read.mjs` expects plan lines as `{id, text}`; the v1 plan has plain strings (a first pass returned 0 readings silently). With ids added (`duck-out/video-plan-ids.json`, `gallego-1..12`): **7 of 12 lines Ducked** (gallego-5 to -10 direct, gallego-11 carried from -10; none voided). The spec's `answer_row` is `{ducked: 0}`, so the spec needs rebuilding with the duck merge before any render.
