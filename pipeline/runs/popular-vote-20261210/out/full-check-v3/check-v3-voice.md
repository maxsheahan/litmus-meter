# short-check: v3-voice.mp4

- video: /root/run/out/v3-voice.mp4
- video_md5: 7e903ed188bf0b7fe3ffc290e1894904
- spec: /root/run/out/spec-c-v1.json
- spec_md5: dd947e3f498b3da84481343cdbff3b2c

Checked 2026-12-10 21:57:02; spec spec-c-v1.json; template template-meter66.html; runtime 44 s, 0 whisper runs (66 cache hits). Overall: **FAIL** (3 items FAIL, 7 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-98.867)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000, 29.667, 62.267, 82.433)<br>footage frames 0-2953 each match source tape.mp4 frame n-0+0 (no slip over 1.0 luma)<br>click scan at 5 edit points: 0.00 0.11x, 29.67 0.01x, 62.27 0.01x, 82.43 0.07x, 98.87 0.00x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 7 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'not' 7.580 (w 7.670); 'question' 8.740 (w 8.740); 'my' 22.310 (w 22.500); 'involvement' 22.820 (w 22.800); 'president' 47.230 (w 47.270); 'joe' 75.970 (w 76.010); 'won' 76.980 (w 76.970); 0 whisper runs |
| 5 | Nothing lands before its words | PASS | u 'not going to answer the question' first visible 7.633 vs 'not going to answer the question' (its own words) onset 7.580 (whisper 7.670, RMS 7.58): after by 0.05 s<br>chip 'Ducked the question' first visible 11.767 vs 'not going to answer the question' (the dodge it names (first underlined words of the answer)) onset 7.580 (whisper 7.670, RMS 7.58): after by 4.19 s<br>u 'My only involvement' first visible 22.533 vs 'My only involvement' (its own words) onset 22.310 (whisper 22.500, RMS 22.31): after by 0.22 s<br>u 'the president' first visible 47.267 vs 'the president' (its own words) onset 47.230 measured on 'president', allowing 0.2 s for untimed 'the' (whisper 47.270, RMS 47.23): after by 0.04 s<br>chip 'Answered the question' lands 68.900: names no words in the spec, so it has no words to land after (by design; the audit judges its moment)<br>u 'Joe Biden won' first visible 76.000 vs 'Joe Biden won' (its own words) onset 75.970 (whisper 76.010, RMS 75.97): after by 0.03 s<br>chip 'Answered the question' lands 92.767: names no words in the spec, so it has no words to land after (by design; the audit judges its moment) |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'not going to answer the question' 7.633 -> complete 9.200; words 7.580 -> last word 8.740<br>underline 'My only involvement' 22.533 -> complete 23.200; words 22.310 -> last word 22.820<br>underline 'the president' 47.267 -> complete 48.500; words 47.230 -> last word 47.230<br>underline 'Joe Biden won' 76.000 -> complete 77.267; words 75.970 -> last word 76.980<br>underlined 19 of 217 answer words = 9% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | no call badge in this cut |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Chamberlain: needle within 68.4 deg of center before his first marked words at 57.757 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | LOSAPIO peak box within 1 segment of the top lit segment in 62% of 400 frames (min 60%)<br>CHAMBERLAIN peak box within 1 segment of the top lit segment in 95% of 247 frames (min 60%)<br>PRIEBE peak box within 1 segment of the top lit segment in 96% of 431 frames (min 60%)<br>KIRK peak box within 1 segment of the top lit segment in 92% of 309 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Michael LoSapio': '1.5', 'Michael Chamberlain': '1.3', 'Mark Priebe': '1.0', 'Dennis Kirk': '1.0'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 204 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 204 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Dennis Kirk' 5 px tall (24 px at 1080) at 86.50; 'Dennis Kirk' 5 px tall (24 px at 1080) at 87.00; 'Dennis Kirk' 5 px tall (24 px at 1080) at 87.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.1 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | **FAIL** | chip 'Ducked the question' readable (opacity >= 0.5) 0.40 s from 11.767; 3 words need 0.86 s |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 2473-2474 (82.433-82.467 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.036 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 98.90-101.67: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, chip 'Answered the question', at full opacity from 92.867: 5.60 s before the fade starts at 98.467 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~239 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (98.467 to 98.867), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 21:50 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | LoSapio chip row lands Ducked the question 11.767<br>Priebe chip row lands Answered the question 68.900<br>Kirk chip row lands Answered the question 92.767 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (98.267-99.033 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-98.87) |
| 45 |  | PASS | every caption sits under its own speaker's name line (unnamed speakers such as 'Reporter' not judged) |
| 48 |  | PASS | name lines carry no web address and no initials outside the known list |

## Not covered here (the judgment audit runs these)

- 2: questions on screen vs tape (wording judgment)
- 3: N/A for a kind C compilation (no pair)
- 12: N/A for a kind C compilation (no narrator)
- 15: card shows only what the Short shows (judgment + rulings)
- 16: style lines plain and not disprovable (judgment)
- 21: thumbnail claims (judgment)
- 24: graphics self-explanatory (judgment)
- 27: captions clean verbatim (needs the source captions)
- 32: every factual claim sourced (judgment)
- 36: not machine-checkable here
- 37: not machine-checkable here
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- video 1080x1920 30.00 fps 101.667 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 98.467, cut 98.867, end card 98.467; page timeline 101.667 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.6, 0.8, 0.8, 0.6, 1.2, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 7 words in 1.6 s, 4 parallel
- item 1: 33.2 s
- item 20: 5.0 s
- item 17: 3.5 s
- item 5: 2.1 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 28: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
