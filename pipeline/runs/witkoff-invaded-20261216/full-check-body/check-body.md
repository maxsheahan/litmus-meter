# short-check: body.mp4

- video: /root/run/body.mp4
- video_md5: 41ddbc8317203b41ba3014aaa6dc14b3
- spec: /root/run/spec-v1.json
- spec_md5: 2e450852c70df5f3985ca690dfb1b93d

Checked 2026-12-16 13:56:07; spec spec-v1.json; template template-meter66.html; runtime 237 s, 19 whisper runs (20 cache hits). Overall: **FAIL** (3 items FAIL, 10 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-69.533)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000)<br>footage frames 0-2073 each match source clip.mp4 frame n-0+30 (no slip over 1.0 luma)<br>click scan at 2 edit points: 0.00 0.03x, 69.55 0.00x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 2 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'our' 36.520 (w 36.530); 'job' 36.520 (w 36.640); 19 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | NOT-MEASURED: u 'they each have views' lands 14.433: 'they each have views' not heard near 14.40<br>NOT-MEASURED: badge '● Straight' lands 15.233: 'views.' not heard near 15.20<br>NOT-MEASURED: chip 'Ducked the question' lands 15.833: 'they each have views' not heard near 14.40<br>NOT-MEASURED: badge '● Straight' lands 24.900: 'views.' not heard near 15.20<br>NOT-MEASURED: u 'they each have views' lands 25.967: 'they each have views' not heard near 14.40<br>NOT-MEASURED: badge '● Straight' lands 30.100: 'views.' not heard near 15.20<br>NOT-MEASURED: badge '● Straight' lands 34.000: 'views.' not heard near 15.20<br>NOT-MEASURED: badge '● Straight' lands 36.400: 'views.' not heard near 15.20<br>u 'Our job' first visible 36.567 vs 'Our job' (its own words) onset 36.520 (whisper 36.530, RMS 36.52): after by 0.05 s<br>NOT-MEASURED: badge '● Straight' lands 42.000: 'views.' not heard near 15.20 |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'Our job' 36.567 -> complete 37.200; words 36.520 -> last word 36.520<br>underlined 10 of 188 answer words = 5% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 15.233-16.167 with Steve Witkoff; his clip ends 49.950<br>call '● Straight' up 24.900-26.167 with Steve Witkoff; his clip ends 49.950<br>call '● Straight' up 30.100-31.800 with Steve Witkoff; his clip ends 49.950<br>call '● Straight' up 34.000-34.967 with Steve Witkoff; his clip ends 49.950<br>call '● Straight' up 36.400-37.333 with Steve Witkoff; his clip ends 49.950<br>call '● Straight' up 42.000-42.800 with Steve Witkoff; his clip ends 49.950 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Witkoff: needle within 5.4 deg of center before his first marked words at 58.750 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | WITKOFF peak box within 1 segment of the top lit segment in 85% of 1507 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Steve Witkoff: live HEAT 1.3, card heat 1.3 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 193 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 193 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '8 plain' 5 px tall (24 px at 1080) at 87.00; '8 straight' 5 px tall (24 px at 1080) at 69.50; '8 straight' 5 px tall (24 px at 1080) at 70.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | **FAIL** | question header ink ends y 338, 5 px above the footage (min 6), 0.00-69.00<br>page 'What he used' text ends y 1024: 41% of y 344-1500 blank for 7.8 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.4 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | no repeated footage frame from frame 0 to 2086 (smallest step 0.038, threshold 0.03) |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 69.40-79.07: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What he used' 79.23-87.07: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How he spoke' 87.23-93.23: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 93.23-96.35: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | no dark or empty box: footage box luma goes from ~103 to paper ~215 without dipping 30 under either<br>fade together: no chip, tag or note is up across the fade (69.150 to 69.550), so nothing has to fade with the footage; the dark-box scan above covers the switch |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-16 13:45 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Witkoff chip row lands ● Straight 15.233, Ducked the question 15.833, ● Straight 24.900, ● Straight 30.100, ● Straight 34.000, ● Straight 36.400, ● Straight 42.000 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (68.933-69.700 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-69.55) |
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
- 36: not machine-checkable here
- 37: not machine-checkable here
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- video 1080x1920 30.00 fps 96.350 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 69.150, cut 69.550, end card 93.150; page timeline 96.350 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.2, 1.2, 1.1, 0.8, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 4 words in 193.5 s, 4 parallel
- item 5: 193.8 s
- item 1: 35.8 s
- item 20: 5.0 s
- item 19: 2.4 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 10: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 25: 0.0 s
