# short-check: final.mp4

- video: /root/run/final.mp4
- video_md5: aab5045bf5d02fe2806bef11e9c06e73
- spec: /root/run/spec-check.json
- spec_md5: 5d0d41dc63361e9c5f95ca2743b6fe56

Checked 2026-12-10 18:30:48; spec spec-check.json; template template-meter67.html; runtime 51 s, 0 whisper runs (156 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 7 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 4.400-93.100)<br>no shot of <= 2 frames within 3 frames of a join (joins 4.400)<br>footage frames 132-2780 each match source clip.mp4 frame n-132+30 (no slip over 1.0 luma)<br>click scan at 14 edit points: 4.40 0.05x, 93.10 0.05x, 93.11 0.07x, 97.87 0.05x, 98.11 0.28x, 102.45 0.05x, 103.51 0.22x, 108.79 0.36x, 109.01 0.10x, 111.77 0.08x, 112.91 0.41x, 119.95 0.30x, 121.01 0.46x, 123.93 0.11x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio -26.0 ms from the spec mapping, picture +0 frame(s); apart by 0.78 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 14 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'did' 32.670 (w 32.690); 'good' 45.860 (w 45.880); 'relationship' 46.040 (w 46.205); 'happy' 50.000 (w 50.030); 'engage' 50.780 (w 50.780); 'broader' 55.180 (w 55.220); 'ours' 55.640 (w 55.640); 'always' 56.240 (w 56.380); 'interested' 56.720 (w 56.705); 'secure' 59.350 (w 59.390); 'what' 86.650 (w 86.670); 'publicly' 88.450 (w 88.460); 'took' 89.980 (w 89.960); 'consequential' 91.830 (w 91.835); 0 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | u 'did not receive one of those emails' first visible 32.667 vs 'did not receive one of those emails' (its own words) onset 32.670 (whisper 32.690, RMS 32.67): EARLY by 0.00 s<br>NOT-MEASURED: badge '● Straight' lands 35.767: 'emails.' not heard near 35.76<br>chip 'Ducked the question' first visible 45.433 vs 'did not receive one of those emails' (the dodge it names (first underlined words of the answer)) onset 32.670 (whisper 32.690, RMS 32.67): after by 12.76 s<br>u 'a good relationship' first visible 45.700 vs 'a good relationship' (its own words) onset 45.860 measured on 'good', allowing 0.2 s for untimed 'a' (whisper 45.880, RMS 45.86): EARLY by 0.16 s<br>NOT-MEASURED: badge '▼ Played down' lands 48.600: 'emails.' not heard near 35.76<br>u 'happy to engage' first visible 50.000 vs 'happy to engage' (its own words) onset 50.000 (whisper 50.030, RMS 50.0): after by 0.00 s<br>u 'broader than ours' first visible 55.233 vs 'broader than ours' (its own words) onset 55.180 (whisper 55.220, RMS 55.18): after by 0.05 s<br>u 'always interested' first visible 56.367 vs 'always interested' (its own words) onset 56.240 (whisper 56.380, RMS 56.24): after by 0.13 s<br>NOT-MEASURED: u 'quite secure' lands 58.967: 'quite secure' not heard near 58.95<br>NOT-MEASURED: badge '● Straight' lands 75.567: 'emails.' not heard near 35.76<br>u 'what the president has said repeatedly p' first visible 86.733 vs 'what the president has said repeatedly p' (its own words) onset 86.650 (whisper 86.670, RMS 86.65): after by 0.08 s<br>NOT-MEASURED: badge '▼ Played down' lands 88.900: 'emails.' not heard near 35.76<br>u 'took it as that consequential' first visible 90.000 vs 'took it as that consequential' (its own words) onset 89.980 (whisper 89.960, RMS 89.98): after by 0.02 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'a good relationship' 45.700 -> complete 46.933; words 45.860 -> last word 46.040<br>underline 'happy to engage' 50.000 -> complete 51.533; words 50.000 -> last word 50.780<br>underline 'always interested' 56.367 -> complete 57.667; words 56.240 -> last word 56.720<br>underline 'took it as that consequential' 90.000 -> complete 92.200; words 89.980 -> last word 91.830<br>underlined 32 of 234 answer words = 14% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 35.767-48.600 with Kevin Warsh; his clip ends 93.100<br>call '● Straight' up 75.567-88.900 with Kevin Warsh; his clip ends 93.100<br>call '▼ Played down' up 48.600-75.567 with Kevin Warsh; his clip ends 93.100<br>call '▼ Played down' up 88.900-93.100 with Kevin Warsh; his clip ends 93.100 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Warsh 28.82-93.10: needle swings 45.1 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 92.77: still over the last 0.8 s (largest move 0.05 deg, rests at -57.2)<br>needle before it hides at 92.77 rests at -57.2 deg under 'Played it down': inside the down arc (it starts at -30.7 deg)<br>largest needle step inside a clip 10.3 deg at 45.800 (max 20)<br>Warsh: needle within 0.0 deg of center before his first marked words at 32.640 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | WARSH peak box within 1 segment of the top lit segment in 96% of 1916 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Kevin Warsh: live HEAT 1.3, card heat 1.3 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'eleven' (int) at 98.13; on screen then: 4, 7, 11<br>spoken 'seven' (int) at 99.70; on screen then: 4, 7, 11<br>spoken 'four' (int) at 109.12; on screen then: 3, 4, 7, 11<br>spoken '1.3' (dec) at 115.09; on screen then: 1.3<br>spoken '5' (int) at 116.35; on screen then: 0, 1, 4, 5, 6, 7, 11<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take vo-v1/01.wav words 93.140-97.790 on 'Line by line' (up 92.933-103.300, until below half opacity): hold after the last word 5.51 s (min 0.9)<br>take vo-v1/02.wav words 98.130-102.350 on 'Line by line' (up 92.933-103.300, until below half opacity): hold after the last word 0.95 s (min 0.9)<br>take vo-v1/03.wav words 103.530-108.420 on 'What he used' (up 103.500-112.700, until below half opacity): hold after the last word 4.28 s (min 0.9)<br>take vo-v1/04.wav words 109.060-111.700 on 'What he used' (up 103.500-112.700, until below half opacity): hold after the last word 1.00 s (min 0.9)<br>take vo-v1/05.wav words 112.910-119.950 on 'How he spoke' (up 112.900-121.000, until below half opacity): hold after the last word 1.05 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 243 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 243 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '3 answered narrower' 5 px tall (24 px at 1080) at 103.90; '3 answered narrower' 5 px tall (24 px at 1080) at 104.40; '3 answered narrower' 5 px tall (24 px at 1080) at 104.90. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1416: 7% of y 344-1500 blank for 10.4 s (max 40%)<br>page 'What he used' text ends y 1120: 33% of y 344-1500 blank for 9.2 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 8.1 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | integrated -14.7 LUFS (range -15.5 to -13.5), LRA 4.4 LU<br>true peak -2.1 dBTP (limit -2.0)<br>after the last word (123.830) the mix is audible (>= -45 dBFS, 50 ms RMS) until 125.330: 0.07 s quiet before the end (max 0.5)<br>NOT-MEASURED: question Rugaber 4.40-28.82: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: answer Warsh 28.82-92.70: no speech stem that matches the mix here (needs --stems) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | PASS | package number 1.3 is on screen |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 1169-1170 (38.967-39.000 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.040 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names final.mp4<br>left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 92.93-103.30: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What he used' 103.50-112.70: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How he spoke' 112.90-121.00: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 121.00-125.40: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▼ Played down', at full opacity from 48.600: 44.10 s before the fade starts at 92.700 (min 1.2)<br>no dark or empty box: footage box luma goes from ~81 to paper ~217 without dipping 30 under either<br>fade together: worst at 92.800 footage 0.73 (measured from the video) vs overlays 0.75, dashboard 0.75 (max gap 0.20); per frame t/footage/overlays/dashboard: 92.700 1.00/1.00/1.00, 92.800 0.73/0.75/0.75, 92.833 0.67/0.67/0.67, 92.867 0.59/0.58/0.58, 92.900 0.50/0.50/0.50, 92.933 0.42/0.42/0.42, 92.967 0.33/0.33/0.33, 93.000 0.25/0.25/0.25, 93.033 0.17/0.17/0.17, 93.067 0.09/0.08/0.08 |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-10 17:35<br>spec: 0 clock stamps, none later than its write time 2026-12-10 18:25 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | PASS | take vo-v1/06.wav words 121.010-123.830 on 'end card' (up 121.000-125.400, file end): hold after the last word 1.57 s (min 0.9)<br>after the last word (123.830) the mix is audible (>= -45 dBFS, 50 ms RMS) until 125.330: 0.07 s quiet before the end (max 0.5)<br>music over the end hold: median -21.3 dBFS; final fade 0.27 s (125.130 to the end; max 0.5) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: under the voice, take 01.wav 93.14-97.79: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 02.wav 98.13-102.35: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 03.wav 103.53-108.42: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 04.wav 109.06-111.70: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 05.wav 112.91-119.95: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: under the voice, take 06.wav 121.01-123.83: no speech stem that matches the mix here (needs --stems) |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Warsh chip row lands ● Straight 35.767, Ducked the question 45.433, ▼ Played down 48.600, ● Straight 75.567, ▼ Played down 88.900 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (92.500-93.267 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (4.40-93.10) |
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

- video 1080x1920 30.00 fps 125.400 s; template template-meter67.html; opening 4.400 s = 132 frames; footage fade starts 92.700, cut 93.100, end card 120.900; page timeline 125.430 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 0.5, 1.2, 1.1, 1.0, 0.3 (max 12)
- no stems given
- take vo-v1/01.wav placed at 93.110 (spec 93.100, envelope r 0.97): words 93.140-97.790
- take vo-v1/02.wav placed at 98.110 (spec 98.100, envelope r 0.96): words 98.130-102.350
- take vo-v1/03.wav placed at 103.510 (spec 103.500, envelope r 0.97): words 103.530-108.420
- take vo-v1/04.wav placed at 109.010 (spec 109.000, envelope r 0.93): words 109.060-111.700
- take vo-v1/05.wav placed at 112.910 (spec 112.900, envelope r 0.92): words 112.910-119.950
- take vo-v1/06.wav placed at 121.010 (spec 121.000, envelope r 0.98): words 121.010-123.830
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 16 words in 3.1 s, 4 parallel
- item 1: 38.5 s
- item 20: 5.1 s
- item 5: 3.5 s
- item 17: 3.2 s
- item 14: 0.4 s
- item 13: 0.3 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 34: 0.0 s
