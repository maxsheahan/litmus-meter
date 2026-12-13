# short-check: body.mp4

- video: /root/run/body.mp4
- video_md5: 6d062c9ac9f50438dc4bede4dcb4b5cd
- spec: /root/run/spec-v1.json
- spec_md5: 38c1602b0d21f53d24775b60d3df2d21

Checked 2026-12-13 14:02:27; spec spec-v1.json; template template-meter66.html; runtime 186 s, 180 whisper runs (0 cache hits). Overall: **FAIL** (3 items FAIL, 10 NOT-MEASURED; exit 1). PASS only with zero FAIL and zero NOT-MEASURED; NOT-MEASURED alone is INCOMPLETE (exit 3).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | no cut-away-and-back under 0.5 s in the footage (steps over 10 checked 0.000-102.100)<br>no shot of <= 2 frames within 3 frames of a join (joins 0.000)<br>footage frames 0-3050 each match source clip.mp4 frame n-0+9 (no slip over 1.0 luma)<br>click scan at 2 edit points: 0.00 0.10x, 102.10 0.00x<br>NOT-MEASURED: no speech stem: words cut at audio edits not measured (needs --stems)<br>sync against the source: tape audio +0.0 ms from the spec mapping, picture +0 frame(s); apart by 0.00 frames (max 1) |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 20 word onsets on the video's audio (RMS on the mix) (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'houston' 11.850 (w 11.900); 'largest' 14.400 (w 14.400); 'bust' 17.360 (w 17.360); 'back' 20.130 (w 20.185); 'it' 21.035 (w 21.035); 'doubled' 21.440 (w 21.465); 'poison' 33.310 (w 33.310); 'neighborhoods' 34.410 (w 34.410); '468' 53.590 (w 53.710); 'these' 70.130 (w 70.180); 'torture' 72.320 (w 72.290); 'are' 77.300 (w 77.285); 'it' 77.970 (w 77.980); 'first' 82.030 (w 82.150); 'before' 89.280 (w 89.360); 'come' 89.600 (w 89.620); 'lower' 96.940 (w 97.010); 'ever' 97.540 (w 97.540); 'it's' 100.430 (w 100.410); 'working' 100.430 (w 100.660); 180 whisper runs |
| 5 | Nothing lands before its words | **NOT-MEASURED** | badge '● Straight' first visible 12.667 vs 'Houston,' (the claim's last word) onset 11.850 (whisper 11.900, RMS 11.85): after by 0.82 s<br>u 'largest precursor of methamphetamine bus' first visible 14.333 vs 'largest precursor of methamphetamine bus' (its own words) onset 14.400 (whisper 14.400, RMS None): EARLY by 0.07 s<br>u 'back and shattered it' first visible 20.200 vs 'back and shattered it' (its own words) onset 20.130 (whisper 20.185, RMS 20.13): after by 0.07 s<br>u 'doubled' first visible 21.567 vs 'doubled' (its own words) onset 21.440 (whisper 21.465, RMS 21.44): after by 0.13 s<br>u 'the poison into our neighborhoods' first visible 33.167 vs 'the poison into our neighborhoods' (its own words) onset 33.310 measured on 'poison', allowing 0.2 s for untimed 'the' (whisper 33.310, RMS None): EARLY by 0.14 s<br>badge '▲ Played up' first visible 37.100 vs 'Houston,' (the claim's last word) onset 11.850 (whisper 11.900, RMS 11.85): after by 25.25 s<br>badge '● Straight' first visible 48.500 vs 'Houston,' (the claim's last word) onset 11.850 (whisper 11.900, RMS 11.85): after by 36.65 s<br>u '468,000 kilograms from the high seas' first visible 53.633 vs '468,000 kilograms from the high seas' (its own words) onset 53.590 (whisper 53.710, RMS 53.59): after by 0.04 s<br>NOT-MEASURED: u 'two and a half billion individual doses' lands 64.233: 'two and a half billion individual doses' not heard near 64.21<br>u 'these cartels, to murder, to torture' first visible 70.300 vs 'these cartels, to murder, to torture' (its own words) onset 70.130 (whisper 70.180, RMS 70.13): after by 0.17 s<br>u 'we are on top of it' first visible 77.167 vs 'we are on top of it' (its own words) onset 77.300 measured on 'are', allowing 0.2 s for untimed 'we' (whisper 77.285, RMS 77.3): EARLY by 0.13 s<br>badge '▲ Played up' first visible 80.200 vs 'Houston,' (the claim's last word) onset 11.850 (whisper 11.900, RMS 11.85): after by 68.35 s<br>u 'the first person to recognize' first visible 82.067 vs 'the first person to recognize' (its own words) onset 82.030 measured on 'first', allowing 0.2 s for untimed 'the' (whisper 82.150, RMS 82.03): after by 0.04 s<br>u 'before they come' first visible 89.300 vs 'before they come' (its own words) onset 89.280 (whisper 89.360, RMS 89.28): after by 0.02 s <br>(+4 more in the JSON) |
| 6 | Underlines: right words, start/end on them, share | PASS | underline 'largest precursor of methamphetamine bust' 14.333 -> complete 17.500; words 14.400 -> last word 17.360<br>underline 'doubled' 21.567 -> complete 22.233; words 21.440 -> last word 21.440<br>underline 'the poison into our neighborhoods' 33.167 -> complete 34.933; words 33.310 -> last word 34.410<br>underline 'these cartels, to murder, to torture' 70.300 -> complete 72.833; words 70.130 -> last word 72.320<br>underline 'we are on top of it' 77.167 -> complete 78.033; words 77.300 -> last word 77.970<br>underline 'before they come' 89.300 -> complete 90.200; words 89.280 -> last word 89.600<br>underline 'lower than ever' 97.000 -> complete 98.567; words 96.940 -> last word 97.540<br>underline 'it's working' 100.400 -> complete 101.200; words 100.430 -> last word 100.430<br>underlined 56 of 279 answer words = 20% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 12.667-37.100 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 48.500-80.200 with Jeanine Pirro; his clip ends 102.100<br>call '● Straight' up 95.867-98.567 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 37.100-48.500 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 80.200-95.867 with Jeanine Pirro; his clip ends 102.100<br>call '▲ Played up' up 98.567-102.133 with Jeanine Pirro; his clip ends 102.100 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Pirro 8.82-102.10: needle swings 36.4 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 101.77: still over the last 0.8 s (largest move 0.00 deg, rests at 35.0)<br>needle before it hides at 101.77 rests at 35.0 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 102.13: still over the last 0.8 s (largest move 0.00 deg, rests at 35.0)<br>needle before it hides at 102.13 rests at 35.0 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 9.3 deg at 29.467 (max 20)<br>Pirro: needle within 0.0 deg of center before his first marked words at 11.430 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | PIRRO peak box within 1 segment of the top lit segment in 87% of 2786 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Jeanine Pirro: live HEAT 2.9, card heat 2.9 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Poison into our neighborhoods' outside the safe box: (94,1446)-(342,1516), 102.00-111.50<br>'3.0' outside the safe box: (412,1522)-(460,1557), 102.00-111.50<br>'●' outside the safe box: (60,1593)-(75,1625), 102.00-111.50<br>'Trump's cartel designation' outside the safe box: (94,1590)-(338,1661), 102.00-111.50<br>'1.9' outside the safe box: (412,1667)-(460,1702), 102.00-111.50<br>'The ability to seize' outside the safe box: (94,1735)-(393,1770), 102.00-111.50<br>'1.7' outside the safe box: (412,1776)-(460,1811), 102.00-111.50<br>'468,000 kilograms' outside the safe box: (94,1879)-(376,1914), 102.00-111.50<br>'1.3' outside the safe box: (412,1920)-(460,1955), 102.00-111.50<br>'The opportunity to stop it' outside the safe box: (522,1446)-(829,1516), 102.00-111.50<br>'▲' outside the safe box: (488,1593)-(513,1625), 102.00-111.50<br>'Fentanyl deaths lower than ever' outside the safe box: (522,1590)-(786,1661), 102.00-111.50<br>'2.6' outside the safe box: (840,1667)-(888,1702), 102.00-111.50<br>'Meth deaths lower than ever' outside the safe box: (522,1735)-(826,1805), 102.00-111.50 <br>(+6 more in the JSON) |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1955: -39% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What she used' text ends y 1640: -12% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How she spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **FAIL** | true peak -1.2 dBTP (limit -2.0) |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | PASS | footage frame repeated 1 time(s): output frames 3050-3051 (101.667-101.700 s), frame-to-frame diff under 0.03 (the source repeats these frames too); inherited from the broadcast, not made by the edit, listed for the audit |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: page window 'Line by line' 101.93-111.60: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'What she used' 111.80-119.60: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'How she spoke' 119.80-125.80: no speech stem that matches the mix here (needs --stems)<br>NOT-MEASURED: page window 'end card' 125.80-128.90: no speech stem that matches the mix here (needs --stems) |
| 33 | Footage-to-card switch | **FAIL** | fade together: worst at 102.100 footage 0.00 (measured from the video) vs overlays 1.00, dashboard 1.00 (max gap 0.20); per frame t/footage/overlays/dashboard: 101.700 1.00/1.00/1.00, 101.733 0.93/0.92/0.92, 101.833 0.67/0.67/0.67, 101.867 0.59/0.58/0.58, 101.900 0.49/0.50/0.50, 101.933 0.42/0.42/0.42, 101.967 0.33/0.33/0.33, 102.000 0.25/0.25/0.25, 102.033 0.17/0.17/0.17, 102.067 0.09/0.08/0.08, 102.100 0.00/1.00/1.00 |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-13 13:50 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Pirro chip row lands ● Straight 12.667, ▲ Played up 37.100, ● Straight 48.500, ▲ Played up 80.200, ● Straight 95.867, ▲ Played up 98.567 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (101.500-102.267 checked; footage opacity measured from the video where it could be, else the DOM's) |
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
- 36: not machine-checkable here
- 37: not machine-checkable here
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- video 1080x1920 30.00 fps 128.900 s; template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 101.700, cut 102.100, end card 125.700; page timeline 128.900 s
- inputs: page drawn from the spec vs the video outside the footage box, mean abs luma diff at 6 frames: 0.8, 1.2, 1.2, 1.3, 1.8, 0.3 (max 12)
- no stems given
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 22 words in 104.2 s, 4 parallel
- item 5: 128.5 s
- item 1: 46.9 s
- item 20: 6.8 s
- item 17: 4.0 s
- item 33: 0.1 s
- item 14: 0.0 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 7: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 25: 0.0 s
