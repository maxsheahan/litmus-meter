# Independent audit, v2: Leverette / Gallego Short (`/root/run/final.mp4`)

Audited 2026-12-09 against the same checklist and standard as `audit-v1.md`. Nothing in `/root/run` was modified except this file. No upload, no paid API, no git. Nobody listened to the audio; word findings are from Whisper small.en passes, RMS measurements and the Senate's rolling captions.

**Overall verdict: PASS** (no item is FAIL). Both v1 FAILs are fixed. Open notes are listed at the end; three words still carry "A HUMAN SHOULD LISTEN".

| # | Item | Result | Key evidence |
|---|---|---|---|
| 1 | Calls and counts vs `calls-3run.json`, window respected | PASS | `spec-v2.json` re-checked: 12 Leverette lines match text/call/score; 11 claims, 1 smaller, 0 bigger; all lines inside 1.00..125.07 |
| 2 | Caption words and speakers | PASS (notes) | The three v1 disagreements are now logged; clip 85.32 now shows "And since"; no unlogged Whisper disagreement remains; no wrong word in a scored line |
| 3 | Captions locked to audio | PASS | Audio sample-identical to v1 (offset 2.01 s); all 20 caption switches re-scanned on v2 frames, each within 0.03 s of `at` + 2.01; worst speech offset about 0.28 s |
| 4 | Cut points | PASS | Carried over (audio identical): in point -49 to -70 dB, out point -48 to -62 dB, "Mr." absent (correlation 0.018); v2 tail Whisper: "because we support border security." |
| 5 | Report-card fields, source and scope | PASS (notes) | `report` and `target` blocks unchanged in `spec-v2.json`; values re-matched to `verdict.json`; card frames pixel-identical to v1 |
| 6 | Loudness | PASS | Re-measured: -14.92 LUFS (`loudnorm`), -14.8 LUFS (`ebur128`), true peak -1.83 / -1.8 dBTP |
| 7 | Overflow and overlap | PASS (notes) | Only two time ranges differ from v1 (0 to 2.5 s, 87.25 to 95 s); both viewed at full resolution, no overlap; rest carried over |
| 7b | End-card tail | PASS | Re-run: `end_tail.py` PASS, tail 1.512 s, music -18.4 dBFS; audio identical to v1 |
| 8 | Names, titles, party | PASS, one CANNOT-VERIFY | Names and titles in `card.json` / `package.json` unchanged from v1; "CONTAINER Act" short title still not on the hearing page |
| + | Narration | PASS (note) | `vo-v1` unchanged; six lines audible at the same times, no overlap |
| + | `package.json` | PASS | "whole exchange, uncut" replaced; quotes match `spec-v2.json` captions; first line `https://litmustimes.com/`; no banned words |

## What I verified about the v2 changes

- **Spec.** `diff` of `spec-v1.json` and `spec-v2.json` (pretty-printed) shows exactly one changed line: the asker caption at clip 85.32, "So since" to "And since". No scored line, timing, report or target field changed.
- **Audio.** Decoded to 48 kHz mono, `final.mp4` and `final-v1.mp4` are sample-identical (max absolute difference 0.0, same length 155.691 s). Every audio measurement from v1 therefore holds; I still re-ran loudness, `end_tail.py` and the Whisper passes on v2.
- **Video.** Full comparison at 4 frames per second, 540x960: v2 differs from v1 only in 0.0 to 2.25 s (opening card) and 87.25 to 94.75 s (the changed caption). Spot checks at full resolution at 20, 145 and 153 s show zero differing pixels.
- **Scoring inputs.** `calls-3run.json`, `verdict.json`, `video-plan.json`, dial and readings files, `clip.wav` and `vo-v1` carry modification times of 16:14 to 16:24, before the v1 audit; I did not hash them in v1, so the carry-over rests on those times plus re-running the spec-to-calls and spec-to-verdict comparisons against `spec-v2.json`, which pass.

## 2. Caption words and speakers: PASS with notes

Whisper on v2 (whole file, default and beam 8 word level) gives the same text as on v1, as expected from identical audio.

