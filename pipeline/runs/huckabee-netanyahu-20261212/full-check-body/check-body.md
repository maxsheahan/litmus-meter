# short-check: body.mp4

- video: /root/run/body.mp4
- video_md5: 09d0acd5b69c229995a1230cdb671240
- spec: /root/run/spec-v1.json
- spec_md5: 98ccce454038241d14bab32d5e838aae

Checked 2026-12-12 13:56:56; spec spec-v1.json; template template-meter66.html; runtime 75 s, 1 whisper runs (91 cache hits). Overall: **FAIL** (2 items FAIL, 10 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-105.300)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000)<br>footage frames 0-3146 each match source clip.mp4 frame n-0+9 (no slip over 1.0 luma)<br>click scan at 2 edit points: 0.00 0.02x, 105.30 0.02x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 8 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'us' 21.920 (w 21.920); 'dismissed' 55.490 (w 55.470); 'ridiculous' 57.515 (w 57.515); 'trump' 64.310 (w 64.310); 'syndrome' 65.370 (w 65.390); 'president' 79.830 (w 79.835); 'swim' 80.450 (w 80.460); 'just' 84.930 (w 84.910); 1 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | badge '● Straight' first visible 22.567 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 0.65 s<br>NOT-MEASURED: u 'the lawfare' lands 38.533: 'the lawfare' not heard near 38.53<br>badge '▲ Played up' first visible 44.700 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 22.78 s<br>badge '● Straight' first visible 46.100 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 24.18 s<br>u 'dismissed out of hand as ridiculous' first visible 55.500 vs 'dismissed out of hand as ridiculous' (its own words) onset 55.490 (whisper 55.470, RMS 55.49): after by 0.01 s<br>badge '▲ Played up' first visible 57.633 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 35.71 s<br>badge '● Straight' first visible 61.700 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 39.78 s<br>u 'Trump derangement syndrome' first visible 64.367 vs 'Trump derangement syndrome' (its own words) onset 64.310 (whisper 64.310, RMS None): after by 0.06 s<br>badge '▲ Played up' first visible 70.600 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 48.68 s<br>u 'President Trump can't swim' first visible 79.833 vs 'President Trump can't swim' (its own words) onset 79.830 (whisper 79.835, RMS 79.83): after by 0.00 s<br>u 'just the way it is' first visible 84.933 vs 'just the way it is' (its own words) onset 84.930 (whisper 84.910, RMS 84.93): after by 0.00 s<br>badge '● Straight' first visible 97.867 vs 'us.' (the claim's last word) onset 21.920 (whisper 21.920, RMS None): after by 75.95 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'dismissed out of hand as ridiculous' 55.500 -> complete 57.600; words 55.490 -> last word 57.515<br>underline 'Trump derangement syndrome' 64.367 -> complete 65.900; words 64.310 -> last word 65.370<br>underlined 20 of 237 answer words = 8% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 22.567-44.700 with Mike Huckabee; his clip ends 105.300<br>call '● Straight' up 46.100-57.633 with Mike Huckabee; his clip ends 105.300<br>call '● Straight' up 61.700-70.600 with Mike Huckabee; his clip ends 105.300<br>call '● Straight' up 97.867-105.300 with Mike Huckabee; his clip ends 105.300<br>call '▲ Played up' up 44.700-46.100 with Mike Huckabee; his clip ends 105.300<br>call '▲ Played up' up 57.633-61.700 with Mike Huckabee; his clip ends 105.300<br>call '▲ Played up' up 70.600-97.867 with Mike Huckabee; his clip ends 105.300 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Huckabee 17.10-105.30: needle swings 36.5 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 104.97: still over the last 0.8 s (largest move 0.00 deg, rests at 34.6)<br>needle before it hides at 104.97 rests at 34.6 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 9.3 deg at 29.467 (max 20)<br>Huckabee: needle within 0.0 deg of center before his first marked words at 21.340 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | HUCKABEE peak box within 1 segment of the top lit segment in 90% of 2634 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mike Huckabee: live HEAT 3.0, card heat 3.0 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Trump experienced the same' outside the safe box: (94,1445)-(459,1516), 105.50-114.50<br>'2.2' outside the safe box: (412,1522)-(460,1557), 105.50-114.50<br>'▲' outside the safe box: (60,1593)-(85,1625), 105.50-114.50<br>'Court cases, dismissed as ridiculous' outside the safe box: (94,1590)-(460,1660), 105.50-114.50<br>'3.1' outside the safe box: (412,1666)-(460,1701), 105.50-114.50<br>'An undistorted picture of Israel' outside the safe box: (522,1445)-(792,1516), 105.50-114.50<br>'2.0' outside the safe box: (840,1522)-(888,1557), 105.50-114.50<br>'5 made it bigger' outside the safe box: (84,1518)-(266,1547), 115.50-122.50<br>'8 plain' outside the safe box: (84,1549)-(157,1578), 115.50-122.50 |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1702: -17% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What he used' text ends y 1579: -7% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.0 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 891-892 (29.700-29.733 s), frame-to-frame diff under 0.03 (the source is near-still here: steps 0.032 under 0.2, and each output frame matches its own source frame, so the encoder flattened motion, not the edit); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 1892-1893 (63.067-63.100 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 2893-2894 (96.433-96.467 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit<br>footage frame repeated 1 time(s): output frames 3146-3147 (104.867-104.900 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 105.13-114.80: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What he used' 115.00-122.80: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How he spoke' 123.00-129.00: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 129.00-132.10: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | PASS | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 44.700: 60.20 s before the fade starts at 104.900 (min 1.2)<br>no dark or empty box: footage box luma goes from ~49 to paper ~216 without dipping 30 under either<br>fade together: worst at 104.967 footage 0.83 (measured from the video) vs overlays 0.83, dashboard 0.83 (max gap 0.20); per frame t/footage/overlays/dashboard: 104.967 0.83/0.83/0.83, 105.000 0.75/0.75/0.75, 105.033 0.67/0.67/0.67, 105.067 0.58/0.58/0.58, 105.100 0.50/0.50/0.50, 105.133 0.42/0.42/0.42, 105.167 0.33/0.33/0.33, 105.200 0.25/0.25/0.25, 105.233 0.17/0.17/0.17, 105.267 0.08/0.08/0.08 |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-12 13:48 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Huckabee chip row lands ● Straight 22.567, ▲ Played up 44.700, ● Straight 46.100, ▲ Played up 57.633, ● Straight 61.700, ▲ Played up 70.600, ● Straight 97.867 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (104.700-105.467 checked; footage opacity measured from the video where it could be, else the DOM's) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-105.30) |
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

- video 1080x1920 30.00 fps 132.100 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 104.900, cut 105.300, end card 128.900; page timeline 132.100 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.5, 1.1, 1.2, 1.2, 1.4, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 10 words in 2.3 s, 4 parallel
- item 1: 53.9 s
- item 5: 10.5 s
- item 20: 6.8 s
- item 17: 3.9 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 7: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 25: 0.0 s
