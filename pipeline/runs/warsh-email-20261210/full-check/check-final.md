# short-check: final.mp4

- video: /root/run/final.mp4
- video_md5: 974a245ce3559de75a36b6403b1bef69
- spec: /root/run/spec-check.json
- spec_md5: 8dd3cc086873e81c125a2f52e1c71ca0

Checked 2026-12-10 12:25:17; spec spec-check.json; template template-meter65.html; runtime 55 s, 0 whisper runs (38 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 5 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-91.200)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-2723 each match source clip.mp4 frame n-75+30 (no slip over 1.0 luma)<br>click scan at 14 edit points: 2.50 0.12x, 91.20 0.05x, 91.21 0.08x, 95.97 0.05x, 96.21 0.28x, 100.55 0.05x, 101.61 0.23x, 106.89 0.30x, 107.11 0.11x, 109.87 0.07x, 111.01 0.23x, 118.05 0.29x, 119.11 0.49x, 122.03 0.11x<br>NOT-MEASURED: speech at the audio edit 91.200: the speech stem does not match the mix here (r 0.50)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 3 word onsets on the video's audio (RMS on the speech stem) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'emails' 31.900 (w 31.900); 'my' 34.940 (w 34.940); 'judgment' 35.030 (w 35.100); 0 whisper runs |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 33.867 vs 'emails.' (the claim's last word) onset 31.900 (whisper 31.900, RMS None): after by 1.97 s<br>chip 'Ducked the question' first visible 43.533 vs 'My judgment' (the answer's start) onset 34.940 (whisper 34.940, RMS None): after by 8.59 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 234 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 33.867-91.200 with Kevin Warsh; his clip ends 91.200 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Warsh 26.92-91.20: needle swings 44.7 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 90.87: still over the last 0.8 s (largest move 0.14 deg, rests at -57.0)<br>largest needle step inside a clip 9.3 deg at 67.567 (max 20) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | WARSH peak box within 1 segment of the top lit segment in 100% of 1916 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Kevin Warsh: live HEAT 1.3, card heat 1.3 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'eleven' (int) at 96.23; on screen then: 4, 7, 11<br>spoken 'seven' (int) at 97.80; on screen then: 4, 7, 11<br>spoken 'four' (int) at 107.22; on screen then: 3, 4, 11<br>spoken '1.3' (dec) at 113.19; on screen then: 1.3<br>spoken '5' (int) at 114.45; on screen then: 0, 1, 4, 5, 6, 7, 11<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 91.240-95.890 on 'Line by line' (up 91.033-101.400, until below half opacity): hold after the last word 5.51 s (min 0.9)<br>take vo-v1/02.wav words 96.230-100.450 on 'Line by line' (up 91.033-101.400, until below half opacity): hold after the last word 0.95 s (min 0.9)<br>take vo-v1/03.wav words 101.630-106.520 on 'What he used' (up 101.600-110.800, until below half opacity): hold after the last word 4.28 s (min 0.9)<br>take vo-v1/04.wav words 107.160-109.800 on 'What he used' (up 101.600-110.800, until below half opacity): hold after the last word 1.00 s (min 0.9)<br>take vo-v1/05.wav words 111.010-118.050 on 'How he spoke' (up 111.000-119.100, until below half opacity): hold after the last word 1.05 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 243 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 243 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '3 made it smaller' 5 px tall (24 px at 1080) at 102.00; '3 made it smaller' 5 px tall (24 px at 1080) at 102.50; '3 made it smaller' 5 px tall (24 px at 1080) at 103.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1416: 7% of y 344-1500 blank for 10.4 s (max 40%)<br>page 'What he used' text ends y 1120: 33% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 8.1 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | PASS | integrated -14.8 LUFS (range -15.5 to -13.5), LRA 4.2 LU<br>true peak -2.1 dBTP (limit -2.0)<br>after the last word (121.930) the mix is audible (>= -45 dBFS, 50 ms RMS) until 123.430: 0.07 s quiet before the end (max 0.5)<br>question Rugaber 2.50-26.92: speech -18.5 LUFS, bed -37.1 LUFS, 18.7 LU under (range 17-22; stem r 0.99)<br>answer Warsh 26.92-90.80: speech -16.8 LUFS, bed -35.4 LUFS, 18.6 LU under (range 17-22; stem r 0.99) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | PASS | package number 1.3 is on screen |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 1115-1116 (37.167-37.200 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.051 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names final.mp4<br>left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 91.03-101.40: no speech stem that matches the mix here (needs --stems)<br>page window 'What he used' 101.60-110.80: no speech here; bed -17.1 LUFS (audible at -40 or louder; the ending fade is item 36)<br>page window 'How he spoke' 111.00-119.10: no speech here; bed -19.0 LUFS (audible at -40 or louder; the ending fade is item 36)<br>page window 'end card' 119.10-123.50: no speech here; bed -19.5 LUFS (audible at -40 or louder; the ending fade is item 36) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, chip 'Ducked the question', at full opacity from 43.633: 47.17 s before the fade starts at 90.800 (min 1.2)<br>no dark or empty box: footage box luma goes from ~81 to paper ~217 without dipping 30 under either<br>fade together: worst at 90.900 footage 0.72 (measured from the video) vs overlays 0.75, dashboard 0.75 (max gap 0.20); per frame t/footage/overlays/dashboard: 90.800 1.00/1.00/1.00, 90.900 0.72/0.75/0.75, 90.933 0.67/0.67/0.67, 90.967 0.59/0.58/0.58, 91.000 0.49/0.50/0.50, 91.033 0.41/0.42/0.42, 91.067 0.33/0.33/0.33, 91.100 0.25/0.25/0.25, 91.133 0.17/0.17/0.17, 91.167 0.09/0.08/0.08 |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-10 12:23<br>spec: 0 clock stamps, none later than its write time 2026-12-10 12:23 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 119.110-121.930 on 'end card' (up 119.100-123.500, file end): hold after the last word 1.57 s (min 0.9)<br>after the last word (121.930) the mix is audible (>= -45 dBFS, 50 ms RMS) until 123.430: 0.07 s quiet before the end (max 0.5)<br>music over the end hold: median -21.3 dBFS; final fade 0.27 s (123.230 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 91.24-95.89: no speech stem that matches the mix here (needs --stems)<br>under the voice, take 02.wav 96.23-100.45: no speech here; bed -18.8 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 03.wav 101.63-106.52: no speech here; bed -16.4 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 04.wav 107.16-109.80: no speech here; bed -16.9 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 05.wav 111.01-118.05: no speech here; bed -18.6 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 06.wav 119.11-121.93: no speech here; bed -18.5 LUFS (audible at -40 or louder; the ending fade is item 36)<br>gap 100.50-101.58 between takes: bed -21.1 LUFS, -2.3 LU above the bed under take 02.wav (max 8)<br>gap 106.57-107.11 between takes: bed -23.1 LUFS, -6.7 LU above the bed under take 03.wav (max 8)<br>gap 109.85-110.96 between takes: bed -18.4 LUFS, -1.5 LU above the bed under take 04.wav (max 8)<br>gap 118.10-119.06 between takes: bed -20.6 LUFS, -2.0 LU above the bed under take 05.wav (max 8) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Warsh chip row lands ● Straight 33.867, Ducked the question 43.533 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (90.600-91.367 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-91.20) |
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

- video 1080x1920 30.00 fps 123.500 s; template template-meter65.html; opening 2.500 s = 75 frames; footage fade starts 90.800, cut 91.200, end card 119.000; page timeline 123.530 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 0.5, 1.2, 1.1, 1.0, 0.3 (max 12)
- stems stems: speech.wav + bed.wav; speech stem sits 479 samples behind the mix, gain 0.981, r 0.992 over the footage
- take vo-v1/01.wav placed at 91.210 (spec 91.200, envelope r 0.97): words 91.240-95.890
- take vo-v1/02.wav placed at 96.210 (spec 96.200, envelope r 0.96): words 96.230-100.450
- take vo-v1/03.wav placed at 101.610 (spec 101.600, envelope r 0.97): words 101.630-106.520
- take vo-v1/04.wav placed at 107.110 (spec 107.100, envelope r 0.93): words 107.160-109.800
- take vo-v1/05.wav placed at 111.010 (spec 111.000, envelope r 0.92): words 111.010-118.050
- take vo-v1/06.wav placed at 119.110 (spec 119.100, envelope r 0.98): words 119.110-121.930
- bed.wav cross-check under take vo-v1/01.wav: bed.wav -42.7 LUFS vs mix-minus-speech -20.2 LUFS (a gap over ~1.5 LU means the stems are another version's)
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 3 words in 1.5 s, 4 parallel
- item 1: 41.1 s
- item 20: 6.6 s
- item 17: 3.5 s
- item 5: 2.0 s
- item 14: 0.4 s
- item 13: 0.3 s
- item 31: 0.3 s
- item 37: 0.2 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