| Clip s | Shown in v2 | Logged now? | Shown = majority? | Result |
|---|---|---|---|---|
| 73.45 (SCORED) | "And that's one thing that we're trying to, we would like" | Yes (new row) | Yes: "And that's" in 7 of 9 passes; "we're trying to" in all clean-clip passes | PASS with note; Senate captions read "THAT IS ONE THING WE WOULD LIKE" |
| 85.32 (asker) | "And since you have a lot of questions" | Yes (new row, "A HUMAN SHOULD LISTEN") | Yes, counting the stumble passes: "And since you have" in 4 of my passes and inside both stumble passes ("so since you and since you have"); "So since you have" in `w2.json` and, per the log, three builder interval passes I cannot re-run; "Since" in `clip.json` and the Senate captions | PASS with note; close call, a human should listen |
| 48.30 (asker) | "So if it does apply" | Yes (new row) | Yes | PASS with note |
| 50.2 (asker) | "believe in the tribal consultation" | Yes | Yes, about 6 to 4 | PASS with note |
| 30.0 / 33.0 (asker) | "Specifically to tribal land" | Yes | Yes | PASS with note |
| 47.7 (SCORED) | "get back to you." | Yes | Yes | PASS |
| 58.1 | (nothing) | Yes | n/a | PASS with note; "I will." heard by 3 passes just before a scored line |
| 90.0 (asker) | "be held, passed?" | Yes | no clear majority | PASS with note |
| 95.6 (asker) | "OK, you support ... actually don't know the scope and fallout" | Yes | Yes for "OK"; "actually" about half | PASS with note |
| 102.4 (asker) | "which you're dealing" | Yes | Yes | PASS |

- Scored lines: no Whisper pass disagrees with any shown word in a scored line except the logged items at 47.7 and 73.45.
- Speaker labels: unchanged and correct; the frame at final 90 shows RUBEN GALLEGO over the new "And since ..." caption.
- The log's new "33.0 (brief only)" row records that the scoring brief quotes the asker differently from the captions.
- Not logged, noted only: the Senate captions differ from the unanimous Whisper reading in scored lines at a few points ("SPONSOR" for "sponsors" at clip 111.5, "WILL BE REQUIRED" for "is going to be required", "ASK THE QUESTION" for "ask that question"). The checklist rule concerns Whisper disagreement, so these are not fails.

## 3. Caption lock: PASS

- Offset carried over: 2.01 s at 8 correlation points (audio identical).
- All 20 caption `at` times scanned on v2 frames: each caption appears 0.00 to 0.03 s after `at` + 2.00. The changed line appears at final 87.32 (expected 87.33).
- Speech-onset offsets are unchanged from v1: worst about 0.28 s early (Gallego's caption at clip 95.60 against his loud onset at 95.88); next 0.22 s early at clip 59.10.
- Crosstalk boundaries (clip 93.08, 95.60, 115.00) switch at final 95.11, 97.60 and 117.00.

## 7. Overflow and overlap: PASS with notes

- Opening card (v2): quote now ends "as well…”; the ellipsis and closing quote fit on the second line, clear of the attribution line.
- Changed caption (final 87.3 to 95.1): four lines, right edge about x 886, clear of the source line above and the meter panel below.
- All other frames are identical to v1, where no overlap or clipping was found. The two tight gaps noted in v1 (about 8 to 10 px) remain.

## package.json: PASS

- Replaced sentence: "The Short shows this part of the exchange with no internal cuts; the exchange goes on after it." Consistent with `spec.voice.cut_note` and the Senate captions.
- Reworded sentence: unclear words "are shown as the reading most machine passes gave, with false starts left out". Consistent with item 2.
- Title, recommended title option and `social_text` end the quote with "...". The four description quotes match the `spec-v2.json` captions word for word.
- "accurate", "calibrated", "unproven" appear nowhere in `spec-v2.json`, `package.json`, `card.json`, `vo-v1/lines.md` or `transcript-fixes.md`.

## Open notes (none is a FAIL)

- A human should listen at clip 58.1 ("I will." before a scored line), 85.3 ("So since" / "And since") and 90.0 ("held, passed").
- CANNOT-VERIFY from the reachable official pages: that S. 157's short title is "CONTAINER Act".
- The one "played it down" call rests on 2 of 3 runs; the "Made smaller" text is the Producer's paraphrase. Neither is said on screen.
- `precheck-v2.log` still warns the report card is too dense (88 words, 17.8 s still).
- Whisper hears narration line 2 in the mix as "one plated down, none plated up"; the clean `02.wav` is heard correctly.
- Title option 3 quotes "We still have some questions"; the caption is "So we still have some questions as well."
- Audio ends 77 ms before the video.
