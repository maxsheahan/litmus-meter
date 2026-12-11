# short-check: body-for-check.mp4

- video: /home/user/litmus-meter/pipeline/runs/trump-then-now-20261210/out-v5/body-for-check.mp4
- video_md5: 11f080c999793498aa4828c8e822cbb8
- spec: /home/user/litmus-meter/pipeline/runs/trump-then-now-20261210/out-v5/spec-c-v1.json
- spec_md5: 215ecedecd7574de55cc6f4dc4b6ecd8

Checked 2026-12-11 00:11:04; spec spec-c-v1.json; template template-meter67.html; runtime 1518 s, 119 whisper runs (33 cache hits). Overall: **INCOMPLETE** (0 items FAIL, 9 NOT-MEASURED; exit 3). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-55.800)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000, 28.700)<br>footage frames 0-1661 each match source tape.mp4 frame n-0+0 (no slip over 1.0 luma)<br>click scan at 3 edit points: 0.00 0.01x, 28.70 0.07x, 55.80 0.42x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio -10.0 ms from the spec mapping, picture +0 frame(s); apart by 0.30 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 13 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'for' 2.115 (w 2.115); 'ever' 2.910 (w 2.955); 'start' 8.500 (w 8.480); 'landmark' 13.620 (w 13.740); 'but' 21.100 (w 21.100); 'done' 21.680 (w 21.700); 'year' 36.560 (w 36.560); 'out' 37.890 (w 37.960); 'bad' 40.530 (w 40.540); 'guy' 40.770 (w 40.770); 'sick' 45.810 (w 45.810); 'kid' 46.090 (w 46.090); 'change' 48.020 (w 48.030); 119 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | u 'for the first time ever' first visible 2.133 vs 'for the first time ever' (its own words) onset 2.115 (whisper 2.115, RMS None): after by 0.02 s<br>badge '▲ Played up' first visible 8.800 vs 'start.' (the claim's last word) onset 8.500 (whisper 8.480, RMS 8.5): after by 0.30 s<br>u 'landmark' first visible 13.667 vs 'landmark' (its own words) onset 13.620 (whisper 13.740, RMS 13.62): after by 0.05 s<br>u 'but I got it done' first visible 21.067 vs 'but I got it done' (its own words) onset 21.100 (whisper 21.100, RMS None): EARLY by 0.03 s<br>u 'a year and be out' first visible 36.367 vs 'a year and be out' (its own words) onset 36.560 measured on 'year', allowing 0.2 s for untimed 'a' (whisper 36.560, RMS None): EARLY by 0.19 s<br>u 'bad guy' first visible 40.567 vs 'bad guy' (its own words) onset 40.530 (whisper 40.540, RMS 40.53): after by 0.04 s<br>badge '▲ Played up' first visible 41.200 vs 'out.' (the claim's last word) onset 37.890 (whisper 37.960, RMS 37.89): after by 3.31 s<br>u 'sick kid' first visible 45.733 vs 'sick kid' (its own words) onset 45.810 (whisper 45.810, RMS None): EARLY by 0.08 s<br>NOT-MEASURED: u 'not going to change' lands 47.633: 'not going to change' not heard near 47.62<br>NOT-MEASURED: u 'change' lands 50.033: 'change' not heard near 50.02<br>NOT-MEASURED: u 'the right room' lands 51.600: 'the right room' not heard near 51.57 |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'for the first time ever' 2.133 -> complete 3.300; words 2.115 -> last word 2.910<br>underline 'landmark' 13.667 -> complete 14.167; words 13.620 -> last word 13.620<br>underline 'but I got it done' 21.067 -> complete 22.233; words 21.100 -> last word 21.680<br>underline 'a year and be out' 36.367 -> complete 38.167; words 36.560 -> last word 37.890<br>underline 'bad guy' 40.567 -> complete 41.200; words 40.530 -> last word 40.770<br>underline 'sick kid' 45.733 -> complete 46.267; words 45.810 -> last word 46.090<br>underlined 28 of 134 answer words = 21% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 8.800-25.700 with Donald Trump; his clip ends 28.700<br>call '▲ Played up' up 41.200-52.800 with Donald Trump; his clip ends 55.800 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 0.00-28.70: needle swings 22.1 deg (10th to 90th percentile, min 4) while he talks<br>Trump 28.70-55.80: needle swings 55.9 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 25.70: still over the last 0.8 s (largest move 0.00 deg, rests at 68.4)<br>needle before it hides at 25.70 rests at 68.4 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 52.80: still over the last 0.8 s (largest move 0.07 deg, rests at 59.8)<br>needle before it hides at 52.80 rests at 59.8 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 12.1 deg at 13.667 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 2.120 (max 2)<br>Trump: needle within 0.0 deg of center before his first marked words at 36.350 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 66% of 1662 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '2.8'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 118 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 118 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Dec. 2026' 5 px tall (24 px at 1080) at 29.00; 'Dec. 2026' 5 px tall (24 px at 1080) at 29.50; 'Dec. 2026' 5 px tall (24 px at 1080) at 30.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | integrated -14.2 LUFS (range -15.5 to -13.5), LRA 5.9 LU<br>true peak -2.1 dBTP (limit -2.0)<br>NOT-MEASURED: answer Trump 0.00-28.70: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: answer Trump 28.70-55.40: no speech stem that matches the mix here (needs --stems) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 0 to 1674 (smallest step 0.000, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 55.83-58.60: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 41.333: 14.07 s before the fade starts at 55.400 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~239 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (55.400 to 55.800), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 23:33 |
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

- video 1080x1920 30.00 fps 58.600 s; template template-meter67.html; opening 0.000 s = 0 frames; footage fade starts 55.400, cut 55.800, end card 55.400; page timeline 58.600 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.7, 1.1, 1.0, 0.9, 1.0, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 17 words in 1473.7 s, 4 parallel
- item 5: 1474.1 s
- item 1: 37.0 s
- item 20: 5.0 s
- item 17: 2.2 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 14: 0.0 s
- item 10: 0.0 s
- item 28: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
