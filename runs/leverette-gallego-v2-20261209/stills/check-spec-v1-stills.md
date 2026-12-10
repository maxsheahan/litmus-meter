# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /tmp/claude-0/s/359477686497/scratchpad/w/leverette-gallego/v2/spec-v1.json
- spec_md5: 9e21b3873a5753b474521cc6931d0485

Checked 2026-12-09 22:42:20; spec spec-v1.json; template template-meter65.html; runtime 38 s, 0 whisper runs (6 cache hits). Overall: **STILLS PASS** (0 items FAIL, 13 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | badge '▼ Played down' first visible 28.467 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 0.02 s<br>badge '● Straight' first visible 40.533 vs 'well,' (the claim's last word) onset 40.500 (spec time, not measured): after by 0.03 s<br>badge '● Straight' first visible 64.967 vs 'containers.' (the claim's last word) onset 64.950 (spec time, not measured): after by 0.02 s<br>chip 'Ducked the question' first visible 65.567 vs 'I am' (the answer's start) onset 58.100 (spec time, not measured): after by 7.47 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 332 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 28.467-32.000 with Mitchell Leverette; his clip ends 32.030<br>call '● Straight' up 40.533-47.267 with Mitchell Leverette; his clip ends 47.300<br>call '● Straight' up 64.967-84.267 with Mitchell Leverette; his clip ends 84.320 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Leverette 11.57-32.03: needle swings 24.3 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 37.45-47.30: needle swings 7.5 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 58.10-84.32: needle swings 7.8 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 92.08-94.60: needle swings 7.7 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 108.93-114.00: needle swings 7.2 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 120.67-124.07: needle swings 6.3 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 32.03: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 32.03 rests at -32.4 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>needle before it hides at 47.30: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 47.30 rests at -32.4 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>needle before it hides at 84.33: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 94.60: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 114.00: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 123.73: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4) <br>(+1 more in the JSON) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | LEVERETTE peak box within 1 segment of the top lit segment in 100% of 2012 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mitchell Leverette: live HEAT 1.1, card heat 1.1 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken '11' (int) at 128.34; on screen then: 1, 10, 11<br>spoken 'one' (int) at 130.00; on screen then: 1, 10, 11<br>spoken '1.1' (dec) at 143.59; on screen then: 1.1<br>spoken '5' (int) at 145.09; on screen then: 0, 1, 5, 7, 11<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 124.090-128.120 on 'Line by line' (up 123.900-133.667, until below half opacity): hold after the last word 5.55 s (min 0.9)<br>take vo-v1/02.wav words 128.330-132.570 on 'Line by line' (up 123.900-133.667, until below half opacity): hold after the last word 1.10 s (min 0.9)<br>take vo-v1/03.wav words 133.890-137.820 on 'What he used' (up 133.867-141.533, until below half opacity): hold after the last word 3.71 s (min 0.9)<br>take vo-v1/04.wav words 138.050-140.400 on 'What he used' (up 133.867-141.533, until below half opacity): hold after the last word 1.13 s (min 0.9)<br>take vo-v1/05.wav words 141.690-148.180 on 'How he spoke' (up 141.733-149.767, until below half opacity): hold after the last word 1.59 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 309 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 309 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '10 plain' 1 px tall (24 px at 1080) at 141.50; '1 made it smaller' 5 px tall (24 px at 1080) at 134.00; '1 made it smaller' 5 px tall (24 px at 1080) at 134.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1346: 13% of y 344-1500 blank for 9.8 s (max 40%)<br>page 'What he used' text ends y 1089: 36% of y 344-1500 blank for 7.7 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 8.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-09 22:41 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | take vo-v1/06.wav words 149.770-152.570 on 'end card' (up 149.767-154.200, file end): hold after the last word 1.63 s (min 0.9)<br>NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Leverette chip row lands ▼ Played down 28.467<br>Leverette chip row lands ● Straight 40.533<br>Leverette chip row lands ● Straight 64.967, Ducked the question 65.567 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (123.467-124.233 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-124.07) |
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

- STILLS: no video. Template template-meter65.html; opening 0.000 s = 0 frames; footage fade starts 123.670, cut 124.070, end card 149.670; the page timeline (154.200 s) stands in for the file length; narration takes sit at their spec times
- take vo-v1/01.wav placed at 124.070 (stills: at the spec time, not measured): words 124.090-128.120
- take vo-v1/02.wav placed at 128.330 (stills: at the spec time, not measured): words 128.330-132.570
- take vo-v1/03.wav placed at 133.870 (stills: at the spec time, not measured): words 133.890-137.820
- take vo-v1/04.wav placed at 138.050 (stills: at the spec time, not measured): words 138.050-140.400
- take vo-v1/05.wav placed at 141.670 (stills: at the spec time, not measured): words 141.690-148.180
- take vo-v1/06.wav placed at 149.770 (stills: at the spec time, not measured): words 149.770-152.570
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 33.0 s
- item 17: 4.4 s
- item 14: 0.3 s
- item 13: 0.3 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
- item 11: 0.0 s
- item 5: 0.0 s
- item 25: 0.0 s
- item 7: 0.0 s
