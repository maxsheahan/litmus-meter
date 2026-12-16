# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run/spec-v1.json
- spec_md5: 9fa132a379b3b08f9622f4f9973fe06f

Checked 2026-12-16 11:22:00; spec spec-v1.json; template template-meter66.html; runtime 48 s, 0 whisper runs (0 cache hits). Overall: **STILLS FAIL** (1 item FAIL, 15 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | u 'let him do an election' first visible 18.033 vs 'let him do an election' (its own words) onset 18.010 (spec time, not measured): after by 0.02 s<br>badge '● Straight' first visible 20.433 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 0.03 s<br>chip 'Ducked the question' first visible 21.033 vs 'let him do an election' (the dodge it names (first underlined words of the answer)) onset 18.010 (spec time, not measured): after by 3.02 s<br>badge '● Straight' first visible 23.100 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 2.70 s<br>u 'numerous wars where we had elections' first visible 23.433 vs 'numerous wars where we had elections' (its own words) onset 23.400 (spec time, not measured): after by 0.03 s<br>badge '● Straight' first visible 27.067 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 6.67 s<br>u 'for forever' first visible 31.800 vs 'for forever' (its own words) onset 31.780 (spec time, not measured): after by 0.02 s<br>badge '▲ Played up' first visible 32.700 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 12.30 s<br>u 'a whole country, right? A whole country' first visible 38.300 vs 'a whole country, right? A whole country' (its own words) onset 38.270 (spec time, not measured): after by 0.03 s<br>badge '● Straight' first visible 41.833 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 21.43 s<br>u 'A lot of sea, a lot of ocean' first visible 46.067 vs 'A lot of sea, a lot of ocean' (its own words) onset 46.040 (spec time, not measured): after by 0.03 s<br>badge '● Straight' first visible 49.500 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 29.10 s<br>badge '● Straight' first visible 52.600 vs 'election.' (the claim's last word) onset 20.400 (spec time, not measured): after by 32.20 s<br>u 'maybe a million people dead' first visible 53.900 vs 'maybe a million people dead' (its own words) onset 53.890 (spec time, not measured): after by 0.01 s <br>(+17 more in the JSON) |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 60 of 350 answer words = 17% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 20.433-21.267 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 23.100-23.933 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 27.067-27.933 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 41.833-42.833 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 49.500-50.467 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 52.600-53.467 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 58.300-59.133 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 64.267-65.100 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 71.700-72.800 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 75.000-76.000 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 88.633-89.433 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 92.800-93.667 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 106.467-107.333 with Donald Trump; his clip ends 111.560<br>call '● Straight' up 109.600-110.433 with Donald Trump; his clip ends 111.560 <br>(+5 more in the JSON) |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 12.60-14.89: under 1 s between his first marked words (18.02) and the settle before the needle hides; swing not judged there<br>Trump 17.10-111.56: needle swings 34.7 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 111.23: still over the last 0.8 s (largest move 0.00 deg, rests at 32.4)<br>largest needle step inside a clip 9.5 deg at 32.000 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 18.020 (max 2)<br>Trump: needle within 0.0 deg of center before his first marked words at 18.010 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 79% of 2891 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Donald Trump: live HEAT 3.4, card heat 3.4 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | '●' outside the safe box: (60,1523)-(75,1555), 111.50-121.00<br>'A lot of sea, a lot of ocean' outside the safe box: (94,1520)-(406,1590), 111.50-121.00<br>'1.8' outside the safe box: (412,1596)-(460,1631), 111.50-121.00<br>'25% less of a country' outside the safe box: (94,1664)-(439,1699), 111.50-121.00<br>'Maybe a million dead' outside the safe box: (94,1773)-(422,1808), 111.50-121.00<br>'2.1' outside the safe box: (412,1814)-(460,1849), 111.50-121.00<br>'No legs, no arms' outside the safe box: (94,1918)-(355,1953), 111.50-121.00<br>'2.6' outside the safe box: (412,1959)-(460,1994), 111.50-121.00<br>'▲' outside the safe box: (488,1523)-(513,1555), 111.50-121.00<br>'A million injured or dead' outside the safe box: (522,1520)-(838,1590), 111.50-121.00<br>'3.1' outside the safe box: (840,1596)-(888,1631), 111.50-121.00<br>'People have fled' outside the safe box: (522,1664)-(789,1699), 111.50-121.00<br>'2.3' outside the safe box: (840,1705)-(888,1740), 111.50-121.00<br>'Should have never happened' outside the safe box: (522,1773)-(818,1843), 111.50-121.00 <br>(+6 more in the JSON) |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1994: -43% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What he used' text ends y 1707: -18% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 32.700: 78.46 s before the fade starts at 111.160 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-16 11:21 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ● Straight 20.433, Ducked the question 21.033, ● Straight 23.100, ● Straight 27.067, ▲ Played up 32.700, ● Straight 41.833, ● Straight 49.500, ● Straight 52.600, ● Straight 58.300, ● Straight 64.267, ● Straight 71.700, ● Straight 75.000, ▲ Played up 81.900, ▲ Played up 83.433, ● Straight 88.633, ● Straight 92.800, ▲ Played up 101.633, ● Straight 106.467, ● Straight 109.600, ● Straight 110.500 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (110.967-111.733 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-111.56) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 111.160, cut 111.560, end card 135.160; the page timeline (138.360 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 42.3 s
- item 17: 6.1 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 14: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 7: 0.0 s
- item 10: 0.0 s
- item 25: 0.0 s
- item 34: 0.0 s
