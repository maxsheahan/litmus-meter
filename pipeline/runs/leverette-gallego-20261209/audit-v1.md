# Independent audit: Leverette / Gallego Short (`/root/run/final.mp4`)

Audited 2026-12-09. Auditor did not build the Short. Nothing in `/root/run` was modified except this file. No upload, no paid API, no git. Nobody listened to the audio (the auditor cannot hear); all word findings are from Whisper small.en passes, RMS measurements and the Senate's rolling captions.

**Overall verdict: FAIL** (item 2 fails; one further package finding below). Everything else measured PASS.

| # | Item | Result | Key evidence |
|---|---|---|---|
| 1 | Per-line calls and counts vs `calls-3run.json`, window respected | PASS | 12 Leverette lines match text/call/score one for one; 11 claims, 1 smaller, 0 bigger; all lines inside 1.00..125.07; frames show "1 of 11 played it down" |
| 2 | Caption words and speakers | **FAIL** | Three unlogged Whisper disagreements, one of them in a SCORED line (clip 73.45 "And that's ... we're trying to,"), one asker-side word that is neither logged nor the majority reading (clip 85.32 "So since") |
| 3 | Captions locked to audio | PASS | Clip-to-final offset measured 2.01 s (audio) / 2.00 to 2.03 s (caption frames); worst caption offset about 0.28 s |
| 4 | Cut points in silence, no next-speaker fragment | PASS | In point -49 to -56 dB, out point -48 to -62 dB; "Mr." segment correlation in final 0.018; Whisper of the tail hears no "Mr." |
| 5 | Report-card fields traced to source and scope | PASS (notes) | All fields trace; "Made smaller" is a Producer paraphrase and a 2-of-3-run call, neither said on screen |
| 6 | Loudness | PASS | -14.8 / -14.92 LUFS integrated, true peak -1.8 dBTP |
| 7 | Text overflow and overlap on frames | PASS (notes) | No overlap or clipping found on 47 frames; two tight gaps (about 8 to 10 px) |
| 7b | End-card music tail | PASS | `end_tail.py` PASS, tail 1.512 s, music -18.4 dBFS; independent: music -17 to -20 dBFS for about 0.85 s, then a 0.6 s fade |
| 8 | Names, titles, party labels vs official pages | PASS (one CANNOT-VERIFY) | Leverette title, Gallego D-AZ and committee membership, date, S. 157 all confirmed; the short title "CONTAINER Act" is not on the hearing page |
| + | Narration facts, audibility, no overlap | PASS (note) | Six lines audible, no overlaps; "played it down" is heard as "plated down" in the mix |
| + | `package.json` quotes, first line, banned words | **FAIL (one sentence)** | Quotes match captions, first line is `https://litmustimes.com/`, no banned words; but "The Short shows the whole exchange, uncut" is not true |

## Method

