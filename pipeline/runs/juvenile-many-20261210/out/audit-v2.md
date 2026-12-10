# Audit v2: "Same question, many answers" (LITMUS, Should the 12-year-old get adult punishment?)

Auditor: an independent subagent that did not build v1 or v2. Audited 2026-12-10.
Files audited:
- `out/final-v2.mp4` (132.267 s, 1080x1920, 30 fps)
- `out/spec-c-v2.json` and `spec-c-v1.json`
- `out/compile-report.json`, `segs.json`, `endscr/end.html`
- `pkg/package.json`
- the bed `litmus-reading-take3-straight-bd9a4700.mp3` and `pipeline/tools/mix-compilation.sh`

Scratch files (frames, raw PCM, scripts) are in `out/audit-work-v2/`.

Clock: final-v2 = v2-voice + 5.4 s. Cross-correlation of final.mp4 against final-v2.mp4 at 10, 30, 60, 90, 115 and 120 s gives r = 1.000 and lag 0.0000 s, so the tape is placed exactly as it was in v1. On the frames, the end screen starts at 125.267 s, one frame after the nominal 125.233 s, and runs to the end at 132.267 s.

| # | Item | Result |
|---|---|---|
| 1 | Mills caption now has "right?"; every other caption unchanged | PASS |
| 2 | Music under the whole video and on the end card, then a fade, with no loop restart | PASS |
| 3 | Segment numbers removed; card source and date labels correct; no overflow | PASS |
| 4 | End screen re-timed to 7.0 s; every element readable; no overlap | PASS (two notes) |
| 5 | Loudness -15 to -14 LUFS; true peak <= -1.5 dBTP | PASS (peak margin 0.04 dB) |
| 6 | Mills card role "Criminal defense attorney" | PASS |
| 7 | package.json meets the audit-v1 conditions | PASS (one fix needed before upload: `video_file`) |

---

## 1. Mills caption "right?": PASS

- **Spec:** `spec-c-v2.json` line 18 (s5-mills-c2, 91.0 to 97.0 s on the v2 clock) reads "But let's take a breath and acknowledge that children do childish things, right?".
- **Diff against v1:** I diffed `spec-c-v1.json` and `spec-c-v2.json` after pretty-printing both. That caption text is the only change inside `lines`. Every other line's text, speaker, `at`, `until`, call, tags and marks is byte-identical to v1. All the other diffs are in `slates` (cards: `num` set to null, `kind`/`label` added, the Mills role) and in the cards' `num` fields.
- **Frames:** I read final-v2 frames at 99.5, 101.9 and 102.3 s (`audit-work-v2/capsheet.png`). All three show "But let's take a breath and acknowledge / that children do childish things, right?" on two lines, inside the margins, under "DANTE MILLS CRIMINAL DEFENSE ATTORNEY". At 102.5 s the next caption ("And this law came about...") is up.
- **Audio lock:** RMS in 50 ms blocks on final-v2 puts "right?" at 102.25 to 102.40 s (-10.7 dB), followed by a dip at 102.40 (-21 dB) and then "And this" from 102.45. The caption switches at 102.4 s, so "right?" is on screen while it is spoken, and the switch falls in the gap.
- **Scoring:** the line is still scored "straight" with the same tag. The added word does not affect the downplay rule, which v1 found turns on the readings' `shrinks: false`. No re-score note is in the spec. This is a minor gap in the paper trail, not a defect.

## 2. Music: PASS

- **Why the loop cannot happen:** the bed is 132.36 s long (132.384 s per ffprobe), and the video is 132.267 s. The mixer cuts the bed with `atrim=0:$T` from t=0, so the `-stream_loop` wrap point (132.36 s) falls after the video ends.
- **How the bed was separated:** I subtracted `assembled-v2.mp4` from final-v2 (lag 239 samples, gain 0.940). The end screen in `assembled-v2` is silent, so the last 6 s of final-v2 are bed only.
- **Measured in the last 6 s** (100 ms blocks):
  - 126.3 to 130.4 s: the bed plays at -27 to -44 dBFS. The two dips to -51 (129.17 and 129.47) are rests inside the music.
  - Its residual correlates with the bed file at the same position: r = 0.999 at lag -0.005 s over 126 to 129 s.
  - 130.5 to 132.27 s: one continuous decay with no rise: -42, -44, -51, -54, -55, -56, -58, -64 (131.27), -70, -71, -76, -80, -83, -91, -98, then -114 dBFS in the last block (132.17).
  - That decay is the bed file's own ending (in the file: -32 at 130.6, -41 at 131.1, -52 at 131.4, -65 at 132.1), with the mixer's 0.8 s fade from 131.47 s on top.
