# short-check: final.mp4

- video: /root/run2/final.mp4
- video_md5: 6ba1bf85747ebac6c36c0455d37e1efe
- spec: /root/run2/spec-check.json
- spec_md5: d36b0447b94c73fabd667ee00ebe29c6

Checked 2026-12-11 13:55:14; spec spec-check.json; template template-meter66.html; runtime 497 s, 46 whisper runs (6 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 9 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 2.500-30.533)<br>no shot of <= 2 frames within 3 frames of a join (joins 2.500)<br>footage frames 75-903 each match source clip2.mp4 frame n-75+17 (no slip over 1.0 luma)<br>click scan at 14 edit points: 2.50 0.07x, 30.54 0.12x, 30.55 0.30x, 33.51 0.24x, 33.91 0.17x, 38.03 0.04x, 39.33 0.24x, 44.38 0.02x, 44.78 0.90x, 47.40 0.06x, 48.70 0.10x, 54.92 0.06x, 56.02 0.89x, 58.90 0.14x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 5 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'engaged' 12.675 (w 12.675); 'operations' 13.750 (w 13.735); 'time' 14.550 (w 14.610); 'very' 17.850 (w 17.945); 'seasoned' 18.390 (w 18.360); 46 whisper runs |
| 5 | Nothing lands before its words | PASS | u 'engaged in combat operations' first visible 12.667 vs 'engaged in combat operations' (its own words) onset 12.675 (whisper 12.675, RMS None): EARLY by 0.01 s<br>badge '▼ Played down' first visible 14.733 vs 'time.' (the claim's last word) onset 14.550 (whisper 14.610, RMS 14.55): after by 0.18 s<br>chip 'Ducked the question' first visible 15.333 vs 'engaged in combat operations' (the dodge it names (first underlined words of the answer)) onset 12.675 (whisper 12.675, RMS None): after by 2.66 s<br>u 'very seasoned' first visible 17.833 vs 'very seasoned' (its own words) onset 17.850 (whisper 17.945, RMS 17.85): EARLY by 0.02 s<br>badge '● Straight' first visible 28.267 vs 'time.' (the claim's last word) onset 14.550 (whisper 14.610, RMS 14.55): after by 13.72 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'engaged in combat operations' 12.667 -> complete 14.333; words 12.675 -> last word 13.750<br>underline 'very seasoned' 17.833 -> complete 18.500; words 17.850 -> last word 18.390<br>underlined 6 of 54 answer words = 11% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 14.733-28.267 with Patrick Frank; his clip ends 30.540<br>call '● Straight' up 28.267-30.533 with Patrick Frank; his clip ends 30.540 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Frank 8.93-30.54: needle swings 34.1 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 30.20: still over the last 0.8 s (largest move 0.00 deg, rests at -60.0)<br>largest needle step inside a clip 12.9 deg at 12.700 (max 20)<br>Frank: needle within 0.0 deg of center before his first marked words at 12.650 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | FRANK peak box within 1 segment of the top lit segment in 97% of 637 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Patrick Frank: live HEAT 1.3, card heat 1.3 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'three' (int) at 33.97; on screen then: 1, 2, 3<br>spoken 'two' (int) at 35.45; on screen then: 1, 2, 3<br>spoken '1.3' (dec) at 50.59; on screen then: 1.3<br>spoken 'five' (int) at 52.19; on screen then: 0, 1, 2, 3, 5<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v2/01.wav words 30.580-33.420 on 'Line by line' (up 30.367-38.933, until below half opacity): hold after the last word 5.51 s (min 0.9)<br>take vo-v2/02.wav words 33.950-37.900 on 'Line by line' (up 30.367-38.933, until below half opacity): hold after the last word 1.03 s (min 0.9)<br>take vo-v2/03.wav words 39.350-44.280 on 'What he used' (up 39.133-48.300, until below half opacity): hold after the last word 4.02 s (min 0.9)<br>take vo-v2/04.wav words 44.800-47.320 on 'What he used' (up 39.133-48.300, until below half opacity): hold after the last word 0.98 s (min 0.9)<br>take vo-v2/05.wav words 48.710-54.840 on 'How he spoke' (up 48.500-56.000, until below half opacity): hold after the last word 1.16 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 116 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 116 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '1 straight' 5 px tall (24 px at 1080) at 30.50; '1 straight' 5 px tall (24 px at 1080) at 31.00; '1 straight' 5 px tall (24 px at 1080) at 31.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1081: 36% of y 344-1500 blank for 8.6 s (max 40%)<br>page 'What he used' text ends y 1089: 36% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 7.5 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | integrated -14.9 LUFS (range -15.5 to -13.5), LRA 5.0 LU<br>true peak -2.2 dBTP (limit -2.0)<br>after the last word (58.820) the mix is audible (>= -45 dBFS, 50 ms RMS) until 60.370: 0.06 s quiet before the end (max 0.5)<br>NOT-MEASURED: question Wicker 2.50-8.93: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: answer Frank 8.93-30.14: no speech stem that matches the mix here (needs --stems) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 75 to 916 (smallest step 0.031, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 30.37-38.93: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What he used' 39.13-48.30: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How he spoke' 48.50-56.00: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 56.00-60.43: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '● Straight', at full opacity from 28.267: 1.87 s before the fade starts at 30.140 (min 1.2)<br>no dark or empty box: footage box luma goes from ~76 to paper ~221 without dipping 30 under either<br>fade together: worst at 30.300 footage 0.57 (measured from the video) vs overlays 0.60, dashboard 0.60 (max gap 0.20); per frame t/footage/overlays/dashboard: 30.133 1.00/1.00/1.00, 30.233 0.74/0.77/0.77, 30.267 0.66/0.68/0.68, 30.300 0.57/0.60/0.60, 30.333 0.50/0.52/0.52, 30.367 0.41/0.43/0.43, 30.400 0.33/0.35/0.35, 30.433 0.26/0.27/0.27, 30.467 0.17/0.18/0.18, 30.500 0.08/0.10/0.10, 30.533 0.00/0.02/0.02 |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-11 13:46 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v2/06.wav words 56.020-58.820 on 'end card' (up 56.000-60.433, file end): hold after the last word 1.61 s (min 0.9)<br>after the last word (58.820) the mix is audible (>= -45 dBFS, 50 ms RMS) until 60.370: 0.06 s quiet before the end (max 0.5)<br>music over the end hold: median -21.3 dBFS; final fade 0.46 s (59.970 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 30.58-33.42: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 02.wav 33.95-37.90: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 03.wav 39.35-44.28: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 04.wav 44.80-47.32: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 05.wav 48.71-54.84: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 06.wav 56.02-58.82: no speech stem that matches the mix here (needs --stems) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Frank chip row lands ▼ Played down 14.733, Ducked the question 15.333, ● Straight 28.267 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (29.933-30.700 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (2.50-30.54) |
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

- video 1080x1920 30.00 fps 60.433 s; template template-meter66.html; opening 2.500 s = 75 frames; footage fade starts 30.140, cut 30.540, end card 55.910; page timeline 60.390 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.2, 1.3, 0.5, 0.7, 0.3 (max 12)
- no stems given
- take vo-v2/01.wav placed at 30.550 (spec 30.540, envelope r 0.96): words 30.580-33.420
- take vo-v2/02.wav placed at 33.910 (spec 33.900, envelope r 0.96): words 33.950-37.900
- take vo-v2/03.wav placed at 39.330 (spec 39.320, envelope r 0.97): words 39.350-44.280
- take vo-v2/04.wav placed at 44.780 (spec 44.770, envelope r 0.97): words 44.800-47.320
- take vo-v2/05.wav placed at 48.700 (spec 48.690, envelope r 0.96): words 48.710-54.840
- take vo-v2/06.wav placed at 56.020 (spec 56.010, envelope r 0.97): words 56.020-58.820
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 5 words in 459.2 s, 4 parallel
- item 5: 466.0 s
- item 1: 25.1 s
- item 20: 3.3 s
- item 17: 1.3 s
- item 14: 0.5 s
- item 13: 0.4 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 7: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 25: 0.0 s
