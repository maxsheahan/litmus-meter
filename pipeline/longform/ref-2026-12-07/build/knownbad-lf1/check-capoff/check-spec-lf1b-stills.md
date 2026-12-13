# short-check: spec-lf1b.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/build/spec-lf1b.json
- spec_md5: 640b49a444220a09ad2fbc757bb373c1

Checked 2026-12-07 16:37:48; spec spec-lf1b.json; template template-wide04-lf1b-KNOWNBAD-capoff.html; runtime 51 s, 0 whisper runs (12 cache hits). Overall: **STILLS FAIL** (3 items FAIL, 13 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | note 'Repeats it: “thinning out”.' first visible 21.600 vs 'thinning out' (the note's first underlined words) onset 21.593 (spec time, not measured): after by 0.01 s<br>u 'thinning out' first visible 21.600 vs 'thinning out' (its own words) onset 21.593 (spec time, not measured): after by 0.01 s<br>note 'Praises himself: “I'm a smart guy”.' first visible 25.233 vs 'I'm a smart guy' (the note's first underlined words) onset 25.230 (spec time, not measured): after by 0.00 s<br>u 'I'm a smart guy' first visible 25.233 vs 'I'm a smart guy' (its own words) onset 25.230 (spec time, not measured): after by 0.00 s<br>note 'Goes big: “that entire industry”.' first visible 29.333 vs 'that entire industry' (the note's first underlined words) onset 29.300 (spec time, not measured): after by 0.03 s<br>u 'that entire industry' first visible 29.333 vs 'that entire industry' (its own words) onset 29.300 (spec time, not measured): after by 0.03 s<br>note 'Goes big: “Most talented people”.' first visible 35.667 vs 'Most talented people' (the note's first underlined words) onset 35.640 (spec time, not measured): after by 0.03 s<br>u 'Most talented people' first visible 35.667 vs 'Most talented people' (its own words) onset 35.640 (spec time, not measured): after by 0.03 s<br>note 'Claims a win: “all coming back”.' first visible 45.333 vs 'all coming back' (the note's first underlined words) onset 45.300 (spec time, not measured): after by 0.03 s<br>u 'all coming back' first visible 45.333 vs 'all coming back' (its own words) onset 45.300 (spec time, not measured): after by 0.03 s<br>note 'Claims a record: “record numbers”.' first visible 50.367 vs 'record numbers' (the note's first underlined words) onset 50.358 (spec time, not measured): after by 0.01 s<br>u 'record numbers' first visible 50.367 vs 'record numbers' (its own words) onset 50.358 (spec time, not measured): after by 0.01 s<br>note 'Goes bigger: “best ever”.' first visible 54.967 vs 'best ever' (the note's first underlined words) onset 54.940 (spec time, not measured): after by 0.03 s<br>u 'best ever' first visible 54.967 vs 'best ever' (its own words) onset 54.940 (spec time, not measured): after by 0.03 s <br>(+70 more in the JSON) |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 84 of 861 answer words = 10% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 55.700-65.500 with Donald Trump; his clip ends 91.233<br>call '▲ Played up' up 268.400-310.100 with Mike Johnson; his clip ends 340.266<br>call '▼ Played down' up 369.533-395.467 with Jensen Huang; his clip ends 395.466 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | largest needle step inside a clip 65.2 deg at 435.533 (max 20)<br>Huang: needle within 68.4 deg of center before his first marked words at 405.910 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 82% of 4692 frames (min 60%)<br>ZANDI peak box within 1 segment of the top lit segment in 94% of 2558 frames (min 60%)<br>JOHNSON peak box within 1 segment of the top lit segment in 91% of 2901 frames (min 60%)<br>HUANG peak box within 1 segment of the top lit segment in 88% of 1831 frames (min 60%) |
| 11 | Live heat equals card heat | **NOT-MEASURED** | NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '1.5', 'Matthew Zandi': '1.2', 'Mike Johnson': '1.8', 'Jensen Huang': '1.3'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | PASS | spoken 'five' (int) at 527.06; on screen then: 1, 2, 5, 6, 13, 24, 43, 63<br>spoken 'two' (int) at 527.66; on screen then: 1, 2, 5, 6, 13, 24, 43, 63<br>spoken 'two' (int) at 528.64; on screen then: 1, 2, 5, 6, 13, 24, 43, 63<br>spoken 'one' (int) at 529.78; on screen then: 1, 2, 5, 6, 13, 24, 43, 63<br>counting numbers with no matching number on screen, listed for the audit, not failed: 'five' (5) at 1.44, screen shows no whole number; 'five' (5) at 6.44, screen shows no whole number; '6000' (6000) at 73.01, screen shows no whole number; 'four' (4) at 82.94, screen shows no whole number; 'one' (1) at 226.55, screen shows no whole number; '50' (50) at 230.06, screen shows no whole number; 'three' (3) at 238.07, screen shows no whole number; 'two' (2) at 334.10, screen shows no whole number; 'one' (1) at 410.82, screen shows no whole number; 'one' (1) at 430.05, screen shows no whole number; 'seven' (7) at 516.04, screen shows no whole number; '60' (60) at 520.46, screen shows no whole number; '94' (94) at 524.62, screen shows no whole number<br>parsed: decimals (two point two, 2.2), percentages (forty percent, 40%), 'N of M' / 'N out of M', and cardinals spelled to the billions or in digits; not parsed: ordinals (first, 1st), fractions (half, a third, quarter), 'dozen', 'a couple', ranges, and spoken years (twenty twenty-six is read as 20 and 26) |
| 14 | Narration on its page, holds | PASS | take ../vo-v1/01.wav words 0.420-4.440 on 'opening' (up 0.000-5.533, until below half opacity): hold after the last word 1.09 s (min 0.9)<br>take ../vo-v1/02.wav words 5.953-10.093 on 'slate 5 number card' (up 5.575-11.459, until below half opacity): hold after the last word 1.37 s (min 0.9)<br>take ../vo-v1/03.wav words 65.930-80.930 on 'slate 5 verdict' (up 65.541-81.992, until below half opacity): hold after the last word 1.06 s (min 0.9)<br>take ../vo-v1/04.wav words 82.443-90.153 on 'slate 4 number card' (up 82.075-91.192, until below half opacity): hold after the last word 1.04 s (min 0.9)<br>take ../vo-v1/05.wav words 214.497-235.997 on 'slate 4 verdict' (up 214.108-237.059, until below half opacity): hold after the last word 1.06 s (min 0.9)<br>take ../vo-v1/06.wav words 237.500-242.140 on 'slate 3 number card' (up 237.141-243.525, until below half opacity): hold after the last word 1.39 s (min 0.9)<br>take ../vo-v1/07.wav words 310.530-331.830 on 'slate 3 verdict' (up 310.141-332.892, until below half opacity): hold after the last word 1.06 s (min 0.9)<br>take ../vo-v1/08.wav words 333.353-338.743 on 'slate 2 number card' (up 332.975-340.225, until below half opacity): hold after the last word 1.48 s (min 0.9)<br>take ../vo-v1/09.wav words 408.430-427.650 on 'slate 2 verdict' (up 408.041-429.125, until below half opacity): hold after the last word 1.48 s (min 0.9)<br>take ../vo-v1/10.wav words 429.577-434.527 on 'slate 1 number card' (up 429.208-435.492, until below half opacity): hold after the last word 0.97 s (min 0.9)<br>take ../vo-v1/11.wav words 509.897-525.117 on 'slate 1 verdict' (up 509.508-526.159, until below half opacity): hold after the last word 1.04 s (min 0.9)<br>take ../vo-v1/12.wav words 526.250-541.440 on 'The week's top 5 non-answers' (up 526.200-542.600, until below half opacity): hold after the last word 1.16 s (min 0.9) |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'If you take a look at one industry, the ' outside the safe box: (-334,748)-(557,846), 12.03-14.03<br>'I did a lot of hotels and I go to North ' outside the safe box: (-334,748)-(622,846), 14.53-19.03<br>'And all of a sudden I see it' outside the safe box: (-334,748)-(175,794), 19.53-22.03<br>', thinning out, thinning out.' outside the safe box: (-334,748)-(598,846), 19.53-22.03<br>'This was before I was in politics, but' outside the safe box: (-334,748)-(360,794), 23.03-26.03<br>'I'm a smart guy' outside the safe box: (-334,748)-(578,846), 23.03-26.03<br>'.' outside the safe box: (-267,800)-(-256,846), 23.03-51.03<br>'I saw what was happening.' outside the safe box: (-334,772)-(242,824), 26.53-27.53<br>'And all the furniture,' outside the safe box: (-334,748)-(83,794), 28.03-31.03<br>'moved to China.' outside the safe box: (-334,748)-(640,846), 28.03-31.03<br>'And North Carolina furniture, it was the' outside the safe box: (-334,748)-(632,846), 31.53-35.53<br>'Most talented people' outside the safe box: (-334,748)-(60,794), 36.03-39.53<br>', they could make a chair, just carve it' outside the safe box: (-334,748)-(618,846), 36.03-39.53<br>'I'd like to have a little higher back, b' outside the safe box: (-334,774)-(605,820), 40.03-42.03 <br>(+121 more in the JSON) |
| 18 | Dashboard text >= 37 px | **FAIL** | dashboard 'TRUMP' at 27.2 px (min 32), 11.53-509.03<br>dashboard 'CALM' at 27.2 px (min 32), 11.53-509.03<br>dashboard 'HOT' at 27.2 px (min 32), 11.53-509.03<br>dashboard 'ZANDI' at 27.2 px (min 32), 136.53-214.03<br>dashboard 'JOHNSON' at 27.2 px (min 32), 244.03-310.03<br>dashboard 'HUANG' at 27.2 px (min 32), 365.03-407.53 |
| 19 | Header clear of footage; no half-empty page | PASS | page 'The week's top 5 non-answers' text ends y 1012: 2% of y 202-1026 blank for 16.4 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 7 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, tag 'Asked about Ukraine. Talks law', at full opacity from 459.933: 65.87 s before the fade starts at 525.800 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-07 16:36 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 23 px, card text >= 21 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 21 px apart |
| 39 | Item 34 on RULINGS.md | PASS | RULINGS.md: 21 clock stamps, none later than its write time 2026-12-07 15:52 |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands Unsupported superlative 55.300, ▲ Played up 55.700, That morning's jobs repo 56.000<br>Zandi chip row lands Ducked the question 157.367, Says he hasn't heard of  159.533<br>Johnson chip row lands Us vs. them 267.600, ▲ Played up 268.400, Booed by anti-war protes 268.700<br>Huang chip row lands Selective answer 366.500, ▼ Played down 369.533, Called it “non-public” 369.833<br>Trump chip row lands Ducked the question 456.700, Asked about Ukraine. Tal 459.800 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (525.600-526.367 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok ['SPAN'] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (5.53-526.20) |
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
- 44: no empty footage box on slates (video)
- 46: running count settles >= 1 s before the slate (audit)
- 47: headers add no unsourced fact (judgment)

## Notes

- STILLS: no video. Template template-wide04-lf1b-KNOWNBAD-capoff.html; opening 5.533 s = 166 frames; footage fade starts 525.800, cut 526.200, end card 542.500; the page timeline (562.500 s) stands in for the file length; narration takes sit at their spec times
- take ../vo-v1/01.wav placed at 0.400 (stills: at the spec time, not measured): words 0.420-4.440
- take ../vo-v1/02.wav placed at 5.933 (stills: at the spec time, not measured): words 5.953-10.093
- take ../vo-v1/03.wav placed at 65.900 (stills: at the spec time, not measured): words 65.930-80.930
- take ../vo-v1/04.wav placed at 82.433 (stills: at the spec time, not measured): words 82.443-90.153
- take ../vo-v1/05.wav placed at 214.467 (stills: at the spec time, not measured): words 214.497-235.997
- take ../vo-v1/06.wav placed at 237.500 (stills: at the spec time, not measured): words 237.500-242.140
- take ../vo-v1/07.wav placed at 310.500 (stills: at the spec time, not measured): words 310.530-331.830
- take ../vo-v1/08.wav placed at 333.333 (stills: at the spec time, not measured): words 333.353-338.743
- take ../vo-v1/09.wav placed at 408.400 (stills: at the spec time, not measured): words 408.430-427.650
- take ../vo-v1/10.wav placed at 429.567 (stills: at the spec time, not measured): words 429.577-434.527
- take ../vo-v1/11.wav placed at 509.867 (stills: at the spec time, not measured): words 509.897-525.117
- take ../vo-v1/12.wav placed at 526.250 (stills: at the spec time, not measured): words 526.250-541.440

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 44.4 s
- item 17: 5.7 s
- item 14: 0.4 s
- item 13: 0.4 s
- item 48: 0.1 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 45: 0.0 s
- item 7: 0.0 s
- item 11: 0.0 s
- item 10: 0.0 s
- item 25: 0.0 s
