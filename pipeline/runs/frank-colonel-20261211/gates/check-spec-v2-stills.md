# short-check: spec-v2.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run2/spec-v2.json
- spec_md5: 19b98fd272ba394ad501b9562ef876f1

Checked 2026-12-11 13:44:02; spec spec-v2.json; template template-meter66.html; runtime 27 s, 0 whisper runs (6 cache hits). Overall: **STILLS PASS** (0 items FAIL, 13 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | u 'engaged in combat operations' first visible 10.167 vs 'engaged in combat operations' (its own words) onset 10.150 (spec time, not measured): after by 0.02 s<br>badge '▼ Played down' first visible 12.233 vs 'time.' (the claim's last word) onset 12.200 (spec time, not measured): after by 0.03 s<br>chip 'Ducked the question' first visible 12.833 vs 'engaged in combat operations' (the dodge it names (first underlined words of the answer)) onset 10.150 (spec time, not measured): after by 2.68 s<br>u 'very seasoned' first visible 15.333 vs 'very seasoned' (its own words) onset 15.330 (spec time, not measured): after by 0.00 s<br>badge '● Straight' first visible 25.767 vs 'time.' (the claim's last word) onset 12.200 (spec time, not measured): after by 13.57 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 6 of 54 answer words = 11% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 12.233-25.767 with Patrick Frank; his clip ends 28.040<br>call '● Straight' up 25.767-28.033 with Patrick Frank; his clip ends 28.040 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Frank 6.43-28.04: needle swings 34.1 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 27.70: still over the last 0.8 s (largest move 0.00 deg, rests at -60.0)<br>largest needle step inside a clip 12.9 deg at 10.200 (max 20)<br>Frank: needle within 0.0 deg of center before his first marked words at 10.150 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | FRANK peak box within 1 segment of the top lit segment in 97% of 637 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Patrick Frank: live HEAT 1.3, card heat 1.3 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'three' (int) at 31.46; on screen then: 1, 2, 3<br>spoken 'two' (int) at 32.94; on screen then: 1, 2, 3<br>spoken '1.3' (dec) at 48.08; on screen then: 1.3<br>spoken 'five' (int) at 49.68; on screen then: 0, 1, 2, 3, 5<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v2/01.wav words 28.070-30.910 on 'Line by line' (up 27.867-36.433, until below half opacity): hold after the last word 5.52 s (min 0.9)<br>take vo-v2/02.wav words 31.440-35.390 on 'Line by line' (up 27.867-36.433, until below half opacity): hold after the last word 1.04 s (min 0.9)<br>take vo-v2/03.wav words 36.840-41.770 on 'What he used' (up 36.633-45.800, until below half opacity): hold after the last word 4.03 s (min 0.9)<br>take vo-v2/04.wav words 42.290-44.810 on 'What he used' (up 36.633-45.800, until below half opacity): hold after the last word 0.99 s (min 0.9)<br>take vo-v2/05.wav words 46.200-52.330 on 'How he spoke' (up 46.000-53.500, until below half opacity): hold after the last word 1.17 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 116 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 116 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '1 straight' 5 px tall (24 px at 1080) at 28.00; '1 straight' 5 px tall (24 px at 1080) at 28.50; '1 straight' 5 px tall (24 px at 1080) at 29.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1081: 36% of y 344-1500 blank for 8.6 s (max 40%)<br>page 'What he used' text ends y 1089: 36% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 7.5 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '● Straight', at full opacity from 25.767: 1.87 s before the fade starts at 27.640 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-11 13:43 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | take vo-v2/06.wav words 53.510-56.310 on 'end card' (up 53.500-57.890, file end): hold after the last word 1.58 s (min 0.9)<br>NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Frank chip row lands ▼ Played down 12.233, Ducked the question 12.833, ● Straight 25.767 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (27.433-28.200 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-28.04) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 27.640, cut 28.040, end card 53.410; the page timeline (57.890 s) stands in for the file length; narration takes sit at their spec times
- take vo-v2/01.wav placed at 28.040 (stills: at the spec time, not measured): words 28.070-30.910
- take vo-v2/02.wav placed at 31.400 (stills: at the spec time, not measured): words 31.440-35.390
- take vo-v2/03.wav placed at 36.820 (stills: at the spec time, not measured): words 36.840-41.770
- take vo-v2/04.wav placed at 42.270 (stills: at the spec time, not measured): words 42.290-44.810
- take vo-v2/05.wav placed at 46.190 (stills: at the spec time, not measured): words 46.200-52.330
- take vo-v2/06.wav placed at 53.510 (stills: at the spec time, not measured): words 53.510-56.310
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 25.3 s
- item 17: 1.2 s
- item 13: 0.4 s
- item 14: 0.4 s
- item 48: 0.0 s
- item 5: 0.0 s
- item 11: 0.0 s
- item 9: 0.0 s
- item 7: 0.0 s
- item 25: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
