# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run/spec-v1.json
- spec_md5: 858fead0e97d8818006e8d0ad0b81baf

Checked 2026-12-12 13:30:04; spec spec-v1.json; template template-meter66.html; runtime 46 s, 0 whisper runs (97 cache hits). Overall: **STILLS FAIL** (1 item FAIL, 15 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 7 word onsets on the source footage audio clip.mp4 placed on the output clock by the spec mapping (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'us' 21.945 (w 21.945); 'ridiculous' 57.630 (w 57.630); 'trump' 64.340 (w 64.320); 'syndrome' 65.370 (w 65.360); 'president' 79.830 (w 79.830); 'swim' 80.680 (w 80.680); 'just' 84.900 (w 84.900); 0 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | badge '● Straight' first visible 22.567 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 0.62 s<br>NOT-MEASURED: u 'the lawfare' lands 38.533: 'the lawfare' not heard near 38.53<br>badge '▲ Played up' first visible 44.700 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 22.76 s<br>badge '● Straight' first visible 46.100 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 24.16 s<br>NOT-MEASURED: u 'dismissed out of hand as ridiculous' lands 54.200: 'dismissed out of hand as ridiculous' not heard near 54.18<br>badge '▲ Played up' first visible 57.633 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 35.69 s<br>badge '● Straight' first visible 61.700 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 39.76 s<br>u 'Trump derangement syndrome' first visible 64.367 vs 'Trump derangement syndrome' (its own words) onset 64.340 (whisper 64.320, RMS 64.34): after by 0.03 s<br>badge '▲ Played up' first visible 70.600 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 48.65 s<br>u 'President Trump can't swim' first visible 79.833 vs 'President Trump can't swim' (its own words) onset 79.830 (whisper 79.830, RMS 79.83): after by 0.00 s<br>u 'just the way it is' first visible 84.933 vs 'just the way it is' (its own words) onset 84.900 (whisper 84.900, RMS None): after by 0.03 s<br>badge '● Straight' first visible 97.867 vs 'us.' (the claim's last word) onset 21.945 (whisper 21.945, RMS None): after by 75.92 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'Trump derangement syndrome' 64.367 -> complete 65.900; words 64.340 -> last word 65.370<br>underlined 20 of 237 answer words = 8% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 22.567-44.700 with Mike Huckabee; his clip ends 105.380<br>call '● Straight' up 46.100-57.633 with Mike Huckabee; his clip ends 105.380<br>call '● Straight' up 61.700-70.600 with Mike Huckabee; his clip ends 105.380<br>call '● Straight' up 97.867-105.367 with Mike Huckabee; his clip ends 105.380<br>call '▲ Played up' up 44.700-46.100 with Mike Huckabee; his clip ends 105.380<br>call '▲ Played up' up 57.633-61.700 with Mike Huckabee; his clip ends 105.380<br>call '▲ Played up' up 70.600-97.867 with Mike Huckabee; his clip ends 105.380 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Huckabee 17.10-105.38: needle swings 36.5 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 105.03: still over the last 0.8 s (largest move 0.00 deg, rests at 34.6)<br>needle before it hides at 105.03 rests at 34.6 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 9.3 deg at 29.467 (max 20)<br>Huckabee: needle within 0.0 deg of center before his first marked words at 21.340 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | HUCKABEE peak box within 1 segment of the top lit segment in 90% of 2637 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mike Huckabee: live HEAT 3.0, card heat 3.0 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Trump experienced the same' outside the safe box: (94,1445)-(459,1516), 105.50-114.50<br>'2.2' outside the safe box: (412,1522)-(460,1557), 105.50-114.50<br>'▲' outside the safe box: (60,1593)-(85,1625), 105.50-114.50<br>'Court cases, dismissed as ridiculous' outside the safe box: (94,1590)-(460,1660), 105.50-114.50<br>'3.1' outside the safe box: (412,1666)-(460,1701), 105.50-114.50<br>'An undistorted picture of Israel' outside the safe box: (522,1445)-(792,1516), 105.50-114.50<br>'2.0' outside the safe box: (840,1522)-(888,1557), 105.50-114.50<br>'5 made it bigger' outside the safe box: (84,1518)-(266,1547), 115.50-122.50<br>'8 plain' outside the safe box: (84,1549)-(157,1578), 115.50-122.50 |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1702: -17% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What he used' text ends y 1579: -7% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 44.700: 60.28 s before the fade starts at 104.980 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-12 13:29 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Huckabee chip row lands ● Straight 22.567, ▲ Played up 44.700, ● Straight 46.100, ▲ Played up 57.633, ● Straight 61.700, ▲ Played up 70.600, ● Straight 97.867 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (104.767-105.533 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-105.38) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 104.980, cut 105.380, end card 128.980; the page timeline (132.180 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 10 words in 1.7 s, 4 parallel
- item 1: 36.5 s
- item 17: 6.2 s
- item 5: 2.8 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 14: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 7: 0.0 s
- item 25: 0.0 s
- item 10: 0.0 s
- item 34: 0.0 s