- **No return of the opening:** the last 1.5 s of final-v2 correlates with the bed's first 3 s at no more than |r| = 0.13, and that tail is below -55 dBFS anyway.
- **Whole video:** the bed runs at -32.6 to -36.8 dBFS per 10 s from 0 to 130 s. It is also present in the first second (-30.5 dBFS).
  - Lowest 1 s window before the end card: -41.8 dBFS at 7.5 s, under Trump's voice. That is sidechain ducking plus subtraction error, not a gap.
- **On the end card:** the music plays at full bed level for about 5.2 s (125.27 to about 130.5 s), then fades out over the last about 1.7 s.

## 3. Segment numbers removed; card labels: PASS

- **Headers:** no number badges. I read frames at 8, 22, 33, 45, 72 and 100 s (`audit-work-v2/hdrs.png`). Each header is the speaker label, the question and the LITMUS mark, with no number. All `num` fields in `slates` are null in the spec.
- **Cards:** I read frames at 15.3, 28.5, 63.7, 89.5 and 123.9 s (`audit-work-v2/cards.png`). The labels are checked against `segs.json` below.

  | Card | Label on frame | segs.json credit | segs.json occasion | Verdict |
  |---|---|---|---|---|
  | Trump | FOX NEWS · DEC. 7 | Fox News | Kennedy Center Honors red carpet · Dec. 7, 2026 | Match (date is the remark's date; Fox aired it Dec. 8 per source_line) |
  | Fleischer | FOX NEWS · DEC. 8 | Fox News | Fox News · Dec. 8, 2026 | Match |
  | Grasso | CNN · DEC. 9 | CNN, Anderson Cooper 360 | CNN, Anderson Cooper 360 · Dec. 9, 2026 | Match (show name shortened) |
  | Gonzalez | FOX 5 NEW YORK · DEC. 7 | FOX 5 New York | Brooklyn DA news conference · Dec. 7, 2026 | Match |
  | Mills | FOX 5 NEW YORK · DEC. 3 | FOX 5 New York | FOX 5 New York · Dec. 3, 2026 | Match |

- **Overflow:** none. Every label, name, role, count, stamp and line sits inside the card column. Trump's "why" line wraps to two lines ("...bigger / price.") cleanly.
- **Other v2 frames** (intro at 2.6 and 5.0 s, segments at 20, 50, 80 and 118 s; `audit-work-v2/gen.png`) show no new overlap.

## 4. End screen, 7.0 s: PASS (two notes)

- **How I timed it:** the timings come from `end.html` (`S={T:0,E:4.3,end:7.0}`), anchored to the measured cut at 125.267 s. I checked them against frames at end-screen t = 1.9, 2.6, 3.0, 4.05, 4.2, 4.4, 5.5, 6.05 and 6.5 s and the last frame (`endA.png`, `endB.png`). For the end-card items, I also used frame differencing (`urlchk2.py`).

  | Element | Fully shown | Time on screen |
  |---|---|---|
  | Stamps (YES, YES, YES, DUCKED, NO) | slams end 1.05 / 1.25 / 1.45 / 1.65 / 1.85 s; scene fades 4.1 to 4.3 s | 3.05 s down to 2.25 s (the NO stamp) |
  | Payoff "THREE YES. ONE NO. ONE DUCKED." | 2.52 s to 4.1 s | about 1.6 s |
  | Dated line "Said in public Dec. 3 to 9, ..." | 2.75 s to 4.1 s | about 1.35 s (1.40 s measured), plus a 0.3 s fade-in |
  | "READ THE FULL STORY" | 130.767 s to the end | 1.50 s (measured) |
  | "litmustimes.com", complete and underlined | 131.267 s to the end | 1.00 s (measured); typed on from 5.55 s |

- **Overlap:** none. The tally scene is gone (fully faded by 4.3 s) before the card's first word lands (4.75 s). In each scene, the rows, payoff and dated line are separate.
- **Note a:** the dated line is 16 words held for about 1.35 s. That meets the "about 1 s" bar, but it is the tightest read on the screen. The URL also sits exactly at 1.0 s.
- **Note b:** the credit line ("Video: Fox News, CNN, FOX 5 New York, Dec. 3 to 9, 2026. Scored by the LITMUS meter on Dec. 10.") is fully shown for only 0.67 s. It was not in the required list, and the same credits are in the description.

## 5. Loudness and true peak: PASS

- **Integrated loudness:** -14.6 LUFS (ebur128); -14.61 (loudnorm analysis).
- **True peak:** -1.54 dBTP (loudnorm analysis, and astats at 192 kHz: -1.5407 dB). ebur128 rounds it to -1.5.
- **Margin:** 0.04 dB under the limit. The cause is `alimiter limit=0.83` (-1.6 dBFS sample peak) running after `GAIN=-0.5`. Any later re-encode could push it over, so do not transcode before upload.
- **LRA:** 10.0 LU (ebur128).

## 6. Mills card role: PASS

- The card at 123.9 s reads "DANTE MILLS / CRIMINAL DEFENSE ATTORNEY".
- His name line under the footage reads "DANTE MILLS CRIMINAL DEFENSE ATTORNEY".
- The end screen row reads "Criminal defense attorney".
- The spec `slates[4].role` is "Criminal defense attorney". All agree, and match FOX 5's description per audit v1.

## 7. package.json: PASS (one fix before upload)

- **"Asked":** the only occurrence is "Trump and Fleischer are not shown being asked; they said it on camera." That is the required disclosure, not a claim. The title, title_options and social_text do not use "asked".
- **Quotes:** I checked every quoted span against that speaker's joined captions in `spec-c-v2.json`, after normalizing case and punctuation and splitting on "..." (`audit-work-v2/quotes.py`). All match:
  - Trump
  - Fleischer
  - Cooper
  - Grasso (2 pieces)
  - Reporter (2 pieces)
  - Gonzalez (2 pieces)
  - Mills (2 pieces; includes "things, right?")

  Three quotes drop a lead-in word without an ellipsis and capitalize the next word:
  - Reporter: drops "I mean,"
  - Mills: drops "But"
  - Gonzalez: "...We need": the caption has "but we need"

  These are standard quoting practice and are word for word otherwise.
- **Calls and counts against compile-report.json:**

  | Speaker | Description | Compile report | Result |
  |---|---|---|---|
  | Trump | "4 of 4 claims played it up" | played up, 4 claims, up 4 | Match |
  | Fleischer | "2 of 2 claims played it up" | played up, 2 claims, up 2 | Match |
  | Grasso | "Answered, 2 of 2 claims straight" | answered, 2 claims, 0 up, 0 down | Match |
  | Gonzalez | "Ducked" | ducked, ducked 1 | Match |
  | Mills | "8 of 8 claims straight" | answered, 8 claims, 0 up, 0 down | Match |

  The social text "3 of 5 said yes, 1 said no, 1 ducked" matches the end screen.
- **Title:** "Should the 12-year-old face adult punishment? Trump, Fleischer, Grasso, Gonzalez, Mills answer" (94 chars, under YouTube's 100). It names all five.
- **Fix before upload:** `"video_file": "final.mp4"` still points at the v1 render, which has the dropped "right?" and the looping music. It must be `final-v2.mp4`.
- **Advisory (from audit v1, not a condition):** the Fleischer quote includes the disputed "yeah,". It matches the caption, so it passes the word-for-word test.

## Notes outside the items

- `out/full-check-v2/run.log` is empty (0 bytes), as `full-check-v1/run.log` was. I found no evidence that the step 10 full machine check on final-v2 ran or exited 0.
- `compile-report.json` (22:53) predates v2. Its `num` fields and `total_seconds` 125.93 are v1-era. Calls and counts are unaffected.
- Header labels on segments 3 and 4 still read "ANDERSON COOPER" or "REPORTER" while Grasso or Gonzalez answers. This style note from audit v1 is unchanged and is not graded.

GATE: PASS (all seven items pass; before upload, change pkg/package.json `video_file` from "final.mp4" to "final-v2.mp4". True peak passes by only 0.04 dB, so upload final-v2.mp4 without re-encoding)
