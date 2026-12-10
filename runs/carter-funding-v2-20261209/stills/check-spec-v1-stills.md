# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /tmp/claude-0/s/359477686497/scratchpad/w/carter-funding/v2/spec-v1.json
- spec_md5: 4dd4d3b6f6432a4737c642bb9b730491

Checked 2026-12-09 22:42:50; spec spec-v1.json; template template-meter65.html; runtime 23 s, 0 whisper runs (6 cache hits). Overall: **STILLS PASS** (0 items FAIL, 13 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 36.200 vs 'part.' (the claim's last word) onset 36.190 (spec time, not measured): after by 0.01 s<br>chip 'Ducked the question' first visible 36.800 vs 'Well, and' (the answer's start) onset 33.530 (spec time, not measured): after by 3.27 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 203 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 36.200-64.933 with Troy Carter; his clip ends 64.930 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Carter 33.53-64.93: needle swings 7.6 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 64.60: still over the last 0.8 s (largest move 0.00 deg, rests at 0.0)<br>largest needle step inside a clip 9.2 deg at 47.267 (max 20) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | CARTER peak box within 1 segment of the top lit segment in 100% of 930 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Troy Carter: live HEAT 1.1, card heat 1.1 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'six' (int) at 68.35; on screen then: 0, 6<br>spoken 'six' (int) at 78.12; on screen then: 0, 1, 5, 6<br>spoken '1.1' (dec) at 82.15; on screen then: 1.1<br>spoken 'five' (int) at 83.50; on screen then: 0, 1, 5, 6<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 64.940-68.180 on 'Line by line' (up 64.767-72.733, until below half opacity): hold after the last word 4.55 s (min 0.9)<br>take vo-v1/02.wav words 68.350-71.790 on 'Line by line' (up 64.767-72.733, until below half opacity): hold after the last word 0.94 s (min 0.9)<br>take vo-v1/03.wav words 72.930-75.480 on 'How he spoke' (up 72.933-88.633, until below half opacity): hold after the last word 13.15 s (min 0.9)<br>take vo-v1/04.wav words 75.710-80.090 on 'How he spoke' (up 72.933-88.633, until below half opacity): hold after the last word 8.54 s (min 0.9)<br>take vo-v1/05.wav words 80.280-86.430 on 'How he spoke' (up 72.933-88.633, until below half opacity): hold after the last word 2.20 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 186 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 186 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '5 hyperbolic' 1 px tall (26 px at 1080) at 73.00; '(D-La.)' 5 px tall (24 px at 1080) at 73.00; '6 straight' 5 px tall (24 px at 1080) at 65.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1326: 15% of y 344-1500 blank for 8.0 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 15.7 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, chip 'Ducked the question', at full opacity from 36.933: 27.60 s before the fade starts at 64.530 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-09 22:42 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | take vo-v1/06.wav words 88.640-91.390 on 'end card' (up 88.633-93.000, file end): hold after the last word 1.61 s (min 0.9)<br>NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Carter chip row lands ● Straight 36.200, Ducked the question 36.800 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (64.333-65.100 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-64.93) |
| 45 |  | PASS | every caption sits under its own speaker's name line (unnamed speakers such as 'Reporter' not judged) |
| 48 |  | PASS | name lines carry no web address and no initials outside the known list |

## Not covered here (the judgment audit runs these)

- 2: questions on screen vs tape (wording judgment)
- 3: real parallel (judgment)
- 12: narration true to tape, sources (judgment)
- 15: card shows only what the Short shows (judgment + rulings)
- 16: style lines plain and not disprovable (judgment)
- 21: thumbnail claims (judgment)
- 24: graphics self-explanatory (judgment)
- 27: captions clean verbatim (needs the source captions)
- 32: every factual claim sourced (judgment)
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- STILLS: no video. Template template-meter65.html; opening 0.000 s = 0 frames; footage fade starts 64.530, cut 64.930, end card 88.530; the page timeline (93.000 s) stands in for the file length; narration takes sit at their spec times
- take vo-v1/01.wav placed at 64.930 (stills: at the spec time, not measured): words 64.940-68.180
- take vo-v1/02.wav placed at 68.350 (stills: at the spec time, not measured): words 68.350-71.790
- take vo-v1/03.wav placed at 72.930 (stills: at the spec time, not measured): words 72.930-75.480
- take vo-v1/04.wav placed at 75.690 (stills: at the spec time, not measured): words 75.710-80.090
- take vo-v1/05.wav placed at 80.270 (stills: at the spec time, not measured): words 80.280-86.430
- take vo-v1/06.wav placed at 88.630 (stills: at the spec time, not measured): words 88.640-91.390
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 20.0 s
- item 17: 2.3 s
- item 13: 0.3 s
- item 14: 0.3 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
- item 7: 0.0 s
- item 25: 0.0 s
