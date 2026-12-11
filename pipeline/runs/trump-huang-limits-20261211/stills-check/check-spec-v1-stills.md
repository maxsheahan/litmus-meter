# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run/spec-v1.json
- spec_md5: 8357a71849433bd24410f1baf8f24012

Checked 2026-12-11 12:46:07; spec spec-v1.json; template template-meter66.html; runtime 25 s, 0 whisper runs (66 cache hits). Overall: **STILLS PASS** (0 items FAIL, 12 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 9 word onsets on the source footage audio clip.wav placed on the output clock by the spec mapping (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'certainly' 5.420 (w 5.395); 'two' 10.090 (w 10.090); 'superior' 11.580 (w 11.585); 'his' 16.230 (w 16.340); 'strength' 16.630 (w 16.605); 'genius' 21.590 (w 21.560); 'making' 22.170 (w 22.185); 'nothing' 24.750 (w 24.760); 'important' 25.390 (w 25.390); 0 whisper runs |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 5.767 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 0.35 s<br>u 'two new chips that are superior' first visible 10.267 vs 'two new chips that are superior' (its own words) onset 10.090 (whisper 10.090, RMS None): after by 0.18 s<br>badge '▼ Played down' first visible 15.633 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 10.21 s<br>chip 'Ducked the question' first visible 16.233 vs 'two new chips that are superior' (the dodge it names (first underlined words of the answer)) onset 10.090 (whisper 10.090, RMS None): after by 6.14 s<br>u 'his strength' first visible 16.267 vs 'his strength' (its own words) onset 16.230 (whisper 16.340, RMS 16.23): after by 0.04 s<br>badge '● Straight' first visible 19.700 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 14.28 s<br>u 'genius of making' first visible 21.633 vs 'genius of making' (its own words) onset 21.590 (whisper 21.560, RMS 21.59): after by 0.04 s<br>badge '▼ Played down' first visible 23.300 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 17.88 s<br>u 'nothing more important' first visible 24.833 vs 'nothing more important' (its own words) onset 24.750 (whisper 24.760, RMS 24.75): after by 0.08 s<br>badge '▲ Played up' first visible 31.900 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 26.48 s<br>badge '● Straight' first visible 33.700 vs 'certainly,' (the claim's last word) onset 5.420 (whisper 5.395, RMS 5.42): after by 28.28 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'two new chips that are superior' 10.267 -> complete 12.133; words 10.090 -> last word 11.580<br>underline 'his strength' 16.267 -> complete 17.200; words 16.230 -> last word 16.630<br>underline 'genius of making' 21.633 -> complete 22.667; words 21.590 -> last word 22.170<br>underline 'nothing more important' 24.833 -> complete 25.833; words 24.750 -> last word 25.390<br>underlined 14 of 106 answer words = 13% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 5.767-15.633 with Donald Trump; his clip ends 35.450<br>call '● Straight' up 19.700-23.300 with Donald Trump; his clip ends 35.450<br>call '● Straight' up 33.700-35.433 with Donald Trump; his clip ends 35.450<br>call '▼ Played down' up 15.633-19.700 with Donald Trump; his clip ends 35.450<br>call '▼ Played down' up 23.300-31.900 with Donald Trump; his clip ends 35.450<br>call '▲ Played up' up 31.900-33.700 with Donald Trump; his clip ends 35.450 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 4.34-35.45: needle swings 35.5 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 35.10: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>largest needle step inside a clip 9.3 deg at 13.133 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 4.550 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 86% of 921 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Donald Trump: live HEAT 1.8, card heat 1.8 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'eight' (int) at 39.58; on screen then: 1, 3, 4, 8<br>spoken 'three' (int) at 40.86; on screen then: 1, 3, 4, 8<br>spoken 'one' (int) at 42.28; on screen then: 1, 3, 4, 8<br>spoken 'three' (int) at 53.20; on screen then: 1, 3, 4, 8<br>spoken '1.8' (dec) at 59.00; on screen then: 1.8<br>spoken '5' (int) at 60.17; on screen then: 1, 2, 4, 5, 6, 8<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 35.460-39.180 on 'Line by line' (up 35.300-44.467, until below half opacity): hold after the last word 5.29 s (min 0.9)<br>take vo-v1/02.wav words 39.570-43.240 on 'Line by line' (up 35.300-44.467, until below half opacity): hold after the last word 1.23 s (min 0.9)<br>take vo-v1/03.wav words 44.680-52.450 on 'What he used' (up 44.633-56.967, until below half opacity): hold after the last word 4.52 s (min 0.9)<br>take vo-v1/04.wav words 53.180-55.960 on 'What he used' (up 44.633-56.967, until below half opacity): hold after the last word 1.01 s (min 0.9)<br>take vo-v1/05.wav words 57.160-63.470 on 'How he spoke' (up 57.133-64.633, until below half opacity): hold after the last word 1.16 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 139 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 139 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '1 up, 4 straight' 5 px tall (24 px at 1080) at 35.50; '1 up, 4 straight' 5 px tall (24 px at 1080) at 36.00; '1 up, 4 straight' 5 px tall (24 px at 1080) at 36.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1163: 29% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'What he used' text ends y 1205: 26% of y 344-1500 blank for 12.3 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 7.5 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 31.900: 3.15 s before the fade starts at 35.050 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-11 12:45 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | take vo-v1/06.wav words 64.670-67.420 on 'end card' (up 64.633-69.000, file end): hold after the last word 1.58 s (min 0.9)<br>NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ● Straight 5.767, ▼ Played down 15.633, Ducked the question 16.233, ● Straight 19.700, ▼ Played down 23.300, ▲ Played up 31.900, ● Straight 33.700 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (34.867-35.633 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-35.45) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 35.050, cut 35.450, end card 64.550; the page timeline (69.000 s) stands in for the file length; narration takes sit at their spec times
- take vo-v1/01.wav placed at 35.450 (stills: at the spec time, not measured): words 35.460-39.180
- take vo-v1/02.wav placed at 39.550 (stills: at the spec time, not measured): words 39.570-43.240
- take vo-v1/03.wav placed at 44.650 (stills: at the spec time, not measured): words 44.680-52.450
- take vo-v1/04.wav placed at 53.150 (stills: at the spec time, not measured): words 53.180-55.960
- take vo-v1/05.wav placed at 57.150 (stills: at the spec time, not measured): words 57.160-63.470
- take vo-v1/06.wav placed at 64.650 (stills: at the spec time, not measured): words 64.670-67.420
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 9 words in 1.1 s, 4 parallel
- item 1: 21.3 s
- item 17: 1.7 s
- item 5: 1.3 s
- item 13: 0.4 s
- item 14: 0.4 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 7: 0.0 s
- item 45: 0.0 s
- item 25: 0.0 s
- item 10: 0.0 s
