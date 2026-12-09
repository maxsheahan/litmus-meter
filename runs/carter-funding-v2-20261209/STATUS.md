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
