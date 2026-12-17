# Audit v2: final.mp4 rebuild, items 2 and 3 only

Independent audit. No file changed except this report (scratch files only in the session scratchpad). final.mp4 is 1080x1920, 30 fps, 150.067 s; final second = 5.3 + clip second.

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 2 | Caption words (line 10 of the answer = lines[17]) | PASS | spec-v1.json lines[17].text = "As part of that clearance, he should have just been disclosing all of this information, which he did not do." (at 64.38, until 70.41). Frame of final.mp4 at 72.2 s, crop y 880 to 1140: "ROBERT GARCIA / As part of that clearance, he should have just / been disclosing" (word-by-word reveal, "just" on screen). Frame at 75.62 s shows the last page "he did not do." Compared with v2-audited/spec-v1.json: 29 lines in both; the text of all 29 lines is identical; only timings differ (lines 3, 4, 6, 9, 10, 17, 25, 27: at/until). No other top-level key differs except `target` (not caption text). words.json has 332 words = 332 caption tokens, in order. |
| 3 | Captions locked to audio | PASS (no measurable word more than 0.3 s off; 2 notes) | 10 ms RMS envelope of clip.wav (16 kHz mono), threshold -38 dBFS, onset = first loud frame after 80 ms or more of quiet. Offsets below are words.json start minus measured onset. Largest measurable offset: +0.27 s ("all" in "at all", see note). Picture check on four line starts: all absent 0.10 s before, present 0.10 s after. |

## Item 3 measurements (clip seconds; offset = words.json start minus onset)

First word of each caption line:

| Line | Word | words.json | Onset | Offset | Note |
|---|---|---|---|---|---|
| 0 | Congressman | 0.57 | 0.57 | 0.00 | |
| 1 | I (was saying) | 4.09 | CANNOT-MEASURE | n/a | only 60 ms of quiet before it (4.03 to 4.08); loud frame starts 4.09 |
| 2 | The (Chinese) | 9.65 | 9.65 | 0.00 | 0.54 s pause before |
| 3 | And (that's) | 16.46 | 16.46 | 0.00 | |
| 4 | 260 | 21.35 | 21.35 | 0.00 | a 40 ms burst at 21.20 precedes it; against that, +0.15 |
| 5 | This (is a guy) | 25.96 | CANNOT-MEASURE | n/a | 50 ms of quiet before (25.91 to 25.95); loud frame at 25.96; next qualified onset 26.08 (-0.12) |
| 6 | That's | 27.88 | 27.88 | 0.00 | |
| 7 | At | 30.06 | 30.06 | 0.00 | |
| 8 | Absolutely | 35.20 | 35.19 | +0.01 | |
| 9 | I (mean) | 36.38 | 36.36 | +0.02 | |
| 10 | This (is a national security crisis) | 38.75 | 38.75 | 0.00 | 0.58 s pause before |
| 11 | This (has serious) | 41.90 | 41.90 | 0.00 | |
| 12 | And (let's) | 47.42 | 47.42 | 0.00 | |
| 13 | We (have someone) | 49.26 | 49.26 | 0.00 | |
| 14 | He (was having) | 54.78 | 54.78 | 0.00 | |
| 15 | And (it's something) | 59.44 | 59.44 | 0.00 | |
| 16 | He (had) | 62.04 | 62.04 | 0.00 | |
| 17 | As (part of that clearance) | 64.38 | 64.38 | 0.00 | 0.49 s pause before |
| 18 | And (so the questions) | 70.41 | CANNOT-MEASURE | n/a | 60 ms dip before (70.34 to 70.39); loud frame at 70.40. Nearest qualified onsets are 69.98 (0.29 s pause before) and 71.21. See note 2. |
| 19 | The (investigations) | 74.22 | 74.22 | 0.00 | |
| 20 | And (what's the most) | 76.41 | CANNOT-MEASURE | n/a | 50 ms dip before (76.35 to 76.39); loud frame at 76.40 |
| 21 | He (and his family) | 82.52 | 82.52 | 0.00 | |
| 22 | and (they are the ones) | 85.41 | 85.41 | 0.00 | |
| 23 | J (J.D.) | 91.25 | 91.25 | 0.00 | |
| 24 | This (is someone) | 93.81 | 93.81 | 0.00 | |
| 25 | and (we should be) | 99.41 | 99.41 | 0.00 | |
| 26 | We (have no idea exactly) | 101.88 | 101.88 | 0.00 | |
| 27 | We (have no idea what) | 106.15 | 106.15 | 0.00 | |
| 28 | So (a lot of questions) | 111.77 | 111.72 | +0.05 | |

Named words:

| Word | words.json | Onset | Offset | Note |
|---|---|---|---|---|
| Chinese | 9.75 | CANNOT-MEASURE | n/a | no pause after "The" (9.65); continuous speech |
| 260 | 21.35 | 21.35 | 0.00 | (+0.15 against the 21.20 burst) |
| which (he did not do) | 68.68 | 68.67 | +0.01 | 0.41 s pause before |
| first "not" (from, not just) | 109.16 | 109.15 | +0.01 | "from," 108.57 vs onset 108.57 |
| Absolutely | 35.20 | 35.19 | +0.01 | |
| he (should not be running) | 36.74 | CANNOT-MEASURE | n/a | no pause before; a level rise at 36.73 |
| all (at all) | 38.14 | 37.87 | +0.27 | within limit; see note 1 |
| This (is a national security crisis) | 38.75 | 38.75 | 0.00 | |

25 line starts and 5 named words measurable; none more than 0.3 s off. 4 line starts and 2 named words CANNOT-MEASURE.

Picture check (final.mp4, crop y 880 to 1140, frame 0.10 s before and after 5.3 + start):

| Line start | Final time | Before | After |
|---|---|---|---|
| "As part of that clearance" (clip 64.38) | 69.68 | "He had a national security clearance." (previous line; "As" absent) | "As" |
| "The Chinese government" (clip 9.65) | 14.95 | "I was saying one thing in Will's reporting there, basic but so important to think about." ("The" absent) | "The" |
| "This is someone" (clip 93.81) | 99.11 | "Vance calling into the board meeting." | "This" |
| "This is a national security crisis" (clip 38.75) | 44.05 | "I mean, he should not be running the company at all." | "This" |

## FAILs to fix

None.

## Notes (not FAILs)

1. "all" in "at all" (words.json 38.14): the only qualified onset near it is 37.87 (110 ms quiet before), and the phrase's sound ends at 38.17, so "all" appears about 30 ms before the voice stops. It is late by somewhere between 0.14 and 0.27 s; inside the limit. Moving "at" to about 37.87 and "all" to about 37.97 would sit on the sound.
2. Line 18 "And so the questions" (70.41): not measurable by the pause rule. The envelope shows bursts at 69.98 to 70.08, 70.11 to 70.29, 70.40 to 70.48, 70.61 to 70.74, then quiet until 71.21. words.json reads these as "not", "do", "And", "so". If "And" were instead the 69.98 burst, the caption would be 0.43 s late; I had no speech recognizer in this session to settle it, so check by ear at clip 69.9 to 70.8 (final 75.2 to 76.1).
3. Previous caption lines stay on screen through the pause until the next line's first word (seen in all four before-frames); not a sync fault.