- Audio extracted from `final.mp4` and `clip.wav` to 16 kHz (Whisper) and 48 kHz mono (measurement).
- My Whisper small.en passes: `final.mp4` whole (with music bed); `clip.wav` whole (default settings, identical text to the builder's `transcripts/clip.json`, so not an independent reading); `clip.wav` from 0.5 s, beam 8, word level; interval passes at beam 5 and beam 8 on clip 29.5-37.5, 47.9-57.6, 57.6-66.1, 70.9-83.2, 71.2-76.5, 82.9-93.1, 85.0-90.7, 92.9-110, 109.8-121, 121-126.6; tail passes on final 120-128, 125.8-127.6, 126.3-127.5; word-level pass on final 127.3 to end; each `vo-v1/0N.wav` alone.
- Clip-to-final offset by cross-correlation at 8 points (clip 5, 20, 40, 60, 80, 95, 110, 123): 2.01 s every time, normalised peak 0.956 to 0.983. The stated "t + 2.0" holds.
- 47 frames extracted across the Short, plus a frame-difference scan of the caption region around 24 caption boundaries.

## 1. Calls and counts: PASS

- `spec-v1.json` Leverette lines (12) against `calls-3run.json` lines (12): text identical, call identical (smaller -> downplaying on line index 1 only, noclaim on index 0, straight on the other 10), score identical to the three-run median.
- `video-plan.json` lines equal the spec's Leverette captions exactly.
- Counts: claims 11, made_smaller 1, made_bigger 0. On-screen: running "1 of N played it down" reaching "1 of 11" (frames at final 127.2 and report card 131 to 151). Report card shows 11 dots, the first marked.
- Window: every line has `at` >= 1.00 and `until` <= 125.07 (last line ends 125.05); lines are ordered and do not overlap.
- Strict rule check: dial downplaying in 3 of 3 runs, readings shrink in 2 of 3 (`readings-1.json` says `shrinks: false`), so `runs_agree` 2 and `unanimous_smaller` 0. The call is valid under `combine3.py`'s strict rule but is not unanimous.

## 2. Caption words and speakers: FAIL

Speaker attribution: no caption carries the other speaker's words. Frames confirm RUBEN GALLEGO labels on the six asker captions (italic) and MITCHELL LEVERETTE on his; at the crosstalk points the label changes at clip 93.08, 95.60 and 115.00 as the spec says.

Words the passes disagree on:

| Clip s | Shown | Readings | Logged in `transcript-fixes.md`? | Shown = majority? | Result |
|---|---|---|---|---|---|
| 73.45 (SCORED, Leverette) | "And that's one thing" | "That's": `clip.json`/`clipw.json`; Senate captions "THAT IS". "And that's": `w2.json`, my final pass, my word-level pass, 4 interval passes | **No** | Yes | **FAIL** (unlogged disagreement in a scored line) |
| 74.4 (SCORED, Leverette) | "that we're trying to, we would like" | "we're trying to" missing from my final-mix pass and from the Senate captions; present in every clean-clip pass | **No** | Yes | **FAIL** (unlogged, scored line) |
| 85.32 (asker) | "So since you have a lot of questions" | "So since": `w2.json` only. "And since": my final pass, my word-level pass, both 85.0-90.7 interval passes. "Since": `clip.json`, Senate captions. Stumble forms: "since you and in since you have" / "so since you and since you have" (82.9-93.1 interval passes) | **No** | **No** (1 clean pass of 8) | **FAIL** (unlogged and not the majority reading) |
| 48.30 (asker) | "So if it does apply" | "If": `clip.json`, Senate captions. "So if": `w2.json`, my final pass, my word-level pass, my interval passes | **No** | Yes | FAIL as unlogged (trivial) |
| 50.2 (asker) | "believe in the tribal consultation" | Mine: "the" in 3 whole-clip passes, "in the" in 2 interval passes; builder logged "the" (1), "in the" (4) | Yes | Yes (about 6 to 4 with my passes) | PASS with note; closer than the log says |
| 30.0 / 33.0 (asker) | "Specifically to tribal land" | My final pass: "And specifically to"; others "Specifically to"; Senate "I'M SPECIFICALLY SPEAKING TO" | Yes | Yes | PASS with note |
| 47.7 (SCORED) | "get back to you." | "use" in `clip.json`; "you" elsewhere | Yes | Yes | PASS |
| 58.1 | (nothing) | "I will." / "I will --" in `clip.json` and both my 57.6-66.1 interval passes; absent in the others. RMS: a 0.4 s sound at clip 58.12-58.52, -24 to -35 dB | Yes | n/a | PASS with note; a human should listen, it precedes a scored line |
| 90.0 (asker) | "be held, passed?" | "held past" / "held pass" / "held, passed" | Yes | no clear majority | PASS with note |
| 95.6 (asker) | "OK, you support ... but you actually don't know the scope and fallout" | My passes: "Okay, ... actually ... follow-up" (final mix), "Okay. You support ... but you don't know" (word level), "Okay, ... actually ... fallout" (2 interval) | Yes | Yes for "OK"; "actually" about half | PASS with note; "follow-up" appears only in the music-mixed pass |
| 102.4 (asker) | "which you're dealing" | My interval passes: "which is you're" (2); whole-clip passes "which you're" | Yes | Yes | PASS |
| 111.5 (SCORED) | "the sponsors of this bill" | Whisper unanimous "sponsors"; Senate captions "SPONSOR" | No | Yes | Note only (Whisper passes agree) |

Other scored lines (indexes 0 to 6, 8 to 11): every Whisper pass agrees with the caption word for word apart from punctuation and case.

Also noted: the scoring brief in `video-plan.json` quotes the asker as "I'm specifically to tribal land" and "You support ... but you don't know", which differ from the captions. The log mentions this only for the second. Asker context, not scored.

Smallest fix: add four rows to `transcript-fixes.md` (clip 48.3 "So if", 73.45 "And that's", 74.4 "we're trying to,", 85.3 "So since") with the tallies above. For 85.32 the shown reading is not the majority, so either change the caption to "And since you have a lot of questions," (plurality of passes) and re-render, or have a human listen and record the decision. The scored text itself would not change, so no re-score is needed.

## 3. Captions locked to audio: PASS

Speech onsets measured by 10 ms and 20 ms RMS on `clip.wav`; final time = clip + 2.01.

| Line (clip `at`) | Speech onset (clip) | Offset | Caption appears on screen (final) | Expected (at + 2.01) |
|---|---|---|---|---|
| Gallego 1.22 | 1.25 | 0.03 early | by 3.35 | 3.23 |
| Leverette 12.57 | 12.57 | 0.00 | 14.60 | 14.58 |
| Leverette 16.88 | 16.89 | 0.01 early | 18.91 | 18.89 |
| Gallego 33.03 | 33.03 | 0.00 | 35.03 | 35.04 |
| Leverette 38.45 | 38.46 | 0.01 early | (frame at 41 shows it) | |
| Leverette 59.10 | 59.32 (a 40 ms blip at 59.10) | 0.22 early | 61.10 | 61.11 |
| Leverette 66.20 | 66.18 | 0.02 late | (frame at 68.5) | |
| Leverette 83.03 | 83.02 | 0.01 late | 85.03 | 85.04 |
| Gallego 85.32 | 85.34 | 0.02 early | 87.32 | 87.33 |
| Leverette 93.08 (crosstalk) | 93.06 | 0.02 late | 95.11 | 95.09 |
| Gallego 95.60 (crosstalk) | soft sound 95.40-95.70, loud onset 95.88 | up to 0.28 early | 97.60 | 97.61 |
| Leverette 109.93 | 109.98 | 0.05 early | 111.93 | 111.94 |
| Gallego 115.00 (crosstalk) | 115.00 (loud from 115.32) | 0.00 | 117.00 | 117.01 |
| Leverette 121.67 | 121.67 | 0.00 | 123.70 | 123.68 |

- Worst offset: about 0.28 s early (Gallego's caption at clip 95.60 against his loud onset at 95.88). Under the 0.5 s limit.
- Captions stay on screen until the next caption replaces them, so no caption disappears before its speech ends.
- Frames at final 95.0 / 95.3, 97.4 / 97.75 and 116.8 / 117.2 show the expected caption on each side of the three crosstalk boundaries.
- CANNOT-VERIFY by measurement: which speaker makes the soft sound at clip 95.40-95.70 and 115.00-115.30. Pitch does not separate the two voices (both median about 100 Hz). The Whisper word times put Leverette's "to" at 95.1-95.4 and "Okay" at 95.4.

## 4. Cut points: PASS

- In point clip 1.00: 5 ms RMS from 0.95 to 1.20 is -49 to -70 dB; "sovereignty" ends at 0.59; Gallego's "So" rises from 1.22.
- Out point clip 125.07: "security" decays by 125.00; 125.01 to 125.15 is -48 to -62 dB; Gallego's "Mr." onset at 125.155.
- Leakage test in `final.mp4`: clip 124.5-125.0 correlates 0.978 with the final; clip 125.15-125.6 ("Mr. Leverette") correlates 0.018; clip 125.6-126.4 0.057; clip 0.0-0.59 ("sovereignty") 0.092. The dropped material is absent.
- Whisper on final 125.8-127.6: "because we support border security." No "Mr.". The whole-file pass on the final truncates to "border..." but the isolated pass hears "security", so the word is present.

## 5. Report card: PASS with notes

| Field on screen | Value | Source | Scope |
|---|---|---|---|
| Style | "Admits uncertainty, promises to follow up" | `verdict.json` `style_name` (run 2 of three; the three runs gave three wordings) | whole answer |
| How heated | 1.1 Proportionate | `verdict.json` score 1.1, band (runs 1.1, 1.1, 1.2) | whole answer |
| Heat, part by part | 1.2 / 1 / 1 / 1 / 1.2 | `verdict.json` dims | whole answer |
| Played it down or up | 1 of 11 played it down | `calls-3run.json` | all 11 claims |
| Made smaller | "the concern that the bill reaches tribal land" | `spec.target.smaller`, scope line, from_at 16.88; reworded from `shrinks_what` "concern the bill lets structures onto tribal land" | one line |
| Faulty reasoning | None named | `verdict.json` fallacies [] | whole answer |
| His moves | Selective answer, "go on BLM lands that are adjacent" | line tag on spec line at 16.88, `move: selective_answer` in all three dial runs | one line |
| What he leaned on | 11 Reasoning, 0 Trust, 0 Emotion | per-line `appeal: logos` on 11 claims | all 11 claims |

- No field mixes scopes silently: "Made smaller" sits directly under "1 of 11 played it down" and refers to that one line.
- Note: the "Made smaller" wording is the Producer's paraphrase, not the meter's words; the spec says so, the screen does not.
- Note: the single "played it down" call rests on 2 of 3 runs (`unanimous_smaller` 0). Not shown on screen.
- Note: `line_stats.score` (per-line mean) is 1.2; the card shows only the whole-answer 1.1. Not mixed, but the two exist.
- Note: the builder's own `precheck.log` warns "CARD TOO DENSE: 88 words needs about 25.1 s, holds still 17.8 s". The card is on screen from about final 128 to 151.3 and complete from about 137.

## 6. Loudness: PASS

- `loudnorm`: input_i -14.92 LUFS, input_tp -1.83 dBTP, LRA 6.1.
- `ebur128=peak=true`: I -14.8 LUFS, true peak -1.8 dBFS.

## 7. Overflow and overlap: PASS with notes

- Opening card (0.1, 1.2, 2.4 s): quote, attribution and turn line clear of each other, text x about 65 to 810; no clipping.
- Captions, including the two longest (clip 73.45-82.98 at final 76, 80, 84.5; clip 95.6-102.38 at final 97.75, 99, 104.3): four lines each, right edge about x 886, clear of the meter panel.
- Report card (131 to 151.2) and end card (151.6, 153, 155, 155.7): no overlap or clipped text.
- Tight spots, not overlaps: on four-line captions the speaker label sits about 10 px under the source line; the "Selective answer" chip at final 20 sits about 8 px above the meter panel; from "1 of 10" the count wraps "played it down" to its own line inside the panel and still fits.
- The opening card and title end the quote with a full stop where the spoken sentence continues ("... as well, but I can go back ..."). Words are exact; the punctuation implies a completed sentence.

## 7b. End-card tail: PASS

- `end_tail.py`: `{"verdict": "PASS", "last_line_end_s": 154.255, "file_end_s": 155.767, "tail_s": 1.512, "tail_music_rms_dbfs": -18.4, "problems": []}`.
- Independent: narration ends about 154.25; music runs -17 to -20 dBFS until about 155.1, then fades over about 0.6 s to about -33 dBFS, last samples near zero. No abrupt cut, no dead silence.
- Note: the audio stream ends at 155.69 s, the video at 155.767 s (77 ms of no audio at the very end).

## 8. Names, titles, party: PASS, one CANNOT-VERIFY

- Hearing page (HTTP 200): "Wednesday, December 9, 2026 ... Witnesses Mr. Mitchell Leverette Eastern States State Director Bureau of Land Management". Matches on-screen name, `card.json` ("BLM official"), `package.json` and the brief.
- Hearing page: "S. 157, A bill to authorize certain States to take certain actions on certain Federal land to secure an international border of the United States ... (Ms. Blackburn)".
- Membership page lists "Ruben Gallego Arizona". `senators_cfm.xml`: "Gallego (D-AZ) Gallego Ruben D AZ". Matches "Sen. Ruben Gallego (D-Ariz.)".
- CANNOT-VERIFY from the reachable pages: that S. 157's short title is "CONTAINER Act". The hearing page gives only the long title. Gallego says "Container Act" in every Whisper pass and in the Senate captions, and the sponsor match (Blackburn; Gallego later says the sponsor "is from Tennessee") is consistent.

## Narration: PASS with note

- `vo-v1/lines.md` against the spec: style (line 1), 11 claims / 1 down / 0 up (line 2), `target.smaller` (line 3), one Selective answer (line 4), heat 1.1 (line 5), sign-off (line 6). No fact outside the spec. Line 1 adds "then", an ordering the style name does not state.
- In `final.mp4` the six lines are heard at 127.7, 132.1, 136.6, 141.0, 143.7 and 151.4; durations 4.16, 4.32, 4.08, 2.45, 6.59, 2.88 s give 0.25 s gaps between lines 1 to 5 and 1.1 s before line 6. The first line starts 0.55 s after the footage audio fades. No overlap.
- Note: both of my Whisper passes on the final mix hear line 2 as "one plated down, none plated up" (the clean `02.wav` is heard correctly as "played it down"). The "it" is hard to make out under the music.

## package.json: FAIL on one sentence

- First line of the description is `https://litmustimes.com/`. All four quoted passages and the title quote match the spec captions word for word. "accurate", "calibrated", "unproven" appear nowhere in the spec, package, card, narration, plan, verdict or fixes log.
- **FAIL**: "The Short shows the whole exchange, uncut." The footage has no internal cut, but the exchange continues past the out point: `spec.voice.cut_note` records the dropped "Mr. Leverette, have you ever seen what actually happens when you put containers on the border...", and the Senate captions carry on with "I HAVE NOT" / "NEITHER IS THE SPONSOR, SHE IS FROM TENNESSEE" through at least 1:09:40. Smallest fix: "The Short shows this part of the exchange with no internal cuts."
- Note: the description says the senator's hard-to-hear words "are shown as the transcripts' majority reading"; "So since" at clip 85.32 is not (item 2).
- Note: title option 3 quotes "We still have some questions"; the caption is "So we still have some questions as well." A trimmed quote with a capital added.
