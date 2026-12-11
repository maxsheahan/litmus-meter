# short-check: body-for-check.mp4

- video: /home/user/litmus-meter/pipeline/runs/trump-then-now-20261210/out-v4/body-for-check.mp4
- video_md5: 9ec8af491dfdb35f7fe60b7b88ad9966
- spec: /home/user/litmus-meter/pipeline/runs/trump-then-now-20261210/out-v4/spec-c-v1.json
- spec_md5: 8568a8e74ab672ca3d7b679adb3385ae

Checked 2026-12-10 23:25:28; spec spec-c-v1.json; template template-meter67.html; runtime 256 s, 22 whisper runs (141 cache hits). Overall: **FAIL** (4 items FAIL, 6 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **FAIL** | picture slips against the source tape.mp4: 106 frames match a nearby source frame better than the expected one; first at frame 8 (0.267 s, -1), frame 9 (0.300 s, -1), frame 10 (0.333 s, -1), frame 11 (0.367 s, -1), frame 12 (0.400 s, -1), frame 13 (0.433 s, -1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 13 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'for' 2.125 (w 2.125); 'ever' 3.050 (w 3.050); 'start' 8.510 (w 8.520); 'landmark' 13.640 (w 13.760); 'but' 21.070 (w 21.100); 'done' 21.690 (w 21.750); 'year' 36.350 (w 36.510); 'out' 37.930 (w 37.930); 'bad' 40.560 (w 40.530); 'guy' 40.840 (w 40.810); 'sick' 45.800 (w 45.800); 'not' 47.615 (w 47.615); 'change' 48.040 (w 48.025); 22 whisper runs |
| 5 | Nothing lands before its words | **FAIL** | u 'for the first time ever' first visible 1.300 vs 'for the first time ever' (its own words) onset 2.125 (whisper 2.125, RMS None): EARLY by 0.82 s<br>u 'landmark' first visible 13.433 vs 'landmark' (its own words) onset 13.640 (whisper 13.760, RMS 13.64): EARLY by 0.21 s<br>u 'bad guy' first visible 39.567 vs 'bad guy' (its own words) onset 40.560 (whisper 40.530, RMS 40.56): EARLY by 0.99 s<br>u 'sick, sick' first visible 44.633 vs 'sick, sick' (its own words) onset 45.800 (whisper 45.800, RMS None): EARLY by 1.17 s<br>u 'not going to change' first visible 47.233 vs 'not going to change' (its own words) onset 47.615 (whisper 47.615, RMS None): EARLY by 0.38 s |
| 6 | Underlines: right words, start/end on them, share | **FAIL** | underline 'but I got it done' starts 21.433, 0.36 s after 'but' begins (21.070): starts mid-phrase (max 0.25 late)<br>underline 'a year and be out' starts 37.000, 0.65 s after 'a' begins (36.350): starts mid-phrase (max 0.25 late)<br>underline 'bad guy' complete at 40.167, before its last word 'guy' begins (40.840)<br>underline 'sick, sick' complete at 45.467, before its last word 'sick' begins (45.800) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 8.800-25.700 with Donald Trump; his clip ends 28.700<br>call '▲ Played up' up 41.200-52.800 with Donald Trump; his clip ends 55.800 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 0.00-28.70: needle swings 22.7 deg (10th to 90th percentile, min 4) while he talks<br>Trump 28.70-55.80: needle swings 56.2 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 25.70: still over the last 0.8 s (largest move 0.00 deg, rests at 68.4)<br>needle before it hides at 25.70 rests at 68.4 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 52.80: still over the last 0.8 s (largest move 0.07 deg, rests at 59.8)<br>needle before it hides at 52.80 rests at 59.8 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 19.9 deg at 1.333 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 1.280 (max 2)<br>Trump: needle within 0.0 deg of center before his first marked words at 36.980 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 65% of 1662 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '2.8'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 118 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 118 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Dec. 2026' 5 px tall (24 px at 1080) at 29.00; 'Dec. 2026' 5 px tall (24 px at 1080) at 29.50; 'Dec. 2026' 5 px tall (24 px at 1080) at 30.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.6 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 0 to 1674 (smallest step 0.000, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 55.83-58.63: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 41.333: 14.07 s before the fade starts at 55.400 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~239 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (55.400 to 55.800), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 23:18 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ▲ Played up 8.800<br>Trump chip row lands ▲ Played up 41.200 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (55.200-55.967 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-55.80) |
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

- video 1080x1920 30.00 fps 58.633 s; template template-meter67.html; opening 0.000 s = 0 frames; footage fade starts 55.400, cut 55.800, end card 55.400; page timeline 58.600 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.7, 1.0, 1.1, 0.9, 1.0, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 17 words in 224.4 s, 4 parallel
- item 5: 224.7 s
- item 1: 25.4 s
- item 20: 3.1 s
- item 17: 2.5 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 28: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
