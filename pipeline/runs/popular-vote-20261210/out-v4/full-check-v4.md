# short-check: body.mp4

- video: /root/run/out5/body.mp4
- video_md5: f620881544111dcd35ad8b2611b6a716
- spec: /root/run/out5/spec-c-v1.json
- spec_md5: 2d612322e155f70e5ea5ba1d45e2a7ea

Checked 2026-12-10 23:40:08; spec spec-c-v1.json; template template-meter66f.html; runtime 68 s, 0 whisper runs (158 cache hits). Overall: **FAIL** (3 items FAIL, 8 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-131.967)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000, 29.667, 62.267, 82.433, 113.167)<br>footage frames 0-3946 each match source tape.mp4 frame n-0+0 (no slip over 1.0 luma)<br>click scan at 6 edit points: 0.00 0.11x, 29.67 0.01x, 62.27 0.01x, 82.43 0.00x, 113.17 0.02x, 131.97 0.00x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 14 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'not' 7.580 (w 7.670); 'question' 8.740 (w 8.740); 'my' 22.310 (w 22.460); 'involvement' 22.820 (w 22.795); 'president' 47.230 (w 47.270); 'do' 91.470 (w 91.450); 'vote' 93.270 (w 93.270); 'joe' 100.910 (w 100.880); 'certified' 101.620 (w 101.620); 'won't' 107.970 (w 108.080); 'don't' 109.420 (w 109.430); 'know' 109.530 (w 109.530); 'would' 120.440 (w 120.455); 'biden' 120.860 (w 120.880); 0 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | u 'not going to answer the question' first visible 7.633 vs 'not going to answer the question' (its own words) onset 7.580 (whisper 7.670, RMS 7.58): after by 0.05 s<br>chip 'Ducked the question' first visible 11.767 vs 'not going to answer the question' (the dodge it names (first underlined words of the answer)) onset 7.580 (whisper 7.670, RMS 7.58): after by 4.19 s<br>u 'My only involvement' first visible 22.533 vs 'My only involvement' (its own words) onset 22.310 (whisper 22.460, RMS 22.31): after by 0.22 s<br>u 'the president' first visible 47.267 vs 'the president' (its own words) onset 47.230 measured on 'president', allowing 0.2 s for untimed 'the' (whisper 47.270, RMS 47.23): after by 0.04 s<br>chip 'Answered the question' lands 68.900: names no words in the spec, so it has no words to land after (by design; the audit judges its moment)<br>NOT-MEASURED: u 'Joe Biden won' lands 76.000: 'Joe Biden won' not heard near 75.99<br>u 'do not track popular vote' first visible 91.433 vs 'do not track popular vote' (its own words) onset 91.470 (whisper 91.450, RMS 91.47): EARLY by 0.04 s<br>NOT-MEASURED: badge '▼ Played down' lands 95.300: 'are.' not heard near 95.29<br>u 'Joe Biden was certified' first visible 100.933 vs 'Joe Biden was certified' (its own words) onset 100.910 (whisper 100.880, RMS 100.91): after by 0.02 s<br>u 'won't answer it' first visible 107.967 vs 'won't answer it' (its own words) onset 107.970 (whisper 108.080, RMS 107.97): EARLY by 0.00 s<br>u 'don't know' first visible 109.433 vs 'don't know' (its own words) onset 109.420 (whisper 109.430, RMS 109.42): after by 0.01 s<br>chip 'Answered the question' lands 118.733: names no words in the spec, so it has no words to land after (by design; the audit judges its moment)<br>u 'I would say Joe Biden' first visible 120.433 vs 'I would say Joe Biden' (its own words) onset 120.440 measured on 'would', allowing 0.2 s for untimed 'i' (whisper 120.455, RMS 120.44): EARLY by 0.01 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'not going to answer the question' 7.633 -> complete 9.200; words 7.580 -> last word 8.740<br>underline 'My only involvement' 22.533 -> complete 23.200; words 22.310 -> last word 22.820<br>underline 'the president' 47.267 -> complete 48.500; words 47.230 -> last word 47.230<br>underline 'do not track popular vote' 91.433 -> complete 93.733; words 91.470 -> last word 93.270<br>underline 'Joe Biden was certified' 100.933 -> complete 102.067; words 100.910 -> last word 101.620<br>underline 'don't know' 109.433 -> complete 109.800; words 109.420 -> last word 109.530<br>underline 'I would say Joe Biden' 120.433 -> complete 121.367; words 120.440 -> last word 120.860<br>underlined 35 of 329 answer words = 11% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 95.300-96.300 with Maria D'Avanzo; his clip ends 96.353 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Chamberlain: needle within 68.4 deg of center before his first marked words at 57.757 (max 2)<br>D'Avanzo: needle within 68.4 deg of center before his first marked words at 100.923 (max 2)<br>D'Avanzo: needle within 68.4 deg of center before his first marked words at 107.943 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | LOSAPIO peak box within 1 segment of the top lit segment in 62% of 400 frames (min 60%)<br>CHAMBERLAIN peak box within 1 segment of the top lit segment in 95% of 247 frames (min 60%)<br>PRIEBE peak box within 1 segment of the top lit segment in 96% of 431 frames (min 60%)<br>D'AVANZO peak box within 1 segment of the top lit segment in 87% of 579 frames (min 60%)<br>STEINAU peak box within 1 segment of the top lit segment in 84% of 158 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Michael LoSapio': '1.5', 'Michael Chamberlain': '1.3', 'Mark Priebe': '1.0', "Maria D'Avanzo": '1.2', 'Robert Steinau': '1.2'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 270 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 270 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Answered' 5 px tall (24 px at 1080) at 110.50; 'Answered' 5 px tall (24 px at 1080) at 111.00; 'Answered' 5 px tall (24 px at 1080) at 111.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.2 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | **FAIL** | chip 'Ducked the question' readable (opacity >= 0.5) 0.40 s from 11.767; 3 words need 0.86 s |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 3303-3304 (110.100-110.133 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 132.00-134.77: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, chip 'Answered the question', at full opacity from 118.867: 12.70 s before the fade starts at 131.567 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~239 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (131.567 to 131.967), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 23:30 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | LoSapio chip row lands Ducked the question 11.767<br>Priebe chip row lands Answered the question 68.900<br>D'Avanzo chip row lands ▼ Played down 95.300<br>Steinau chip row lands Answered the question 118.733 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (131.367-132.133 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-131.97) |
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

- video 1080x1920 30.00 fps 134.767 s; template template-meter66f.html; opening 0.000 s = 0 frames; footage fade starts 131.567, cut 131.967, end card 131.567; page timeline 134.767 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.2, 0.6, 0.8, 0.7, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 17 words in 4.2 s, 4 parallel
- item 1: 50.5 s
- item 20: 7.8 s
- item 17: 5.2 s
- item 5: 4.8 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 28: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 10: 0.0 s
