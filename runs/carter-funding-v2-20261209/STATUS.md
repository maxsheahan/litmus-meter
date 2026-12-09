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

## Re-run 2 on template-meter64 (2026-12-09, yosemite branch b14aab2)

**Status: STOPPED AT STILLS GATE, item 11.** No upload, no ElevenLabs spend. (A render was made to look at; it is not committed: it was built before the card fix below.)

`check_short.py --stills --template template-meter64.html`: exit 1, **1 FAIL**:
- **Item 11**: `Troy Carter: live HEAT 1.5, card heat 1.1`. The live readout is the last claim's own heat (his last two claims score 1.5); the card shows the verdict heat 1.1. The two numbers come from different meter outputs (dial per line vs verdict3), so the viewer sees 1.5 then 1.1. Not changed: changing either number would be editing the scores.

`spec_diff`: exit 0. `precheck`: only CARD TOO DENSE (accepted). `precheck-worst`: crashes on the v64 page after variant A (TypeError reading 'closest'); variant A's chip findings are its own clones of claim 1's chips.

Fixed in the spec (`spec-v1.json`):
- **The report card was blank in every earlier v2 spec**: `card.pages[]` had no `at`, so every page's opacity was NaN. Pages now at 0 / 7.4 s after close; "What he used" dropped (nothing on it for Carter; 42% blank, item 19).
- Header: the answer clip carries the short question (it showed only "(D-LA.)"), and the card header uses the short question (the long one was cut off mid-sentence).
- Duck merge: 6 of 6 claims ducked (card "Ducked: 6 of 6", answer box "DUCKED"). v64 stacks every claim's chips in one clip and the 828 px row holds one badge + duck pair, so claim 1 shows "Straight" + "Ducked the question" and holds; claims 2-6 have `badge: false` and keep their calls in the graph, count and card.
- Captions for claims 5 and 6 split into `cont` chunks at "but" (54.53) and "ready" (62.08): the 3-line captions touched the name line (item 17).
- `voice.end` back to 65.3 (67.0 ran into O'Donnell's next question at 65.82); `hold.secs` 24 (18.2 cut the narration); `endcard.secs` 4.45 for the music tail; card row labels shortened to one line each.
- Fonts: Archivo and JetBrains Mono were not installed by setup.sh, so all earlier stills results were measured in fallback fonts. Installed at 5.3.0.

Ready once item 11 is resolved: final mix from the committed vo-v1 wavs measured -14.5 LUFS / -1.9 dBTP, end_tail PASS (tail 1.53 s); starts 67.5 71.02 74.66 77.52 82.2 91.2; package.json and social_text (exit 0) are in this folder.
