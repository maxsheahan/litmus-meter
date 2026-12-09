# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /root/run-leverette/spec-v1.json
- spec_md5: ba6f04a5a306dfced1782568422a35cf

Checked 2026-12-09 18:05:41; spec spec-v1.json; template template-meter63.html; runtime 23 s, 0 whisper runs (0 cache hits). Overall: **STILLS FAIL** (3 items FAIL, 16 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | badge '▼ Played down' first visible 28.467 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 0.02 s<br>badge '● Straight' first visible 40.533 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 12.08 s<br>badge '● Straight' first visible 46.767 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 18.32 s<br>badge '● Straight' first visible 64.967 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 36.52 s<br>badge '● Straight' first visible 69.867 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 41.42 s<br>badge '● Straight' first visible 72.033 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 43.58 s<br>badge '● Straight' first visible 82.000 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 53.55 s<br>badge '● Straight' first visible 83.933 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 55.48 s<br>badge '● Straight' first visible 94.567 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 66.12 s<br>badge '● Straight' first visible 113.967 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 85.52 s<br>badge '● Straight' first visible 124.067 vs 'permits.' (the claim's last word) onset 28.450 (spec time, not measured): after by 95.62 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 0 of 332 answer words = 0% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | **FAIL** | badge '● Straight' hidden and shown again while Mitchell Leverette is on camera: up 40.533-43.500, 46.767-58.100, 64.967-67.967, 69.867-72.000, 72.033-75.000, 82.000-83.900, 83.933-92.100, 94.567-108.933, 113.967-120.700, 124.067-126.933 |
| 8 | Calls with their man, clear before the cut | PASS | call '▼ Played down' up 28.467-37.467 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 40.533-43.500 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 46.767-58.100 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 64.967-67.967 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 69.867-72.000 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 72.033-75.000 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 82.000-83.900 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 83.933-92.100 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 94.567-108.933 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 113.967-120.700 with Mitchell Leverette; his clip ends 127.000<br>call '● Straight' up 124.067-126.933 with Mitchell Leverette; his clip ends 127.000 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | needle before it hides at 126.67: still moving, never settles over the last 0.8 s (largest move 8.61 deg, rests at -7.4)<br>needle before it hides at 126.67 rests at -7.4 deg under 'Played it down': OUTSIDE, in the gray straight band or the other side of the down arc (it starts at -30.7 deg)<br>largest needle step inside a clip 90.0 deg at 28.467 (max 20) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | LEVERETTE peak box within 1 segment of the top lit segment in 100% of 3450 frames (min 60%) |
| 11 | Live heat equals card heat | **NOT-MEASURED** | NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Mitchell Leverette': '1.3'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | **FAIL** | 'Nat'l Congress of American Indians' outside the safe box: (369,776)-(919,802), 12.00-126.50<br>'Reasoning' outside the safe box: (632,1422)-(910,1473), 28.50-126.50<br>'Played it down' outside the safe box: (56,1426)-(407,1471), 29.00-126.50 |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | header clear of the footage |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '● Straight', at full opacity from 40.667: 85.93 s before the fade starts at 126.600 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-09 18:05 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Leverette chip row lands ▼ Played down 28.467, ● Straight 40.533, ● Straight 46.767, ● Straight 64.967, ● Straight 69.867, ● Straight 72.033, ● Straight 82.000, ● Straight 83.933, ● Straight 94.567, ● Straight 113.967, ● Straight 124.067 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (126.400-127.167 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-127.00) |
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

- STILLS: no video. Template template-meter63.html; opening 0.000 s = 0 frames; footage fade starts 126.600, cut 127.000, end card 150.600; the page timeline (153.800 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 18.9 s
- item 17: 3.7 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
- item 14: 0.0 s
- item 11: 0.0 s
- item 5: 0.0 s
- item 10: 0.0 s
- item 8: 0.0 s
- item 25: 0.0 s
- item 34: 0.0 s
