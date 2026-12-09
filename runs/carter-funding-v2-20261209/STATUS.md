# Carter Funding v2 (New Stack Rebuild)

**Status: STOPPED AT STILLS GATE**

Rebuilt from carter-funding-20261209 pitch/clip/readings/narration onto template-meter63 + render23 + duck reading + check_short.py.

## Stills gate failures (template-level, unfixable in spec)

- **Item 7**: Chip-row badges cycle between claims. template-meter63 shows one claim badge at a time; with 6 sequential all-straight claims, the badge appears and disappears between each.
- **Item 9**: Needle jitter has no settle mechanism for non-SEGS Shorts. The settle code (line 650) requires SEGS and S.env, which single-clip Shorts do not have. The needle jitters perpetually at ±5.4 degrees.
- **Item 17**: Dashboard "Reasoning" label (hardcoded at 46px in AP constant, line 424) overflows safe box right edge (888px) by 22px, rendering at x=632-910.

## What was done

- Duck reading: 0 ducks (ducked.json empty)
- 3-run scoring: 6 claims, all straight, heat 1.1 Proportionate
- Narration: 6 lines, 136 billed chars, all wavs present
- Spec rebuilt for template-meter63 with clips, chips, card.pages/columns/verdict/receipts/header, report.speakers, who fields, short fields, answer_row
- Voice.end extended from 65.3 to 67.0 to fix items 19 and 25

## Stills check resolved

- Item 45 (name lines "undefined"): Fixed by adding who field to clips and lines
- Item 19 (header overlapping footage): Fixed by shortening clip asked text
- Item 25 (last badge read time): Fixed by extending voice.end

## Re-run 2026-12-09 on the fixed template (main PR #10, commit 957c202)

**Status: STILL STOPPED AT STILLS GATE.** No render, no upload, no ElevenLabs spend.

`check_short.py --stills` on template-meter63.html (from main, fixes for 7/9/17): exit 1, **STILLS FAIL (1 FAIL, 16 NOT-MEASURED)**. Report: `stills-rerun/check-spec-v1-stills.md`.

- Item 7 (badge cycling): no longer fails.
- Item 9 (needle settle): no longer fails.
- **Item 17 FAIL**: `'(D-La.)' and 'I've given you top line hard i' ink 3 px apart at 1080 (0.9 px at 320; min 6), 51.00-57.50 s`. A party label is touching a caption line. This one is now a spatial fail between spec text and the template, not the old "Reasoning" overflow.

Template not edited (per the run's instruction).

### Duck reading: the earlier "0 ducks" was an input bug

`duck-read.mjs` expects plan lines as `{id, text}`; the v1 `video-plan.json` has plain strings, so the model saw `undefined: undefined` and returned no readings (exit 0, 0 raw). Re-run with ids added (`duck-out/video-plan-ids.json`, `carter-1..7`): **7 of 7 lines Ducked** (carter-1, -5, -7 direct; -2, -3, -4 carried from carter-1; -6 carried from carter-5). The spec's `answer_row` and chips do not reflect this, so the spec needs rebuilding with the duck merge before any render.
