# short-check: final.mp4

- video: /tmp/claude-0/s/359477686497/scratchpad/w/carter-funding/v2/final.mp4
- video_md5: 6856047ee700be244d471ffd2be6a135
- spec: /tmp/claude-0/s/359477686497/scratchpad/w/carter-funding/v2/spec-check.json
- spec_md5: 05875ccd36abeb3b4a268aac22c6e9f0

Checked 2026-12-10 00:51:53; spec spec-check.json; template template-meter65.html; runtime 65 s, 0 whisper runs (26 cache hits). Overall: **FAIL** (1 item FAIL, 5 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-67.400)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-2009 each match source clip.mp4 frame n-75+12 (no slip over 1.0 luma)<br>click scan at 14 edit points: 2.50 0.08x, 67.40 0.10x, 67.41 0.10x, 70.73 0.12x, 70.83 0.70x, 74.27 0.36x, 75.41 0.26x, 78.07 0.03x, 78.17 0.11x, 82.65 0.12x, 82.75 0.12x, 88.99 0.03x, 91.11 1.41x, 93.95 0.05x<br>NOT-MEASURED: speech at the audio edit 67.400: the speech stem does not match the mix here (r 0.30)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 3 word onsets on the video's audio (RMS on the speech stem) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'part' 38.390 (w 38.390); 'well' 36.000 (w 36.010); 'and' 36.330 (w 36.330); 0 whisper runs |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 38.667 vs 'part.' (the claim's last word) onset 38.390 (whisper 38.390, RMS None): after by 0.28 s<br>chip 'Ducked the question' first visible 39.267 vs 'Well, and' (the answer's start) onset 36.000 (whisper 36.010, RMS 36.0): after by 3.27 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 203 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 38.667-67.400 with Troy Carter; his clip ends 67.400 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Carter 36.00-67.40: needle swings 7.6 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 67.07: still over the last 0.8 s (largest move 0.00 deg, rests at 0.0)<br>largest needle step inside a clip 9.2 deg at 49.767 (max 20) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | CARTER peak box within 1 segment of the top lit segment in 100% of 930 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Troy Carter: live HEAT 1.1, card heat 1.1 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'six' (int) at 70.83; on screen then: 0, 6<br>spoken 'six' (int) at 80.60; on screen then: 0, 1, 5, 6<br>spoken '1.1' (dec) at 84.63; on screen then: 1.1<br>spoken 'five' (int) at 85.98; on screen then: 0, 1, 5, 6<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 67.420-70.660 on 'Line by line' (up 67.233-75.200, until below half opacity): hold after the last word 4.54 s (min 0.9)<br>take vo-v1/02.wav words 70.830-74.270 on 'Line by line' (up 67.233-75.200, until below half opacity): hold after the last word 0.93 s (min 0.9)<br>take vo-v1/03.wav words 75.410-77.960 on 'How he spoke' (up 75.400-91.100, until below half opacity): hold after the last word 13.14 s (min 0.9)<br>take vo-v1/04.wav words 78.190-82.570 on 'How he spoke' (up 75.400-91.100, until below half opacity): hold after the last word 8.53 s (min 0.9)<br>take vo-v1/05.wav words 82.760-88.910 on 'How he spoke' (up 75.400-91.100, until below half opacity): hold after the last word 2.19 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 186 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 186 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '5 hyperbolic' 4 px tall (26 px at 1080) at 75.50; '6 straight' 5 px tall (24 px at 1080) at 67.50; '6 straight' 5 px tall (24 px at 1080) at 68.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1326: 15% of y 344-1500 blank for 8.0 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 15.7 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | PASS | integrated -14.6 LUFS (range -15.5 to -13.5), LRA 3.9 LU<br>true peak -2.4 dBTP (limit -2.0)<br>after the last word (93.870) the mix is audible (>= -45 dBFS, 50 ms RMS) until 95.370: 0.10 s quiet before the end (max 0.5)<br>question O'Donnell 2.57-36.00: speech -17.0 LUFS, bed -37.1 LUFS, 20.1 LU under (range 17-22; stem r 0.99)<br>answer Carter 36.00-67.00: speech -17.2 LUFS, bed -37.2 LUFS, 20.0 LU under (range 17-22; stem r 0.99) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | PASS | package number 1.1 is on screen |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **FAIL** | footage frame repeated 3 time(s): output frames 306-309 (10.200-10.300 s), frame-to-frame diff under 0.03<br>footage frame repeated 3 time(s): output frames 321-324 (10.700-10.800 s), frame-to-frame diff under 0.03<br>footage frame repeated 3 time(s): output frames 382-385 (12.733-12.833 s), frame-to-frame diff under 0.03<br>footage frame repeated 1 time(s): output frames 455-456 (15.167-15.200 s), frame-to-frame diff under 0.03<br>footage frame repeated 3 time(s): output frames 457-460 (15.233-15.333 s), frame-to-frame diff under 0.03<br>footage frame repeated 1 time(s): output frames 532-533 (17.733-17.767 s), frame-to-frame diff under 0.03<br>footage frame repeated 1 time(s): output frames 534-535 (17.800-17.833 s), frame-to-frame diff under 0.03 |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names final.mp4<br>left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 67.23-75.20: no speech stem that matches the mix here (needs --stems)<br>page window 'How he spoke' 75.40-91.10: no speech here; bed -17.9 LUFS (audible at -40 or louder; the ending fade is item 36)<br>page window 'end card' 91.10-95.47: no speech here; bed -19.4 LUFS (audible at -40 or louder; the ending fade is item 36) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, chip 'Ducked the question', at full opacity from 39.400: 27.60 s before the fade starts at 67.000 (min 1.2)<br>no dark or empty box: footage box luma goes from ~104 to paper ~220 without dipping 30 under either<br>fade together: worst at 67.033 footage 0.92 (measured from the video) vs overlays 0.92, dashboard 0.92 (max gap 0.20); per frame t/footage/overlays/dashboard: 67.000 1.00/1.00/1.00, 67.033 0.92/0.92/0.92, 67.133 0.67/0.67/0.67, 67.167 0.59/0.58/0.58, 67.200 0.49/0.50/0.50, 67.233 0.42/0.42/0.42, 67.267 0.33/0.33/0.33, 67.300 0.25/0.25/0.25, 67.333 0.17/0.17/0.17, 67.367 0.09/0.08/0.08 |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-09 21:56<br>spec: 0 clock stamps, none later than its write time 2026-12-10 00:50 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 91.120-93.870 on 'end card' (up 91.100-95.467, file end): hold after the last word 1.60 s (min 0.9)<br>after the last word (93.870) the mix is audible (>= -45 dBFS, 50 ms RMS) until 95.370: 0.10 s quiet before the end (max 0.5)<br>music over the end hold: median -21.4 dBFS; final fade 0.40 s (95.070 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 67.42-70.66: no speech stem that matches the mix here (needs --stems)<br>under the voice, take 02.wav 70.83-74.27: no speech here; bed -20.3 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 03.wav 75.41-77.96: no speech here; bed -17.1 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 04.wav 78.19-82.57: no speech here; bed -16.8 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 05.wav 82.76-88.91: no speech here; bed -17.9 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 06.wav 91.12-93.87: no speech here; bed -18.1 LUFS (audible at -40 or louder; the ending fade is item 36)<br>gap 74.32-75.36 between takes: bed -26.6 LUFS, -6.3 LU above the bed under take 02.wav (max 8)<br>gap 88.96-91.07 between takes: bed -20.3 LUFS, -2.4 LU above the bed under take 05.wav (max 8) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Carter chip row lands ● Straight 38.667, Ducked the question 39.267 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (66.800-67.567 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-67.40) |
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

- video 1080x1920 30.00 fps 95.467 s; template template-meter65.html; opening 2.500 s = 75 frames; footage fade starts 67.000, cut 67.400, end card 91.000; page timeline 95.433 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.6, 0.8, 1.3, 1.3, 0.4, 0.3 (max 12)
- stems /tmp/claude-0/s/359477686497/scratchpad/w/carter-funding/v2/stems: speech.wav + bed.wav; speech stem sits 239 samples behind the mix, gain 0.994, r 0.994 over the footage
- take vo-v1/01.wav placed at 67.410 (spec 67.400, envelope r 0.95): words 67.420-70.660
- take vo-v1/02.wav placed at 70.830 (spec 70.820, envelope r 0.99): words 70.830-74.270
- take vo-v1/03.wav placed at 75.410 (spec 75.400, envelope r 0.99): words 75.410-77.960
- take vo-v1/04.wav placed at 78.170 (spec 78.160, envelope r 0.97): words 78.190-82.570
- take vo-v1/05.wav placed at 82.750 (spec 82.740, envelope r 0.99): words 82.760-88.910
- take vo-v1/06.wav placed at 91.110 (spec 91.100, envelope r 0.94): words 91.120-93.870
- bed.wav cross-check under take vo-v1/01.wav: bed.wav -39.0 LUFS vs mix-minus-speech -21.2 LUFS (a gap over ~1.5 LU means the stems are another version's)
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 3 words in 0.8 s, 4 parallel
- item 1: 51.1 s
- item 20: 7.5 s
- item 17: 3.4 s
- item 5: 1.4 s
- item 14: 0.5 s
- item 13: 0.4 s
- item 31: 0.3 s
- item 37: 0.3 s
- item 33: 0.1 s
- item 9: 0.0 s
- item 48: 0.0 s
- item 36: 0.0 s
