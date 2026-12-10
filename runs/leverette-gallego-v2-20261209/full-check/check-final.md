# short-check: final.mp4

- video: /tmp/claude-0/s/359477686497/scratchpad/w/leverette-gallego/v2/final.mp4
- video_md5: 71fa6e7f3e7c6dc9ca179d6829435b30
- spec: /tmp/claude-0/s/359477686497/scratchpad/w/leverette-gallego/v2/spec-check.json
- spec_md5: 1662c765d5c4bddac87eb43f3da58d4f

Checked 2026-12-10 00:41:26; spec spec-check.json; template template-meter65.html; runtime 294 s, 2 whisper runs (73 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 6 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-126.567)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-3784 each match source clip.mp4 frame n-75+30 (no slip over 1.0 luma)<br>click scan at 14 edit points: 2.50 0.03x, 126.57 0.04x, 126.58 0.09x, 130.74 0.08x, 130.84 1.15x, 135.16 0.15x, 136.38 0.19x, 140.46 0.04x, 140.56 0.38x, 143.01 0.07x, 144.18 0.80x, 150.77 0.08x, 152.28 0.51x, 155.16 0.08x<br>NOT-MEASURED: speech at the audio edit 126.570: the speech stem does not match the mix here (r 0.61)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 2 word onsets on the video's audio (RMS on the speech stem) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'containers' 66.790 (w 66.920); 'am' 60.900 (w 60.965); 2 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | NOT-MEASURED: badge '▼ Played down' lands 30.967: 'permits.' not heard near 30.95<br>NOT-MEASURED: badge '● Straight' lands 43.033: 'well,' not heard near 43.00<br>badge '● Straight' first visible 67.467 vs 'containers.' (the claim's last word) onset 66.790 (whisper 66.920, RMS 66.79): after by 0.68 s<br>chip 'Ducked the question' first visible 68.067 vs 'I am' (the answer's start) onset 60.900 measured on 'am', allowing 0.2 s for untimed 'i' (whisper 60.965, RMS 60.9): after by 7.17 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 332 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 30.967-34.500 with Mitchell Leverette; his clip ends 34.530<br>call '● Straight' up 43.033-49.767 with Mitchell Leverette; his clip ends 49.800<br>call '● Straight' up 67.467-86.767 with Mitchell Leverette; his clip ends 86.820 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Leverette 14.07-34.53: needle swings 24.3 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 39.95-49.80: needle swings 7.5 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 60.60-86.82: needle swings 7.8 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 94.58-97.10: needle swings 7.7 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 111.43-116.50: needle swings 7.2 deg (10th to 90th percentile, min 4) while he talks<br>Leverette 123.17-126.57: needle swings 6.3 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 34.53: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 34.53 rests at -32.4 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>needle before it hides at 49.80: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 49.80 rests at -32.4 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>needle before it hides at 86.83: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 97.10: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 116.50: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4)<br>needle before it hides at 126.23: still over the last 0.8 s (largest move 0.00 deg, rests at -32.4) <br>(+1 more in the JSON) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | LEVERETTE peak box within 1 segment of the top lit segment in 100% of 2012 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mitchell Leverette: live HEAT 1.1, card heat 1.1 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken '11' (int) at 130.85; on screen then: 1, 10, 11<br>spoken 'one' (int) at 132.51; on screen then: 1, 10, 11<br>spoken '1.1' (dec) at 146.10; on screen then: 1.1<br>spoken '5' (int) at 147.60; on screen then: 0, 1, 5, 7, 11<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 126.600-130.630 on 'Line by line' (up 126.400-136.167, until below half opacity): hold after the last word 5.54 s (min 0.9)<br>take vo-v1/02.wav words 130.840-135.080 on 'Line by line' (up 126.400-136.167, until below half opacity): hold after the last word 1.09 s (min 0.9)<br>take vo-v1/03.wav words 136.400-140.330 on 'What he used' (up 136.367-144.033, until below half opacity): hold after the last word 3.70 s (min 0.9)<br>take vo-v1/04.wav words 140.560-142.910 on 'What he used' (up 136.367-144.033, until below half opacity): hold after the last word 1.12 s (min 0.9)<br>take vo-v1/05.wav words 144.200-150.690 on 'How he spoke' (up 144.233-152.267, until below half opacity): hold after the last word 1.58 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 309 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 309 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '10 plain' 1 px tall (24 px at 1080) at 144.00; '1 made it smaller' 5 px tall (24 px at 1080) at 136.50; '1 made it smaller' 5 px tall (24 px at 1080) at 137.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1346: 13% of y 344-1500 blank for 9.8 s (max 40%)<br>page 'What he used' text ends y 1089: 36% of y 344-1500 blank for 7.7 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 8.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | PASS | integrated -14.9 LUFS (range -15.5 to -13.5), LRA 5.0 LU<br>true peak -2.6 dBTP (limit -2.0)<br>after the last word (155.080) the mix is audible (>= -45 dBFS, 50 ms RMS) until 156.630: 0.10 s quiet before the end (max 0.5)<br>question Gallego 2.50-14.07: speech -16.8 LUFS, bed -37.3 LUFS, 20.5 LU under (range 17-22; stem r 0.99)<br>answer Leverette 14.07-34.53: speech -18.9 LUFS, bed -37.0 LUFS, 18.1 LU under (range 17-22; stem r 0.99)<br>question Gallego 34.53-39.95: speech -16.5 LUFS, bed -37.1 LUFS, 20.7 LU under (range 17-22; stem r 0.99)<br>answer Leverette 39.95-49.80: speech -19.7 LUFS, bed -37.4 LUFS, 17.7 LU under (range 17-22; stem r 0.99)<br>question Gallego 49.80-60.60: speech -16.8 LUFS, bed -37.7 LUFS, 20.9 LU under (range 17-22; stem r 0.99)<br>answer Leverette 60.60-86.82: speech -19.1 LUFS, bed -38.0 LUFS, 19.0 LU under (range 17-22; stem r 0.99)<br>question Gallego 86.82-94.58: speech -17.8 LUFS, bed -38.8 LUFS, 21.0 LU under (range 17-22; stem r 1.00)<br>answer Leverette 94.58-97.10: speech -18.4 LUFS, bed -37.8 LUFS, 19.4 LU under (range 17-22; stem r 0.99)<br>question Gallego 97.10-111.43: speech -17.2 LUFS, bed -38.2 LUFS, 21.0 LU under (range 17-22; stem r 1.00)<br>answer Leverette 111.43-116.50: speech -19.8 LUFS, bed -39.3 LUFS, 19.5 LU under (range 17-22; stem r 0.99)<br>question Gallego 116.50-123.17: speech -17.0 LUFS, bed -38.6 LUFS, 21.6 LU under (range 17-22; stem r 0.99) <br>(+1 more in the JSON) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | PASS | package number 1.1 is on screen |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 75 to 3797 (smallest step 0.081, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names final.mp4<br>left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 126.40-136.17: no speech stem that matches the mix here (needs --stems)<br>page window 'What he used' 136.37-144.03: no speech here; bed -15.8 LUFS (audible at -40 or louder; the ending fade is item 36)<br>page window 'How he spoke' 144.23-152.27: no speech here; bed -17.7 LUFS (audible at -40 or louder; the ending fade is item 36)<br>page window 'end card' 152.27-156.73: no speech here; bed -19.0 LUFS (audible at -40 or louder; the ending fade is item 36) |
| 33 | Footage-to-card switch | PASS | no dark or empty box: footage box luma goes from ~110 to paper ~215 without dipping 30 under either<br>fade together: worst at 126.567 footage 0.00 (measured from the video) vs overlays 0.00, dashboard 0.01 (max gap 0.20); per frame t/footage/overlays/dashboard: 126.567 0.00/0.00/0.01 |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-09 21:56<br>spec: 0 clock stamps, none later than its write time 2026-12-10 00:36 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 152.280-155.080 on 'end card' (up 152.267-156.733, file end): hold after the last word 1.65 s (min 0.9)<br>after the last word (155.080) the mix is audible (>= -45 dBFS, 50 ms RMS) until 156.630: 0.10 s quiet before the end (max 0.5)<br>music over the end hold: median -23.0 dBFS; final fade 0.25 s (156.480 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 126.60-130.63: no speech stem that matches the mix here (needs --stems)<br>under the voice, take 02.wav 130.84-135.08: no speech here; bed -17.3 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 03.wav 136.40-140.33: no speech here; bed -15.0 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 04.wav 140.56-142.91: no speech here; bed -15.7 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 05.wav 144.20-150.69: no speech here; bed -17.2 LUFS (audible at -40 or louder; the ending fade is item 36)<br>under the voice, take 06.wav 152.28-155.08: no speech here; bed -17.6 LUFS (audible at -40 or louder; the ending fade is item 36)<br>gap 135.13-136.35 between takes: bed -20.5 LUFS, -3.2 LU above the bed under take 02.wav (max 8)<br>gap 142.96-144.15 between takes: bed -18.9 LUFS, -3.2 LU above the bed under take 04.wav (max 8)<br>gap 150.74-152.23 between takes: bed -18.8 LUFS, -1.5 LU above the bed under take 05.wav (max 8) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Leverette chip row lands ▼ Played down 30.967<br>Leverette chip row lands ● Straight 43.033<br>Leverette chip row lands ● Straight 67.467, Ducked the question 68.067 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (125.967-126.733 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-126.57) |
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

- video 1080x1920 30.00 fps 156.733 s; template template-meter65.html; opening 2.500 s = 75 frames; footage fade starts 126.170, cut 126.570, end card 152.170; page timeline 156.700 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.3, 1.2, 0.7, 1.1, 0.3 (max 12)
- stems /tmp/claude-0/s/359477686497/scratchpad/w/leverette-gallego/v2/stems: speech.wav + bed.wav; speech stem sits 239 samples behind the mix, gain 0.993, r 0.991 over the footage
- take vo-v1/01.wav placed at 126.580 (spec 126.570, envelope r 0.97): words 126.600-130.630
- take vo-v1/02.wav placed at 130.840 (spec 130.830, envelope r 0.87): words 130.840-135.080
- take vo-v1/03.wav placed at 136.380 (spec 136.370, envelope r 0.98): words 136.400-140.330
- take vo-v1/04.wav placed at 140.560 (spec 140.550, envelope r 0.99): words 140.560-142.910
- take vo-v1/05.wav placed at 144.180 (spec 144.170, envelope r 0.92): words 144.200-150.690
- take vo-v1/06.wav placed at 152.280 (spec 152.270, envelope r 0.96): words 152.280-155.080
- bed.wav cross-check under take vo-v1/01.wav: bed.wav -45.2 LUFS vs mix-minus-speech -19.1 LUFS (a gap over ~1.5 LU means the stems are another version's)
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 4 words in 1.6 s, 4 parallel
- item 5: 177.8 s
- item 1: 89.7 s
- item 20: 17.8 s
- item 17: 6.3 s
- item 14: 0.7 s
- item 13: 0.4 s
- item 31: 0.3 s
- item 37: 0.3 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 7: 0.0 s
- item 9: 0.0 s
