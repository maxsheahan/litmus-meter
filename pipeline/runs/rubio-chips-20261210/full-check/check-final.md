# short-check: final.mp4

- video: /root/run/final.mp4
- video_md5: 589d7666938450d881c93545236eb962
- spec: /root/run/spec-check.json
- spec_md5: 018975e1e411eefa85f33e99a4bd8cda

Checked 2026-12-10 13:38:17; spec spec-check.json; template template-meter65.html; runtime 38 s, 0 whisper runs (13 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 9 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-32.233)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-954 each match source clip.mp4 frame n-75+25 (no slip over 1.0 luma)<br>click scan at 14 edit points: 2.50 0.07x, 32.22 0.05x, 32.23 0.11x, 37.05 0.07x, 37.33 0.29x, 40.41 0.13x, 41.83 0.28x, 46.46 0.11x, 46.73 0.68x, 49.33 0.10x, 50.73 0.21x, 57.21 0.90x, 58.93 1.29x, 61.77 0.12x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 1 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'challenge' 19.350 (w 19.460); 0 whisper runs |
| 5 | Nothing lands before its words | PASS | badge '▼ Played down' first visible 19.700 vs 'challenge.' (the claim's last word) onset 19.350 (whisper 19.460, RMS 19.35): after by 0.35 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 103 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 19.700-32.200 with Marco Rubio; his clip ends 32.220 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Rubio 12.43-32.22: needle swings 34.5 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 31.87: still over the last 0.8 s (largest move 0.50 deg, rests at -90.0)<br>needle before it hides at 31.87 rests at -90.0 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>largest needle step inside a clip 11.7 deg at 18.567 (max 20) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | RUBIO peak box within 1 segment of the top lit segment in 77% of 582 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Marco Rubio: live HEAT 1.4, card heat 1.4 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'three' (int) at 37.39; on screen then: 3<br>spoken 'three' (int) at 38.89; on screen then: 3<br>spoken '1.4' (dec) at 52.53; on screen then: 1.4<br>spoken '5' (int) at 54.13; on screen then: 0, 1, 3, 5<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 32.260-36.970 on 'Line by line' (up 32.067-41.333, until below half opacity): hold after the last word 4.36 s (min 0.9)<br>take vo-v1/02.wav words 37.330-40.330 on 'Line by line' (up 32.067-41.333, until below half opacity): hold after the last word 1.00 s (min 0.9)<br>take vo-v1/03.wav words 41.850-46.360 on 'What he used' (up 41.533-50.233, until below half opacity): hold after the last word 3.87 s (min 0.9)<br>take vo-v1/04.wav words 46.730-49.240 on 'What he used' (up 41.533-50.233, until below half opacity): hold after the last word 0.99 s (min 0.9)<br>take vo-v1/05.wav words 50.730-57.210 on 'How he spoke' (up 50.433-58.933, until below half opacity): hold after the last word 1.72 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 122 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 122 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '5 hyperbolic' 3 px tall (26 px at 1080) at 50.50; '3 made it smaller' 5 px tall (24 px at 1080) at 42.00; '3 made it smaller' 5 px tall (24 px at 1080) at 42.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1123: 33% of y 344-1500 blank for 9.3 s (max 40%)<br>page 'What he used' text ends y 1058: 38% of y 344-1500 blank for 8.7 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 8.5 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | integrated -14.5 LUFS (range -15.5 to -13.5), LRA 5.2 LU<br>true peak -2.3 dBTP (limit -2.0)<br>after the last word (61.680) the mix is audible (>= -45 dBFS, 50 ms RMS) until 63.280: 0.05 s quiet before the end (max 0.5)<br>NOT-MEASURED: question Mitchell 2.50-12.43: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: answer Rubio 12.43-31.82: no speech stem that matches the mix here (needs --stems) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 303-304 (10.100-10.133 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.048 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 4 time(s): output frames 320-324 (10.667-10.800 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.048, 0.057, 0.071, 0.050 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 32.07-41.33: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What he used' 41.53-50.23: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How he spoke' 50.43-58.93: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 58.93-63.33: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▼ Played down', at full opacity from 19.833: 11.99 s before the fade starts at 31.820 (min 1.2)<br>no dark or empty box: footage box luma goes from ~69 to paper ~219 without dipping 30 under either<br>fade together: worst at 32.133 footage 0.25 (measured from the video) vs overlays 0.22, dashboard 0.22 (max gap 0.20); per frame t/footage/overlays/dashboard: 31.833 1.00/0.97/0.97, 31.900 0.83/0.80/0.80, 31.933 0.73/0.72/0.72, 31.967 0.67/0.63/0.63, 32.000 0.58/0.55/0.55, 32.033 0.50/0.47/0.47, 32.067 0.41/0.38/0.38, 32.100 0.33/0.30/0.30, 32.133 0.25/0.22/0.22, 32.167 0.17/0.13/0.13, 32.200 0.08/0.05/0.05 |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 13:36 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 58.930-61.680 on 'end card' (up 58.933-63.333, file end): hold after the last word 1.65 s (min 0.9)<br>after the last word (61.680) the mix is audible (>= -45 dBFS, 50 ms RMS) until 63.280: 0.05 s quiet before the end (max 0.5)<br>music over the end hold: median -19.8 dBFS; final fade 0.40 s (62.930 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 32.26-36.97: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 02.wav 37.33-40.33: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 03.wav 41.85-46.36: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 04.wav 46.73-49.24: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 05.wav 50.73-57.21: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 06.wav 58.93-61.68: no speech stem that matches the mix here (needs --stems) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Rubio chip row lands ▼ Played down 19.700 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (31.633-32.400 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-32.22) |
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

- video 1080x1920 30.00 fps 63.333 s; template template-meter65.html; opening 2.500 s = 75 frames; footage fade starts 31.820, cut 32.220, end card 58.820; page timeline 63.350 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.0, 1.3, 0.5, 0.6, 0.3 (max 12)
- stems stems: no speech stem + bed.wav
- take vo-v1/01.wav placed at 32.230 (spec 32.220, envelope r 0.97): words 32.260-36.970
- take vo-v1/02.wav placed at 37.330 (spec 37.320, envelope r 0.91): words 37.330-40.330
- take vo-v1/03.wav placed at 41.830 (spec 41.820, envelope r 0.96): words 41.850-46.360
- take vo-v1/04.wav placed at 46.730 (spec 46.720, envelope r 0.99): words 46.730-49.240
- take vo-v1/05.wav placed at 50.730 (spec 50.720, envelope r 0.94): words 50.730-57.210
- take vo-v1/06.wav placed at 58.930 (spec 58.920, envelope r 0.98): words 58.930-61.680
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 1 words in 0.6 s, 4 parallel
- item 1: 30.7 s
- item 20: 3.6 s
- item 17: 1.8 s
- item 5: 0.8 s
- item 14: 0.5 s
- item 13: 0.4 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 36: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
