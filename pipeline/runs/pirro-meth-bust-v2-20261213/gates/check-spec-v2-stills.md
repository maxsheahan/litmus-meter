# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /tmp/pv2wt/pipeline/runs/pirro-meth-bust-v2-20261213/spec-v1.json
- spec_md5: 87967f9d58fde719c01e75eb05960fda

Checked 2026-12-13 16:23:01; spec spec-v1.json; template template-meter66.html; runtime 32 s, 0 whisper runs (0 cache hits). Overall: **STILLS FAIL** (1 item FAIL, 15 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | badge '● Straight' first visible 12.667 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 0.04 s<br>u 'largest precursor of methamphetamine bus' first visible 14.333 vs 'largest precursor of methamphetamine bus' (its own words) onset 14.320 (spec time, not measured): after by 0.01 s<br>badge '▲ Played up' first visible 19.200 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 6.57 s<br>u 'shattered it' first visible 20.600 vs 'shattered it' (its own words) onset 20.590 (spec time, not measured): after by 0.01 s<br>u 'doubled' first visible 21.567 vs 'doubled' (its own words) onset 21.550 (spec time, not measured): after by 0.02 s<br>badge '● Straight' first visible 32.433 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 19.80 s<br>u 'the poison into our neighborhoods' first visible 33.167 vs 'the poison into our neighborhoods' (its own words) onset 33.140 (spec time, not measured): after by 0.03 s<br>badge '▲ Played up' first visible 37.100 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 24.47 s<br>u 'with President Trump' first visible 39.300 vs 'with President Trump' (its own words) onset 39.270 (spec time, not measured): after by 0.03 s<br>u 'the ability to seize' first visible 48.933 vs 'the ability to seize' (its own words) onset 48.930 (spec time, not measured): after by 0.00 s<br>u '468,000 kilograms' first visible 53.933 vs '468,000 kilograms' (its own words) onset 53.930 (spec time, not measured): after by 0.00 s<br>badge '● Straight' first visible 62.000 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 49.37 s<br>u 'two and a half billion individual doses' first visible 64.233 vs 'two and a half billion individual doses' (its own words) onset 64.210 (spec time, not measured): after by 0.02 s<br>badge '▲ Played up' first visible 67.133 vs 'Houston,' (the claim's last word) onset 12.630 (spec time, not measured): after by 54.50 s <br>(+10 more in the JSON) |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 55 of 279 answer words = 20% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 12.667-19.200 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 32.433-37.100 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 62.000-67.133 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 73.833-80.200 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 95.867-98.567 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 19.200-32.433 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 37.100-62.000 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 67.133-73.833 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 80.200-95.867 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 98.567-102.133 with Jeanine Pirro; his clip ends 102.100 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Pirro 8.82-102.10: needle swings 20.8 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 101.77: still over the last 0.8 s (largest move 0.00 deg, rests at 65.0)<br>needle before it hides at 101.77 rests at 65.0 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 102.13: still over the last 0.8 s (largest move 0.00 deg, rests at 65.0)<br>needle before it hides at 102.13 rests at 65.0 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 9.3 deg at 89.800 (max 20)<br>Pirro: needle within 0.0 deg of center before his first marked words at 11.430 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | PIRRO peak box within 1 segment of the top lit segment in 82% of 2786 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Jeanine Pirro: live HEAT 2.9, card heat 2.9 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Poison into our neighborhoods' outside the safe box: (94,1446)-(345,1516), 102.00-111.50<br>'3.2' outside the safe box: (413,1522)-(460,1557), 102.00-111.50<br>'▲' outside the safe box: (60,1593)-(85,1625), 102.00-111.50<br>'Trump's cartel designation' outside the safe box: (94,1590)-(337,1661), 102.00-111.50<br>'2.2' outside the safe box: (413,1667)-(460,1702), 102.00-111.50<br>'The ability to seize' outside the safe box: (94,1735)-(394,1770), 102.00-111.50<br>'2.0' outside the safe box: (413,1776)-(460,1811), 102.00-111.50<br>'●' outside the safe box: (60,1882)-(75,1914), 102.00-111.50<br>'468,000 kilograms' outside the safe box: (94,1879)-(377,1914), 102.00-111.50<br>'1.4' outside the safe box: (413,1920)-(460,1955), 102.00-111.50<br>'The opportunity to stop it' outside the safe box: (522,1446)-(829,1516), 102.00-111.50<br>'1.7' outside the safe box: (841,1522)-(888,1557), 102.00-111.50<br>'Fentanyl deaths lower than ever' outside the safe box: (522,1590)-(786,1661), 102.00-111.50<br>'2.6' outside the safe box: (841,1667)-(888,1702), 102.00-111.50 <br>(+3 more in the JSON) |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1955: -39% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What she used' text ends y 1390: 9% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How she spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 19.200: 82.50 s before the fade starts at 101.700 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-13 16:08 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Pirro chip row lands ● Straight 12.667, ▲ Played up 19.200, ● Straight 32.433, ▲ Played up 37.100, ● Straight 62.000, ▲ Played up 67.133, ● Straight 73.833, ▲ Played up 80.200, ● Straight 95.867, ▲ Played up 98.567 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (101.500-102.267 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-102.10) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 101.700, cut 102.100, end card 125.700; the page timeline (128.900 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 25.7 s
- item 17: 6.0 s
- item 48: 0.1 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 45: 0.0 s
- item 14: 0.0 s
- item 11: 0.0 s
- item 7: 0.0 s
- item 25: 0.0 s
- item 10: 0.0 s
- item 43: 0.0 s
