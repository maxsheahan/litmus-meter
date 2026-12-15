# short-check: spec-c-v1.json (stills)

- video: none (stills)
- video_md5: none (stills)
- spec: /home/user/litmus-meter/pipeline/runs/sunday-2028-20261213/out/spec-c-v1.json
- spec_md5: 1a3145661f75fd5dd457c63617a2e075

Checked 2026-12-13 18:54:52; spec spec-c-v1.json; template template-meter66k.html; runtime 35 s, 0 whisper runs (0 cache hits). Overall: **STILLS FAIL** (1 item FAIL, 13 NOT-MEASURED; exit 1). STILLS verdict: the pre-render pass, never a publish gate; audio and frame items are NOT-MEASURED (stills).

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clip joins: flash/foreign frames, clicks, words cut at edits, sync (partial: left to the judgment audit: whole thought at every in/out (judgment-items.md)) | **NOT-MEASURED** | NOT-MEASURED: (stills) flash frames, frame match to the source, clicks and sync need the rendered video; the whole-thought judgment stays with the audit |
| 4 | Word onsets measured (sliding whisper + RMS) | **NOT-MEASURED** | NOT-MEASURED: (stills) word onsets taken from the spec's own word times (no --source-audio): not measured from any audio; items 5 and 6 compare each overlay with the spec's time for its words |
| 5 | Nothing lands before its words | PASS | chip 'Answered the question' lands 14.400: names no words in the spec, so it has no words to land after (by design; the audit judges its moment)<br>u 'not planning to run' first visible 14.633 vs 'not planning to run' (its own words) onset 14.620 (spec time, not measured): after by 0.01 s<br>u 'nowhere else to go' first visible 43.700 vs 'nowhere else to go' (its own words) onset 43.690 (spec time, not measured): after by 0.01 s<br>u 'I would look at that if they needed me' first visible 75.500 vs 'I would look at that if they needed me' (its own words) onset 75.470 (spec time, not measured): after by 0.03 s<br>chip 'Ducked the question' first visible 99.300 vs 'Well, I' (the answer's start) onset 88.473 (spec time, not measured): after by 10.83 s<br>u 'CEO of Raise Us' first visible 110.600 vs 'CEO of Raise Us' (its own words) onset 110.593 (spec time, not measured): after by 0.01 s |
| 6 | Underlines: right words, start/end on them, share | PASS | underlined 21 of 323 answer words = 7% (max 25%) |
| 7 | Chip-row: no same frame, no hiding, no covering | PASS | no two chip-row/note items land in one frame, none hidden and re-shown on camera, no overlay box overlaps another |
| 8 | Calls with their man, clear before the cut | PASS | no call badge in this cut |
| 9 | Needle (partial: only center-before-first-mark and step size; bounce and settle are judgment) | **FAIL** | Sherrill 17.92-23.04: needle swings 1.4 deg (10th to 90th percentile, min 4) while he talks; it looks dead on screen<br>Raskin 61.92-71.54: needle swings 3.8 deg (10th to 90th percentile, min 4) while he talks; it looks dead on screen<br>Raskin 73.10-81.39: needle swings 3.4 deg (10th to 90th percentile, min 4) while he talks; it looks dead on screen<br>Emanuel: needle within 7.4 deg of center before his first marked words at 43.690 (max 2) |
| 10 | Heat bars (partial: only peak-box riding and mark-heat ceilings; 'driven by rhetoric' is judgment) | PASS | SHERRILL peak box within 1 segment of the top lit segment in 96% of 201 frames (min 60%)<br>EMANUEL peak box within 1 segment of the top lit segment in 92% of 363 frames (min 60%)<br>RASKIN peak box within 1 segment of the top lit segment in 94% of 613 frames (min 60%)<br>RAIMONDO peak box within 1 segment of the top lit segment in 83% of 749 frames (min 60%) |
| 11 | Live heat equals card heat | **N/A** | N/A: kind C compilation: no report card, so no card heat to match the live heat against<br>(superseded by N/A) NOT-MEASURED: live heat readout or card heat value not found in the DOM (live {'Mikie Sherrill': '1.1', 'Rahm Emanuel': '1.7', 'Jamie Raskin': '1.2', 'Gina Raimondo': '1.6'}, card {}) |
| 13 | Spoken numbers equal the screen (partial: decimals, percentages and 'N of M' must be on screen; plain counting numbers are listed, not failed; see the row for what is not parsed) | **N/A** | N/A: kind C compilation: no narrator, so no spoken number to match (Max 2026-12-07, "No narrator for countdowns")<br>(superseded by N/A) NOT-MEASURED: no narration takes found, so no spoken number was read |
| 14 | Narration on its page, holds | **N/A** | N/A: kind C compilation: no narrator, so no narration pages to time<br>(superseded by N/A) NOT-MEASURED: no narration takes in the spec |
| 17 | Layout: safe box, clipping, overlap, touching (1080 and 320) | PASS | no text outside the safe box, clipped, overlapping, or touching (ink < 6 px; painted overlay boxes < 6 px) in 254 half-second frames at 1080 and on the 320 px phone render; text floor 24 px<br>phone render: 254 half-second frames rasterized at 320 px wide (device scale 320/1080); smallest text there 'ABC anchor' 5 px tall (24 px at 1080) at 50.00; 'ABC anchor' 5 px tall (24 px at 1080) at 50.50; 'ABC anchor' 5 px tall (24 px at 1080) at 51.00. Checklist 17 sets no size floor at 320, so these heights are listed for the audit; clipping, wash-out and touching at 320 are failed above when found |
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
| 33 | Footage-to-card switch | **NOT-MEASURED** | NOT-MEASURED: (stills) the dark-box scan and the footage-vs-overlay fade need the rendered video (the last item's full-opacity time is measured above from the DOM) |
| 34 | Dated notes no later than write time | **NOT-MEASURED** | NOT-MEASURED: no --package given<br>spec: 0 clock stamps, none later than its write time 2026-12-13 18:54 |
| 35 | Card scale labels >= 26 px; card text >= 24 px | PASS | card scale labels >= 26 px, card text >= 24 px |
| 36 | End card hold, music audible, fade <= 0.5 s | **NOT-MEASURED** | NOT-MEASURED: (stills) music over the end hold, its fade and the quiet before the end need the rendered mix (the hold after the last word is measured above) |
| 37 | Bed under the voice; gap swell | **NOT-MEASURED** | NOT-MEASURED: (stills) the bed under the voice and the gap swell need the rendered mix |
| 38 | Card column gutter >= 24 px | PASS | card column text >= 24 px apart |
| 39 | Item 34 on RULINGS.md | **NOT-MEASURED** | NOT-MEASURED: no RULINGS.md |
| 40 | Chips >= 0.3 s apart on their words | PASS | Sherrill chip row lands Answered the question 14.400<br>Raimondo chip row lands Ducked the question 99.300 |
| 41 | Header stays until its footage is gone | PASS | the question header stays until the footage is gone (123.600-124.367 checked; footage opacity from the DOM (stills)) |
| 42 |  | PASS | no initials on screen outside 25 known ones and spec.plain_words_ok [] (captions and quoted words not judged; the wording itself is still the audit's) |
| 43 |  | PASS | a header label is up whenever footage plays (0.00-124.20) |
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

- STILLS: no video. Template template-meter66k.html; opening 0.000 s = 0 frames; footage fade starts 123.800, cut 124.200, end card 123.800; the page timeline (127.000 s) stands in for the file length; narration takes sit at their spec times
- spelling list /root/.claude/hooks/american_spelling.py not found: British-spelling lint skipped

## Timing (seconds spent before each item's results were added; the slow items lead)

- item 1: 30.6 s
- item 17: 4.6 s
- item 48: 0.0 s
- item 10: 0.0 s
- item 9: 0.0 s
- item 45: 0.0 s
- item 11: 0.0 s
- item 5: 0.0 s
- item 34: 0.0 s
- item 25: 0.0 s
- item 43: 0.0 s
- item 7: 0.0 s
