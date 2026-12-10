# short-check: spec-c-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /home/user/litmus-meter/pipeline/runs/trump-then-now-20261210/out-v2/spec-c-v1.json
- spec_md5: ea2d8150bad458debdcc9926b0aa75af

Checked 2026-12-10 22:51:30; spec spec-c-v1.json; template template-meter67.html; runtime 25 s, 0 whisper runs (0 cache hits). Overall: **STILLS PASS** (0 items FAIL, 13 NOT-MEASURED; exit 0). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | u 'for the first time ever' first visible 1.300 vs 'for the first time ever' (its own words) onset 1.280 (spec time, not measured): after by 0.02 s<br>badge '▲ Played up' first visible 8.800 vs 'start.' (the claim's last word) onset 8.780 (spec time, not measured): after by 0.02 s<br>u 'landmark' first visible 13.433 vs 'landmark' (its own words) onset 13.400 (spec time, not measured): after by 0.03 s<br>u 'but I got it done' first visible 21.433 vs 'but I got it done' (its own words) onset 21.400 (spec time, not measured): after by 0.03 s<br>u 'a year and be out' first visible 37.000 vs 'a year and be out' (its own words) onset 36.980 (spec time, not measured): after by 0.02 s<br>u 'bad guy' first visible 39.567 vs 'bad guy' (its own words) onset 39.540 (spec time, not measured): after by 0.03 s<br>badge '▲ Played up' first visible 41.200 vs 'out.' (the claim's last word) onset 38.160 (spec time, not measured): after by 3.04 s<br>u 'sick, sick' first visible 44.633 vs 'sick, sick' (its own words) onset 44.620 (spec time, not measured): after by 0.01 s<br>u 'not going to change' first visible 47.233 vs 'not going to change' (its own words) onset 47.200 (spec time, not measured): after by 0.03 s<br>u 'change' first visible 50.033 vs 'change' (its own words) onset 50.020 (spec time, not measured): after by 0.01 s<br>u 'the right room' first visible 51.600 vs 'the right room' (its own words) onset 51.570 (spec time, not measured): after by 0.03 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 28 of 134 answer words = 21% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | call '▲ Played up' up 8.800-25.700 with Donald Trump; his clip ends 28.700<br>call '▲ Played up' up 41.200-52.800 with Donald Trump; his clip ends 55.800 |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | PASS | Trump 0.00-28.70: needle swings 22.7 deg (10th to 90th percentile, min 4) while he talks<br>Trump 28.70-55.80: needle swings 56.2 deg (10th to 90th percentile, min 4) while he talks<br>needle before it hides at 25.70: still over the last 0.8 s (largest move 0.00 deg, rests at 68.4)<br>needle before it hides at 25.70 rests at 68.4 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>needle before it hides at 52.80: still over the last 0.8 s (largest move 0.07 deg, rests at 59.8)<br>needle before it hides at 52.80 rests at 59.8 deg under 'Played it up': inside the up arc (it starts at +30.7 deg)<br>largest needle step inside a clip 19.9 deg at 1.333 (max 20)<br>Trump: needle within 0.0 deg of center before his first marked words at 1.280 (max 2)<br>Trump: needle within 0.0 deg of center before his first marked words at 36.980 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | TRUMP peak box within 1 segment of the top lit segment in 65% of 1662 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Donald Trump': '2.8'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 118 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 118 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'Dec. 2026' 5 px tall (24 px at 1080) at 29.00; 'Dec. 2026' 5 px tall (24 px at 1080) at 29.50; 'Dec. 2026' 5 px tall (24 px at 1080) at 30.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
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
| 33 | Footage-to-card switch | **NOT-MEASURED** | last chip-row item of the last clip, badge '▲ Played up', at full opacity from 41.333: 14.07 s before the fade starts at 55.400 (min 1.2)<br>NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-10 22:51 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Trump chip row lands ▲ Played up 8.800<br>Trump chip row lands ▲ Played up 41.200 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (55.200-55.967 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-55.80) |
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

- STILLS: no video. Template template-meter67.html; opening 0.000 s = 0 frames; footage fade starts 55.400, cut 55.800, end card 55.400; the page timeline (58.600 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 23.1 s
- item 17: 2.3 s
- item 48: 0.0 s
- item 9: 0.0 s
- item 5: 0.0 s
- item 11: 0.0 s
- item 45: 0.0 s
- item 10: 0.0 s
- item 25: 0.0 s
- item 7: 0.0 s
- item 34: 0.0 s
- item 43: 0.0 s
