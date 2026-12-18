# short-check: spec-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /home/user/litmus-meter/pipeline/runs/johnson-epstein-veto-20261218/spec-v1.json
- spec_md5: 0d20b87fe4101351378be86d07f1bdc3

Checked 2026-12-18 13:04:26; spec spec-v1.json; template template-meter66.html; runtime 23 s, 0 whisper runs (0 cache hits). Overall: **STILLS PASS** (0 items FAIL, 15 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | u 'going to spin' first visible 15.333 vs 'going to spin' (its own words) onset 15.300 (spec time, not measured): after by 0.03 s<br>badge '● Straight' first visible 15.967 vs 'going to spin' (the call's scored words (call_at_words)) onset 15.950 (spec time, not measured): after by 0.02 s<br>chip 'Ducked the question' first visible 16.567 vs 'going to spin' (the dodge it names (first underlined words of the answer)) onset 15.300 (spec time, not measured): after by 1.27 s<br>u 'very productive work' first visible 19.733 vs 'very productive work' (its own words) onset 19.720 (spec time, not measured): after by 0.01 s<br>badge '▼ Played down' first visible 21.700 vs 'going to spin' (the call's scored words (call_at_words)) onset 15.950 (spec time, not measured): after by 5.75 s<br>u 'Historic levels' first visible 21.700 vs 'Historic levels' (its own words) onset 21.680 (spec time, not measured): after by 0.02 s<br>badge '▼ Played down' first visible 26.367 vs 'going to spin' (the call's scored words (call_at_words)) onset 15.950 (spec time, not measured): after by 10.42 s<br>u 'on and on and on' first visible 28.767 vs 'on and on and on' (its own words) onset 28.760 (spec time, not measured): after by 0.01 s<br>badge '▼ Played down' first visible 30.100 vs 'going to spin' (the call's scored words (call_at_words)) onset 15.950 (spec time, not measured): after by 14.15 s<br>u 'all the way through' first visible 30.967 vs 'all the way through' (its own words) onset 30.940 (spec time, not measured): after by 0.03 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 17 of 130 answer words = 13% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '● Straight' up 15.967-18.933 with Mike Johnson; his clip ends 31.280<br>call '▼ Played down' up 21.700-22.500 with Mike Johnson; his clip ends 31.280<br>call '▼ Played down' up 26.367-27.167 with Mike Johnson; his clip ends 31.280<br>call '▼ Played down' up 30.100-30.900 with Mike Johnson; his clip ends 31.280 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Johnson 14.28-31.28: needle swings 58.2 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 30.93: still over the last 0.8 s (largest move 0.00 deg, rests at -81.0)<br>largest needle step inside a clip 9.2 deg at 28.000 (max 20)<br>Johnson: needle within 0.0 deg of center before his first marked words at 15.300 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | JOHNSON peak box within 1 segment of the top lit segment in 77% of 498 frames (min 60%) |
| 11 | Live heat equals card heat | PASS | Mike Johnson: live HEAT 3.5, card heat 3.5 |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **NOT-MEASURED** | NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **NOT-MEASURED** | NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 117 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 117 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there '2 straight' 5 px tall (24 px at 1080) at 31.50; '2 straight' 5 px tall (24 px at 1080) at 32.00; '2 straight' 5 px tall (24 px at 1080) at 32.50. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
| 18 | Dashboard text >= 37 px | PASS | every dashboard text run >= 37 px |
| 19 | Header clear of footage; no half-empty page | PASS | page 'Line by line' text ends y 1363: 12% of y 380-1500 blank for 9.7 s (max 40%)<br>page 'What he used' text ends y 1483: 1% of y 380-1500 blank for 7.8 s (max 40%)<br>page 'How he spoke' text ends y 1138: 32% of y 380-1500 blank for 6.0 s (max 40%) |
| 20 | Loudness, true peak, bed per section, ending | **NOT-MEASURED** | NOT-MEASURED: (stills) loudness, true peak, the bed per section and the ending need the rendered mix |
| 22 | Package and social lints (partial: only dashes, banned words, spelling, scoring line, X length; quote exactness stays with the audit) | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>NOT-MEASURED: no --social given |
| 23 | Description numbers equal the video | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 25 | Nothing on screen under its read time | PASS | every chip, call, tag, note and header readable for its words / 3.5 wps (min 0.8 s) |
| 26 | No element shifts when another arrives | PASS | no chip, call, tag, note or underline moves more than 1.5 px while it is up |
| 28 | No frozen or held frames | **NOT-MEASURED** | NOT-MEASURED: (stills) frozen or held frames need the rendered video |
| 29 | Card columns line up (partial: only row alignment; 'fits two men' wording is judgment) | PASS | matching card rows start within 8 px across the columns |
| 30 | Package names the version (partial: left to the judgment audit: every tag names something in this cut (judgment-items.md); tags not word-for-word in the cut are listed in this row) | **NOT-MEASURED** | NOT-MEASURED: no --package given |
| 31 | Bed per card page | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed per card page needs the rendered mix |
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▼ Played down', at full opacity from 21.700: 9.18 s before the fade starts at 30.880 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-18 13:04 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px (partial: the facts-block rules only (sources, spin words, length, on the opening card); whether each fact is true stays with the audit) | PASS | card column text >= 24 px apart<br>N/A (this part): a piece made before the rule (EXEMPT_SHORT_PATTERNS) |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Johnson chip row lands ● Straight 15.967, Ducked the question 16.567, ▼ Played down 21.700, ▼ Played down 26.367, ▼ Played down 30.100 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (30.667-31.433 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-31.28) |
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

- STILLS: no video. Template template-meter66.html; opening 0.000 s = 0 frames; footage fade starts 30.880, cut 31.280, end card 54.880; the page timeline (58.080 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 20.4 s
- item 17: 2.2 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 14: 0.0 s
- item 34: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
- item 22: 0.0 s
- item 25: 0.0 s
