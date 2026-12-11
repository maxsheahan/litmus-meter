# short-check: final.mp4

- video: /root/run/final.mp4
- video_md5: 75cca4bf0c49b740b6f4de4210dafbd5
- spec: /root/run/spec-check.json
- spec_md5: e1d75d93b30d586b5206e64c6c1b607a

Checked 2026-12-11 12:52:09; spec spec-check.json; template template-meter66.html; runtime 129 s, 11 whisper runs (53 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 1 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | PASS | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-37.933)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-1126 each match source clip.mp4 frame n-75+15 (no slip over 1.0 luma)<br>click scan at 13 edit points: 2.50 0.08x, 37.95 0.11x, 41.76 0.02x, 42.06 0.41x, 45.83 0.03x, 47.15 0.01x, 55.39 0.16x, 55.66 0.18x, 58.55 0.05x, 59.65 0.04x, 65.97 0.91x, 67.15 0.15x, 70.00 0.03x<br>speech at the audio edit 37.950: -54.9 dBFS over +-20 ms (a word is cut above -30)<br>sync against the source: tape audio -5.0 ms from the spec mapping, picture +0 frame(s); apart by 0.15 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 9 word onsets on the video's audio (RMS on the speech stem) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'certainly' 7.930 (w 7.910); 'two' 12.560 (w 12.560); 'superior' 14.080 (w 14.100); 'his' 18.730 (w 18.820); 'strength' 19.120 (w 19.120); 'genius' 24.030 (w 24.030); 'making' 24.690 (w 24.675); 'nothing' 27.240 (w 27.290); 'important' 27.900 (w 27.900); 11 whisper runs |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 8.267 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 0.34 s<br>u 'two new chips that are superior' first visible 12.767 vs 'two new chips that are superior' (its own words) onset 12.560 (whisper 12.560, RMS None): after by 0.21 s<br>badge '▼ Played down' first visible 18.133 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 10.20 s<br>chip 'Ducked the question' first visible 18.733 vs 'two new chips that are superior' (the dodge it names (first underlined words of the answer)) onset 12.560 (whisper 12.560, RMS None): after by 6.17 s<br>u 'his strength' first visible 18.767 vs 'his strength' (its own words) onset 18.730 (whisper 18.820, RMS 18.73): after by 0.04 s<br>badge '● Straight' first visible 22.200 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 14.27 s<br>u 'genius of making' first visible 24.133 vs 'genius of making' (its own words) onset 24.030 (whisper 24.030, RMS None): after by 0.10 s<br>badge '▼ Played down' first visible 25.800 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 17.87 s<br>u 'nothing more important' first visible 27.333 vs 'nothing more important' (its own words) onset 27.240 (whisper 27.290, RMS 27.24): after by 0.09 s<br>badge '▲ Played up' first visible 34.400 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 26.47 s<br>badge '● Straight' first visible 36.200 vs 'certainly,' (the claim's last word) onset 7.930 (whisper 7.910, RMS 7.93): after by 28.27 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'two new chips that are superior' 12.767 -> complete 14.633; words 12.560 -> last word 14.080<br>underline 'his strength' 18.767 -> complete 19.700; words 18.730 -> last word 19.120<br>underline 'genius of making' 24.133 -> complete 25.167; words 24.030 -> last word 24.690<br>underline 'nothing more important' 27.333 -> complete 28.333; words 27.240 -> last word 27.900<br>underlined 14 of 106 answer words = 13% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 8.267-18.133 with Donald Trump; his clip ends 37.950<br>call '● Straight' up 22.200-25.800 with Donald Trump; his clip ends 37.950<br>call '● Straight' up 36.200-37.933 with Donald Trump; his clip ends 37.950<br>call '▼ Played down' up 18.133-22.200 with Donald Trump; his clip ends 37.950<br>call '▼ Played down' up 25.800-34.400 with Donald Trump; his clip ends 37.950<br>call '▲ Played up' up 34.400-36.200 with Donald Trump; his clip ends 37.950 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 6.84-37.95: needle swings 35.5 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 37.60: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>largest needle step inside a clip 9.3 deg at 15.633 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 7.050 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 86% of 921 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Donald Trump: live HEAT 1.8, card heat 1.8 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'eight' (int) at 42.09; on screen then: 1, 3, 4, 8<br>spoken 'three' (int) at 43.37; on screen then: 1, 3, 4, 8<br>spoken 'one' (int) at 44.79; on screen then: 1, 3, 4, 8<br>spoken 'three' (int) at 55.71; on screen then: 1, 3, 4, 8<br>spoken '1.8' (dec) at 61.50; on screen then: 1.8<br>spoken '5' (int) at 62.67; on screen then: 1, 2, 4, 5, 6, 8<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 37.960-41.680 on 'Line by line' (up 37.800-46.967, until below half opacity): hold after the last word 5.29 s (min 0.9)<br>take vo-v1/02.wav words 42.080-45.750 on 'Line by line' (up 37.800-46.967, until below half opacity): hold after the last word 1.22 s (min 0.9)<br>take vo-v1/03.wav words 47.180-54.950 on 'What he used' (up 47.133-59.467, until below half opacity): hold after the last word 4.52 s (min 0.9)<br>take vo-v1/04.wav words 55.690-58.470 on 'What he used' (up 47.133-59.467, until below half opacity): hold after the last word 1.00 s (min 0.9)<br>take vo-v1/05.wav words 59.660-65.970 on 'How he spoke' (up 59.633-67.133, until below half opacity): hold after the last word 1.16 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 139 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 139 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '1 up, 4 straight' 5 px tall (24 px at 1080) at 38.00; '1 up, 4 straight' 5 px tall (24 px at 1080) at 38.50; '1 up, 4 straight' 5 px tall (24 px at 1080) at 39.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1163: 29% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'What he used' text ends y 1205: 26% of y 344-1500 blank for 12.3 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 7.5 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | PASS | integrated -14.5 LUFS (range -15.5 to -13.5), LRA 5.6 LU<br>true peak -2.3 dBTP (limit -2.0)<br>after the last word (69.920) the mix is audible (>= -45 dBFS, 50 ms RMS) until 71.320: 0.18 s quiet before the end (max 0.5)<br>question Reporter 2.50-6.84: speech -16.5 LUFS, bed -35.7 LUFS, 19.2 LU under (range 17-22; stem r 0.99)<br>answer Trump 6.84-37.55: speech -16.6 LUFS, bed -35.5 LUFS, 18.9 LU under (range 17-22; stem r 0.99) |
| 23 | Description numbers equal the video | PASS | package number 1.8 is on screen |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 75 to 1138 (smallest step 0.436, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names final.mp4<br>left to the judgment audit, every tag names something in this cut: 11 tags; not word-for-word in the cut (captions, overlays, card, narration), for the audit to judge: Nvidia, China, House Intelligence Committee, Meet the Press NOW, NBC News |
| 31 | Bed per card page | PASS | page window 'Line by line' 37.80-46.97: speech -19.7 LUFS, bed -38.9 LUFS, 19.2 LU under (range 17-22; stem r 0.99)<br>page window 'What he used' 47.13-59.47: speech -19.6 LUFS, bed -38.2 LUFS, 18.6 LU under (range 17-22; stem r 0.99)<br>page window 'How he spoke' 59.63-67.13: speech -19.5 LUFS, bed -38.4 LUFS, 18.9 LU under (range 17-22; stem r 0.99)<br>page window 'end card' 67.13-71.50: speech -19.6 LUFS, bed -36.8 LUFS, 17.2 LU under (range 17-22; stem r 0.98) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 34.400: 3.15 s before the fade starts at 37.550 (min 1.2)<br>no dark or empty box: footage box luma goes from ~126 to paper ~217 without dipping 30 under either<br>fade together: worst at 37.600 footage 0.94 (measured from the video) vs overlays 0.88, dashboard 0.88 (max gap 0.20); per frame t/footage/overlays/dashboard: 37.567 1.00/0.96/0.96, 37.600 0.94/0.88/0.88, 37.700 0.64/0.62/0.62, 37.733 0.58/0.54/0.54, 37.767 0.50/0.46/0.46, 37.800 0.41/0.38/0.38, 37.833 0.33/0.29/0.29, 37.867 0.25/0.21/0.21, 37.900 0.17/0.12/0.12, 37.933 0.08/0.04/0.04 |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-11 12:46<br>social: 0 clock stamps, none later than its write time 2026-12-11 12:46<br>spec: 0 clock stamps, none later than its write time 2026-12-11 12:49 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 67.170-69.920 on 'end card' (up 67.133-71.500, file end): hold after the last word 1.58 s (min 0.9)<br>after the last word (69.920) the mix is audible (>= -45 dBFS, 50 ms RMS) until 71.320: 0.18 s quiet before the end (max 0.5)<br>music over the end hold: median -33.4 dBFS; final fade 0.48 s (71.020 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | PASS | under the voice, take 01.wav 37.96-41.68: speech -19.5 LUFS, bed -39.3 LUFS, 19.8 LU under (range 17-22; stem r 0.99)<br>under the voice, take 02.wav 42.08-45.75: speech -19.5 LUFS, bed -38.4 LUFS, 18.9 LU under (range 17-22; stem r 0.99)<br>under the voice, take 03.wav 47.18-54.95: speech -19.3 LUFS, bed -38.1 LUFS, 18.8 LU under (range 17-22; stem r 0.99)<br>under the voice, take 04.wav 55.69-58.47: speech -19.4 LUFS, bed -37.9 LUFS, 18.5 LU under (range 17-22; stem r 0.99)<br>under the voice, take 05.wav 59.66-65.97: speech -19.5 LUFS, bed -38.3 LUFS, 18.8 LU under (range 17-22; stem r 0.99)<br>under the voice, take 06.wav 67.17-69.92: speech -19.4 LUFS, bed -37.7 LUFS, 18.2 LU under (range 17-22; stem r 0.99)<br>gap 41.73-42.03 between takes: bed -41.3 LUFS, -2.0 LU above the bed under take 01.wav (max 8)<br>gap 45.80-47.13 between takes: bed -38.3 LUFS, 0.1 LU above the bed under take 02.wav (max 8)<br>gap 55.00-55.64 between takes: bed -38.5 LUFS, -0.4 LU above the bed under take 03.wav (max 8)<br>gap 58.52-59.61 between takes: bed -38.3 LUFS, -0.4 LU above the bed under take 04.wav (max 8)<br>gap 66.02-67.12 between takes: bed -39.9 LUFS, -1.6 LU above the bed under take 05.wav (max 8) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ● Straight 8.267, ▼ Played down 18.133, Ducked the question 18.733, ● Straight 22.200, ▼ Played down 25.800, ▲ Played up 34.400, ● Straight 36.200 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (37.367-38.100 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-37.95) |
| 45 |  | PASS | every caption sits under its own speaker's name line (unnamed speakers such as 'Reporter' not judged) |
| 48 |  | PASS | name lines carry no web address and no initials outside the known list |

## Not covered here (the judgment audit runs these)

- 2: questions on screen vs tape (wording judgment)
- 3: real parallel (judgment)
- 12: narration true to tape, sources (judgment)
- 15: card shows only what the Short shows (judgment + rulings)
- 16: style lines plain and not disprovable (judgment)
- 21: thumbnail claims (judgment)
- 22: not machine-checkable here
- 24: graphics self-explanatory (judgment)
- 27: captions clean verbatim (needs the source captions)
- 32: every factual claim sourced (judgment)
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- video 1080x1920 30.00 fps 71.500 s; template template-meter66.html; opening 2.500 s = 75 frames; footage fade starts 37.550, cut 37.950, end card 67.050; page timeline 71.500 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.6, 1.1, 1.3, 0.8, 0.6, 0.3 (max 12)
- item 1 info: 3 very short shots away from any join (source motion; not judged): 6.133, 8.433, 8.467
- stems stems: speech.wav + bed.wav; speech stem sits 240 samples behind the mix, gain 0.996, r 0.993 over the footage
- take vo-v1/01.wav placed at 37.950 (spec 37.950, envelope r 0.95): words 37.960-41.680
- take vo-v1/02.wav placed at 42.060 (spec 42.050, envelope r 0.97): words 42.080-45.750
- take vo-v1/03.wav placed at 47.150 (spec 47.150, envelope r 0.96): words 47.180-54.950
- take vo-v1/04.wav placed at 55.660 (spec 55.650, envelope r 0.96): words 55.690-58.470
- take vo-v1/05.wav placed at 59.650 (spec 59.650, envelope r 0.97): words 59.660-65.970
- take vo-v1/06.wav placed at 67.150 (spec 67.150, envelope r 0.97): words 67.170-69.920
- bed.wav cross-check under take vo-v1/01.wav: bed.wav -39.9 LUFS vs mix-minus-speech -39.3 LUFS (a gap over ~1.5 LU means the stems are another version's)
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 9 words in 84.2 s, 4 parallel
- item 5: 84.5 s
- item 1: 35.5 s
- item 20: 5.3 s
- item 17: 1.7 s
- item 14: 0.6 s
- item 13: 0.4 s
- item 31: 0.3 s
- item 37: 0.3 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 7: 0.0 s
- item 9: 0.0 s
