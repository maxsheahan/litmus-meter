# short-check: v2-voice.mp4

- video: /home/user/run-mj/out/v2-voice.mp4
- video_md5: e7caecd9b5457beec543ad977f4ba3ac
- spec: /home/user/run-mj/out/spec-c-v2.json
- spec_md5: 744dfc60f32fa71cb2e1b72a9353e747

Checked 2026-12-11 00:07:07; spec spec-c-v2.json; template template-meter66.html; runtime 1988 s, 119 whisper runs (74 cache hits). Overall: **FAIL** (6 items FAIL, 6 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **FAIL** | picture flash: output frames 106-106 (3.533-3.567, 1 frames) cut away and straight back (steps 14.7, 14.7; before vs after 0.7), inside a clip: it is in the source footage. Move the clip's in/out off it, or cut around it<br>picture flash: output frames 107-110 (3.567-3.700, 4 frames) cut away and straight back (steps 14.7, 13.6; before vs after 2.6), inside a clip: it is in the source footage. Move the clip's in/out off it, or cut around it<br>picture flash: output frames 111-111 (3.700-3.733, 1 frames) cut away and straight back (steps 13.6, 13.7; before vs after 0.9), inside a clip: it is in the source footage. Move the clip's in/out off it, or cut around it |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 24 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'animal' 0.830 (w 0.830); 'okay' 1.360 (w 1.415); '100' 3.780 (w 3.780); 'old' 3.890 (w 3.890); 'bigger' 7.560 (w 7.590); 'price' 7.860 (w 7.860); 'pipe' 14.330 (w 14.310); 'dream' 14.630 (w 14.610); 'cases' 15.580 (w 15.660); 'deserves' 20.690 (w 20.675); 'sentence' 21.090 (w 21.090); 'acceptable' 35.440 (w 35.440); 'adult' 56.260 (w 56.270); 'court' 56.440 (w 56.440); 'look' 68.210 (w 68.180); 'take' 76.360 (w 76.360); 'have' 88.730 (w 88.875); 'jail' 90.070 (w 90.070); 'childish' 95.570 (w 95.560); 'things' 96.060 (w 96.200); 'study' 100.380 (w 100.380); 'discovered' 101.410 (w 101.510); 'no' 113.510 (w 113.500); 'benefit' 113.770 (w 113.930); 119 whisper runs |
| 5 | Nothing lands before its words | **FAIL** | u 'a pipe dream' first visible 13.900 vs 'a pipe dream' (its own words) onset 14.330 measured on 'pipe', allowing 0.2 s for untimed 'a' (whisper 14.310, RMS 14.33): EARLY by 0.43 s<br>u 'adult court' first visible 55.500 vs 'adult court' (its own words) onset 56.260 (whisper 56.270, RMS 56.26): EARLY by 0.76 s<br>u 'take a look at our family court laws' first visible 76.200 vs 'take a look at our family court laws' (its own words) onset 76.360 (whisper 76.360, RMS None): EARLY by 0.16 s<br>u 'childish things' first visible 95.267 vs 'childish things' (its own words) onset 95.570 (whisper 95.560, RMS 95.57): EARLY by 0.30 s<br>u 'the study happened and it was discovered' first visible 99.733 vs 'the study happened and it was discovered' (its own words) onset 100.380 measured on 'study', allowing 0.2 s for untimed 'the' (whisper 100.380, RMS None): EARLY by 0.65 s |
| 6 | Underlines: right words, start/end on them, share | **FAIL** | underline 'no benefit' starts 113.767, 0.26 s after 'no' begins (113.510): starts mid-phrase (max 0.25 late) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 2.067-8.400 with Donald Trump; his clip ends 11.367<br>call '▲ Played up' up 16.100-21.600 with Ari Fleischer; his clip ends 24.567 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 0.00-11.37: needle swings 19.0 deg (10th to 90th percentile, min 4) while he talks<br>Fleischer 11.37-24.57: needle swings 23.9 deg (10th to 90th percentile, min 4) while he talks<br>Grasso 34.57-59.77: needle swings 7.6 deg (10th to 90th percentile, min 4) while he talks<br>Gonzalez 66.25-85.60: needle swings 6.3 deg (10th to 90th percentile, min 4) while he talks<br>Mills 85.60-120.23: needle swings 7.4 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 8.40: still over the last 0.8 s (largest move 0.00 deg, rests at 68.4)<br>needle before it hides at 8.40 rests at 68.4 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 21.60: still over the last 0.8 s (largest move 0.00 deg, rests at 68.4)<br>needle before it hides at 21.60 rests at 68.4 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 56.80: still over the last 0.8 s (largest move 0.00 deg, rests at 0.0)<br>needle before it hides at 82.60: still over the last 0.8 s (largest move 0.00 deg, rests at 0.0)<br>needle before it hides at 117.23: still over the last 0.8 s (largest move 0.00 deg, rests at 0.0)<br>largest needle step inside a clip 13.1 deg at 16.600 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 0.840 (max 2) <br>(+4 more in the JSON) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | **FAIL** | TRUMP peak box within 1 segment of the top lit segment in 39% of 342 frames (min 60%)<br>FLEISCHER peak box within 1 segment of the top lit segment in 58% of 396 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '2.7', 'Ari Fleischer': '3.1', 'George Grasso': '1.5', 'Eric Gonzalez': '1.3', 'Dante Mills': '1.8'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Fox News · Dec. 7' overlaps 'Donald Trump', 8.50-11.00<br>'Fox News · Dec. 8' overlaps 'Ari Fleischer', 22.00-24.50<br>'CNN · Dec. 9' overlaps 'George Grasso', 57.00-59.50<br>'FOX 5 New York · Dec. 7' overlaps 'Eric Gonzalez', 83.00-85.50<br>'FOX 5 New York · Dec. 3' overlaps 'Dante Mills', 117.50-120.00 |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.1 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 0-1 (0.000-0.033 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.032 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 3 time(s): output frames 1794-1797 (59.800-59.900 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.050, 0.015, 0.034 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 12 time(s): output frames 1798-1810 (59.933-60.333 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 1811-1812 (60.367-60.400 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.042 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 2 time(s): output frames 1815-1817 (60.500-60.567 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.029, 0.114 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 1819-1820 (60.633-60.667 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.062 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 2 time(s): output frames 1822-1824 (60.733-60.800 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.023, 0.043 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 3 time(s): output frames 1826-1829 (60.867-60.967 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.016, 0.028, 0.038 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 3 time(s): output frames 1830-1833 (61.000-61.100 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.015, 0.028, 0.036 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 7 time(s): output frames 1834-1841 (61.133-61.367 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 1843-1844 (61.433-61.467 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.063 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 38 time(s): output frames 1845-1883 (61.500-62.767 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 1896-1897 (63.200-63.233 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.111 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 3 time(s): output frames 1901-1904 (63.367-63.467 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.011, 0.040, 0.034 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit <br>(+47 more in the JSON) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 120.23-123.03: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, chip 'Answered the question', at full opacity from 113.867: 5.97 s before the fade starts at 119.833 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~240 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (119.833 to 120.233), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 23:26 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ▲ Played up 2.067<br>Fleischer chip row lands ▲ Played up 16.100<br>Grasso chip row lands Answered the question 34.700<br>Mills chip row lands Answered the question 113.733 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (119.633-120.400 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-120.23) |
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

- video 1080x1920 30.00 fps 123.033 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 119.833, cut 120.233, end card 119.833; page timeline 123.033 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.9, 0.6, 1.1, 1.1, 1.1, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 26 words in 1923.1 s, 4 parallel
- item 5: 1923.7 s
- item 1: 50.3 s
- item 20: 7.8 s
- item 17: 6.0 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 28: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 7: 0.0 s
- item 10: 0.0 s
