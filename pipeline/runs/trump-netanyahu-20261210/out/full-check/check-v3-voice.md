# short-check: v3-voice.mp4

- video: /home/user/litmus-meter/pipeline/runs/trump-netanyahu-20261210/out/v3-voice.mp4
- video_md5: 0ff7c11b28d286533ad84ae7d549222e
- spec: /home/user/litmus-meter/pipeline/runs/trump-netanyahu-20261210/out/spec-c-v1.json
- spec_md5: ad045d989d7866e3a4c4ab52f15606ef

Checked 2026-12-11 00:04:53; spec spec-c-v1.json; template template-meter66.html; runtime 41 s, 0 whisper runs (124 cache hits). Overall: **FAIL** (2 items FAIL, 4 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-68.567)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000, 45.317)<br>footage frames 0-2044 each match source tape.mp4 frame n-0+0 (no slip over 1.0 luma)<br>click scan at 3 edit points: 0.00 0.04x, 45.32 0.67x, 68.57 0.00x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 14 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'wartime' 9.150 (w 9.120); 'minister' 9.740 (w 9.750); 'phenomenal' 10.790 (w 10.830); 'job' 11.290 (w 11.290); 'might' 20.430 (w 20.490); 'now' 21.580 (w 21.580); 'it's' 24.400 (w 24.470); 'true' 24.520 (w 24.520); 'israel' 27.465 (w 27.465); 'extremely' 39.540 (w 39.585); 'victorious' 39.890 (w 39.920); 'great' 50.970 (w 51.055); 'job' 50.970 (w 50.990); 'place' 46.790 (w 46.790); 0 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | u 'wartime prime minister' first visible 9.200 vs 'wartime prime minister' (its own words) onset 9.150 (whisper 9.120, RMS 9.15): after by 0.05 s<br>u 'phenomenal job' first visible 11.033 vs 'phenomenal job' (its own words) onset 10.790 (whisper 10.830, RMS 10.79): after by 0.24 s<br>badge '▲ Played up' first visible 12.300 vs 'minister.' (the claim's last word) onset 9.740 (whisper 9.750, RMS 9.74): after by 2.56 s<br>u 'might not exist right now' first visible 20.467 vs 'might not exist right now' (its own words) onset 20.430 (whisper 20.490, RMS 20.43): after by 0.04 s<br>u 'it's true' first visible 24.500 vs 'it's true' (its own words) onset 24.400 (whisper 24.470, RMS 24.4): after by 0.10 s<br>u 'Israel right now would not exist' first visible 27.500 vs 'Israel right now would not exist' (its own words) onset 27.465 (whisper 27.465, RMS None): after by 0.04 s<br>u 'extremely victorious' first visible 39.567 vs 'extremely victorious' (its own words) onset 39.540 (whisper 39.585, RMS 39.54): after by 0.03 s<br>u 'great job' first visible 51.000 vs 'great job' (its own words) onset 50.970 (whisper 51.055, RMS 50.97): after by 0.03 s<br>badge '● Straight' first visible 52.167 vs 'place.' (the claim's last word) onset 46.790 (whisper 46.790, RMS None): after by 5.38 s<br>NOT-MEASURED: u 'excellent' lands 64.967: 'excellent' not heard near 64.95 |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'might not exist right now' 20.467 -> complete 21.700; words 20.430 -> last word 21.580<br>underline 'it's true' 24.500 -> complete 24.933; words 24.400 -> last word 24.520<br>underline 'extremely victorious' 39.567 -> complete 40.433; words 39.540 -> last word 39.890<br>underlined 23 of 178 answer words = 13% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 12.300-42.300 with Donald Trump; his clip ends 45.317<br>call '● Straight' up 52.167-65.600 with Donald Trump; his clip ends 68.567 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Trump: needle within 5.9 deg of center before his first marked words at 50.997 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 73% of 1800 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '1.6'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 143 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 143 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Donald Trump' 5 px tall (24 px at 1080) at 8.50; 'Donald Trump' 5 px tall (24 px at 1080) at 9.00; 'Donald Trump' 5 px tall (24 px at 1080) at 9.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.8 dBTP (limit -2.0) |
| 23 | Description numbers equal the video | PASS | no decimal number in the package |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 0 to 2057 (smallest step 0.000, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | PASS | package names v3-voice.mp4<br>left to the judgment audit, every tag names something in this cut: no '## Tags' section found in the package |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'end card' 68.60-71.37: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '● Straight', at full opacity from 52.333: 15.83 s before the fade starts at 68.167 (min 1.2)<br>no dark or empty box: footage box luma goes from ~240 to paper ~240 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (68.167 to 68.567), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | PASS | package: 0 clock stamps, none later than its write time 2026-12-11 00:04<br>social: 0 clock stamps, none later than its write time 2026-12-11 00:03<br>spec: 0 clock stamps, none later than its write time 2026-12-10 23:58 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ▲ Played up 12.300<br>Trump chip row lands ● Straight 52.167 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (67.967-68.733 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-68.57) |
| 45 |  | PASS | every caption sits under its own speaker's name line (unnamed speakers such as 'Reporter' not judged) |
| 48 |  | PASS | name lines carry no web address and no initials outside the known list |

## Not covered here (the judgment audit runs these)

- 2: questions on screen vs tape (wording judgment)
- 3: N/A for a kind C compilation (no pair)
- 12: N/A for a kind C compilation (no narrator)
- 15: card shows only what the Short shows (judgment + rulings)
- 16: style lines plain and not disprovable (judgment)
- 21: thumbnail claims (judgment)
- 22: not machine-checkable here
- 24: graphics self-explanatory (judgment)
- 27: captions clean verbatim (needs the source captions)
- 32: every factual claim sourced (judgment)
- 36: not machine-checkable here
- 37: not machine-checkable here
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- video 1080x1920 30.00 fps 71.367 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 68.167, cut 68.567, end card 68.167; page timeline 71.367 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.1, 1.1, 1.1, 1.1, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 16 words in 3.1 s, 4 parallel
- item 1: 30.5 s
- item 20: 4.2 s
- item 5: 3.4 s
- item 17: 2.9 s
- item 14: 0.1 s
- item 33: 0.1 s
- item 48: 0.0 s
- item 10: 0.0 s
- item 28: 0.0 s
- item 9: 0.0 s
- item 11: 0.0 s
- item 34: 0.0 s
