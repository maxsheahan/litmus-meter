# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run/spec-v1.json
- spec_md5: bde9680edc908eb9605a71a46d16737c

Checked 2026-12-12 12:37:36; spec spec-v1.json; template template-meter66.html; runtime 1792 s, 170 whisper runs (0 cache hits). Overall: **STILLS FAIL** (5 items FAIL, 14 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | PASS | 24 word onsets on the source footage audio clip.wav placed on the output clock by the spec mapping (latest 2.2 s whisper window start that still hears the word first or second, 0.05 s steps, then the RMS rise): 'freedoms' 11.330 (w 11.340); 'they' 33.450 (w 33.500); 'out' 34.620 (w 34.620); 'they' 39.060 (w 39.060); 'us' 40.190 (w 40.160); 'they' 45.150 (w 45.150); 'me' 46.190 (w 46.190); 'i'm' 53.240 (w 53.240); 'down' 53.790 (w 53.810); '2' 59.140 (w 59.140); 'people' 59.680 (w 59.690); 'line' 60.265 (w 60.265); 'am' 65.890 (w 66.000); 'away' 66.775 (w 66.775); 'those' 71.490 (w 71.480); 'members' 73.840 (w 73.820); 'scares' 84.700 (w 84.680); 'people' 84.700 (w 84.720); 'i'm' 87.710 (w 87.710); 'anywhere' 87.930 (w 88.230); 'defend' 99.230 (w 99.230); 'defense' 102.760 (w 102.730); 'defend' 114.025 (w 114.025); 'from' 114.620 (w 114.660); 170 whisper runs |
| 5 | Nothing lands before its words | **FAIL** | u 'They don't like people speaking out' first visible 33.267 vs 'They don't like people speaking out' (its own words) onset 33.450 (whisper 33.500, RMS 33.45): EARLY by 0.18 s<br>u 'they were able to go out after me' first visible 44.867 vs 'they were able to go out after me' (its own words) onset 45.150 (whisper 45.150, RMS None): EARLY by 0.28 s<br>u 'I'm not backing down' first visible 52.767 vs 'I'm not backing down' (its own words) onset 53.240 (whisper 53.240, RMS 53.24): EARLY by 0.47 s<br>u '2 million people' first visible 58.900 vs '2 million people' (its own words) onset 59.140 (whisper 59.140, RMS None): EARLY by 0.24 s<br>u 'Scares people' first visible 84.400 vs 'Scares people' (its own words) onset 84.700 (whisper 84.680, RMS 84.7): EARLY by 0.30 s<br>u 'I'm not going anywhere' first visible 87.167 vs 'I'm not going anywhere' (its own words) onset 87.710 (whisper 87.710, RMS None): EARLY by 0.54 s<br>u 'defend it from' first visible 113.333 vs 'defend it from' (its own words) onset 114.025 (whisper 114.025, RMS None): EARLY by 0.69 s |
| 6 | Underlines: right words, start/end on them, share | **FAIL** | underline 'defend it from' complete at 114.200, before its last word 'from' begins (114.620) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 12.200-35.667 with Mark Kelly; his clip ends 116.180<br>call '● Straight' up 39.100-46.467 with Mark Kelly; his clip ends 116.180<br>call '● Straight' up 49.500-61.000 with Mark Kelly; his clip ends 116.180<br>call '● Straight' up 68.267-76.933 with Mark Kelly; his clip ends 116.180<br>call '● Straight' up 81.067-104.133 with Mark Kelly; his clip ends 116.180<br>call '● Straight' up 112.567-115.967 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 35.667-39.100 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 46.467-49.500 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 61.000-68.267 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 76.933-81.067 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 104.133-112.567 with Mark Kelly; his clip ends 116.180<br>call '▲ Played up' up 115.967-116.167 with Mark Kelly; his clip ends 116.180 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Kelly: needle within 5.4 deg of center before his first marked words at 33.240 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | KELLY peak box within 1 segment of the top lit segment in 86% of 3363 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mark Kelly: live HEAT 2.7, card heat 2.7 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'They don't like speaking out' outside the safe box: (94,1445)-(327,1516), 116.50-125.50<br>'2.5' outside the safe box: (412,1522)-(460,1557), 116.50-125.50<br>'●' outside the safe box: (60,1593)-(75,1625), 116.50-125.50<br>'He said I should be hanged' outside the safe box: (94,1590)-(380,1660), 116.50-125.50<br>'1.9' outside the safe box: (412,1666)-(460,1701), 116.50-125.50<br>'Tried to indict us' outside the safe box: (94,1734)-(365,1769), 116.50-125.50<br>'2.6' outside the safe box: (412,1775)-(460,1810), 116.50-125.50<br>'▲' outside the safe box: (60,1882)-(85,1914), 116.50-125.50<br>'Why they could go after me' outside the safe box: (94,1879)-(387,1949), 116.50-125.50<br>'2.2' outside the safe box: (412,1955)-(460,1990), 116.50-125.50<br>'Long service, retired' outside the safe box: (94,2058)-(434,2093), 116.50-125.50<br>'1.8' outside the safe box: (412,2099)-(460,2134), 116.50-125.50<br>'My pension and my rank' outside the safe box: (94,2167)-(380,2237), 116.50-125.50<br>'1.5' outside the safe box: (412,2244)-(460,2279), 116.50-125.50 <br>(+12 more in the JSON) |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 2388: -77% of y 344-1500 blank for 9.7 s (max 40%)<br>page 'What he used' text ends y 1406: 8% of y 344-1500 blank for 7.8 s (max 40%)<br>page 'How he spoke' text ends y 1128: 32% of y 344-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | **FAIL** | badge '▲ Played up' readable (opacity >= 0.5) 0.03 s from 115.967; 2 words need 0.80 s |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 35.667: 80.11 s before the fade starts at 115.780 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-12 12:25 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Kelly chip row lands ● Straight 12.200, ▲ Played up 35.667, ● Straight 39.100, ▲ Played up 46.467, ● Straight 49.500, ▲ Played up 61.000, ● Straight 68.267, ▲ Played up 76.933, ● Straight 81.067, ▲ Played up 104.133, ● Straight 112.567, ▲ Played up 115.967 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (115.567-116.333 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-116.18) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 115.780, cut 116.180, end card 139.780; the page timeline (142.980 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

onsets: 24 words in 1651.0 s, 4 parallel
- item 5: 1735.8 s
- item 1: 48.8 s
- item 17: 7.7 s
- item 9: 0.0 s
- item 48: 0.0 s
- item 7: 0.0 s
- item 14: 0.0 s
- item 26: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
- item 34: 0.0 s
