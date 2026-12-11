# Audit v3: "Same question, many answers" (LITMUS, Should the 12-year-old get adult punishment?)

Auditor: an independent subagent that did not build v1, v2 or v3. Audited 2026-12-11.
Files audited: `out/final-v3.mp4` (132.033 s, 1080x1920, 30 fps, AAC 48 kHz), `out/spec-c-v3.json` (v3-voice clock; final = +5.4 s), `out/compile-report.json`, `manifest.json`, `seg-gonzalez/clip.mp4` and `clip-orig.mp4`, `seg-mills/` (clip, calls-3run, readings-1..3, duck-out, verdict), `seg-mills-v2bak/`, `src/f5-fmc-dwf9mrtjoy4vbz5m.mp4`, `pkg/package.json`, `endscr/end.html`, `intro/intro.html`, the music bed.
Scratch (scripts, frames, sheets): `out/audit-work-v3/`.

Clock used below: final-v3 time unless marked "clip" (seconds into that segment's clip.mp4) or "src".

| # | Item | Result |
|---|---|---|
| A | Gonzalez: picture keeps moving; zoom smooth; face in frame | **FAIL** (zoom is smooth and keeps the face, but is too slow to see; the stalls still read) |
| B | Mills: clean start, ends on his own sentence, no anchor fragment, captions word for word | PASS (one note: a repeated "let's" is not in the caption) |
| C | Mills rescore matches data; call defensible; card, end screen, description agree | **FAIL** (all three agree with the data; the opening card's Mills gauge is stale) |
| D | Three re-timed underlines start within about 0.25 s of the first word, never early | **FAIL** (Grasso passes; Fleischer and Mills land about 0.3 to 0.37 s late) |
| E | Step 11 items 1 to 10 on the whole of v3 | PASS on all 10 (notes on 3, 7, 8 and 10) |
| F | package.json quotes word for word; counts match compile-report | PASS |

---

## A. Gonzalez push-in: FAIL

**What the source does.** I differenced consecutive frames of `clip-orig.mp4` at 320x180. 577 of 684 frame pairs are identical, so the picture is still 84% of the time. The holds last 38 to 64 frames (1.3 to 2.1 s) and start at clip 1.77, 4.70, 6.03, 8.63, 11.63, 13.73, 15.97, 19.0 and 21.0 s. That is worse than "about 1 s in every 2.5 s".

**The zoom is there, and it is clean.**
- I fitted a centered scale of the original onto each new frame by brute-force MSE (`scalefit.py`). The results were 1.0025 at 0.2 s, 1.010 at 3 s, 1.0225 at 6.5 s, 1.030 at 9 s, 1.035 at 11.4 s, 1.045 at 14 s, 1.050 at 16.5 s, 1.060 at 19.5 s, 1.0675 at 21.5 s and 1.070 at 22.7 s. That is a linear 1.00 to 1.07 about the frame center.
- **No jitter.** Phase correlation inside each held span (`zoom2.py`) puts the zoom center within ±1.5 px over each 2 s span. Residuals from a linear fit are ≤0.6 px, and no frame jumps back.
- **Face in frame.** The audio is bit-identical to the original (same MD5). Frames at 64, 72 and 80.5 s (`g-final3.png`) show his whole face in the box at every point. At the end, the top of his hair reaches the box edge.

**It still reads as stalled.**
- **Too slow to see.** The footage box in the final is about 828x426 px. A 7% push over 22.8 s moves each edge about 1.3 px/s, which is 0.04 px per frame. On a phone at reading distance, that is roughly 1 arcmin/s, at or below the threshold for seeing motion.
- **Box differences against the other speakers** (mean absolute luma difference between frames, inside the footage box):

  | Speaker | Median diff | Frames under 0.3 |
  |---|---|---|
  | Fleischer | 2.67 | 2% |
  | Grasso | 0.94 | 0% |
  | Mills | 1.01 | 0% |
  | Gonzalez | 0.16 | 82% |

- **Looking at the frames:** `freeze-sheet.png` shows six frames from 69.15 to 71.4 s, covering clip 6.1 to 8.3 s. His head, mouth and hands are in the same position in all six while he keeps talking. The push-in cannot be seen from frame to frame.
- **Suggested fix:** use motion that can be seen during the holds. Options:
  - Blend or interpolate between the held source frames (for example `minterpolate=mi_mode=blend`, or a crossfade into each new source frame).
  - Push much harder (about 1.0 to 1.2) with a slow pan.
  - Cover the longest holds (6.0 to 8.2 s and 16.0 to 18.1 s, clip clock) with a still-photo treatment that is honest about the freeze.

## B. Mills clip: PASS (one note)

- **The end is clean.**
  - The source has his "...childish mistakes." ending at about src 105.45 s. The dip that follows runs -47 to -50 dB from 105.50 to 105.63.
  - The anchor starts at src 105.64 (-37 dB, then -17 dB at 105.66). Whisper on src 105.62 to 108.5 hears "But wait. Wait. Wait..."
  - The out point is 105.60, 40 ms before the anchor. The clip's last 10 ms are at -77 to -98 dB after the 40 ms fade.
  - Whisper on final 88.0 to 125.5 ends on "they're going to make childish mistakes." with nothing after it. From 123.0 to 123.3 s the final is at the bed level (-31 to -36 dB) with no burst.
- **The start is clean.** In point src 70.715, inside the pause after "...throw these kids in jail and do that." (-56 dB). His "But" starts at src 70.77 (clip 0.06), 55 ms after the in point. Whisper on clip 0 to 0.75 hears only "but".
- **Captions against audio.** Whisper on the final hears:

  > But, let's take a breath and acknowledge that children do childish things, right? / And this law came about when the study happened and it was discovered that charging children as adults does not help anything. / It is not effective at all. / It does not help the child, it does not help the system, it does not rehabilitate them. / There is no benefit to charging a 12 year old as an adult. / A 12 year old is a child that does not comprehend and process things the way they should and they're going to make childish mistakes.

  That matches the eight caption units word for word, including "right?".
- **Timing.** The first caption is on at 88.26, and his voice starts at 88.29. The last caption is off at 123.08, and his voice ends at 123.08.
- **Note:** he says "But let's, let's take a breath". Whisper on clip 0.5 to 1.8 s and on 0.9 to 2.2 s hears "Let's let's take a…". The RMS shows two separate "let's" bursts, at clip 0.88 and 1.18 s. The caption and the description have one "let's". That is a clean-verbatim drop of a stutter and changes no meaning. Read strictly, the caption is one word short. Adding the second "let's" is an optional fix.

## C. Mills rescore: FAIL (stale opening card only)

**The calls match the data.**
- `calls-3run.json`: 8 claims, 2 made smaller (lines 0 and 7, all 3 runs agree), 0 made bigger.
- `readings-1..3.json`: mills-1 and mills-8 have `shrinks: true` in all three runs. The `shrinks_what` wording differs between runs, but every run names the beating. All other lines are `false`.
- **Duck reading** (`duck-out/ducks.json`): mills-1 and mills-8 are "aside"; mills-2 to mills-7 are "answers"; nothing ducked. So the call is "answered".
- `compile-report.json` seg 5 agrees: answered, claims 8, down 2, up 0, ducked 0, key_line "There is no benefit to charging a 12-year-old as an adult."
- In the spec, c1 and c8 are `call: "downplaying"` and the other six are "straight".

**Is "played it down" defensible? My view: yes, but it is a close call.**
- **The rule** (`server/readings.ts`) needs two things. First, a failure, harm or charge "on the speaker's own side". Second, the line offers an excuse or reassurance about that very thing.
- **The second half clearly holds** for both lines. "Children do childish things, right?" and "they're going to make childish mistakes" recast a violent beating as childishness. They are textbook mitigating excuses.
- **The first half is the stretch.** Mills is a criminal defense attorney commenting on air. He is not the boy's lawyer. The charge belongs to "his side" only in the sense that his argument defends the accused child. I accept that reading for a defense-advocacy segment, and "played it down" is what a reasonable viewer would say he did.
- **The flag for Max:** the same line, "children do childish things, right?", was read `shrinks: false` in all 3 v2 runs (`seg-mills-v2bak/readings-*.json`). It is `true` in all 3 v3 runs. The words are the same. The only change is that the v2 cut opened with "But it's easy for us to then jump in here and say, oh wait, we have to throw these kids in jail", and v3 drops that line. So the call depends on where the clip is cut, not only on the line. It does not change the segment call: he answered, and No.
- **verdict.json** says "frames a deadly beating". The cut note says this was recorded Dec. 3, while the victim was still alive. That is the meter's after-the-fact wording, it is not on screen, and it is not graded.

**Where the call shows up:**

| Place | What it shows | Agrees with data? |
|---|---|---|
| Verdict card (frames 123.2 to 124.97) | FOX 5 NEW YORK · DEC. 3 / DANTE MILLS / CRIMINAL DEFENSE ATTORNEY / ANSWERED / "No: adult charges don't help a child." | Yes. Like Grasso's, an "answered" card carries no count row, which is the format. |
| End screen (frames 127.0, 128.8) | "MILLS / Criminal defense attorney / NO" | Yes |
| In-segment gauge (122.9) | Needle about 35° toward DOWN; box reads "PLAYED IT DOWN" | Yes |
| Description | "LITMUS: No. Answered; 2 of 8 claims played it down ("childish things", "childish mistakes"), 6 straight." | Yes |

**FAIL: the opening card is stale.**
- `intro/intro.html` was built Dec 10 at 22:57, in the v1 era. It sets the needle angles `A=[50,50,0,0,0]`.
- So at 5.2 s the MILLS gauge points straight up ("straight"), the same as Grasso and Gonzalez (`sheet1.png`, top right).
- The v3 data says 2 of 8 played it down, and his own segment's gauge ends pointing toward DOWN. The opening card now contradicts the rescore.
- **Fix:** re-render the intro with Mills's needle set to the same down angle his segment ends on.

## D. Re-timed underlines: FAIL (Grasso PASS; Fleischer and Mills late)

**How I measured.**
- **Audio onsets:** RMS in 10 to 20 ms blocks on each segment's clip. Each boundary was confirmed by running Whisper on short excerpts, padded with 0.5 s of silence, that start or stop either side of the candidate onset.
- **On screen:** the first frame showing underline pixels, from frames at 1-frame steps (`ul-fleischer.png`, `ul-gm.png`).
- In all three, the first pixels appear about 0.05 s after `at0` (the sweep's first frame).

| Underline | `at0` (final) | First pixels | First word onset (measured) | Lag | Result |
|---|---|---|---|---|---|
| Grasso "adult court" | 60.217 | 60.267 | "adult" at clip 31.70 = **60.267** | 0.00 s | PASS |
| Fleischer "a pipe dream" | 18.867 | 18.93 | "a" at clip about 2.50 to 2.52 = **18.57 to 18.59** | about +0.34 s | FAIL |
| Mills "no benefit" | 110.90 | 110.967 | "no" at clip about 22.38 to 22.42 = **110.58 to 110.62** | about +0.35 s | FAIL |

**Grasso: evidence.** Whisper on clip 31.45 to 32.3 hears "to adult court"; from 31.66 it hears "Adult court." The "adult" burst starts at 31.70 (-14.8 dB).

**Fleischer: evidence.**
- Whisper on clip 1.3 to 2.44 hears "form", and on 2.44 to 3.6 it hears "It's a pipe dream." So "it's a" is 2.46 to 2.60. The "a" burst is 2.52 to 2.60 (-24 dB). Then comes a pause (-57 to -62 dB) and "pipe" at 2.96.
- The underline starts in that pause, about 0.1 s before "pipe".
- v2 had this mark at clip 2.50 (v2 `at0` 13.867 minus offset 11.367), which was already on the "a". v3 moved it 0.3 s later.

**Mills: evidence.**
- Whisper on 22.0 to 22.37 hears "There's". On 22.0 to 22.59 it hears "There is no". On 22.37 to 23.3 it hears "No benefits", and on 22.59 to 23.3 it hears "Benefit."
- So "no" starts at about 22.38 to 22.42. The underline starts at the onset of "benefit" (22.72).

**Neither underline appears before its words.** Both start late.

**Fix:** set Fleischer `at0` to 13.17 (v3 clock; clip 2.50) and Mills `at0` to 105.18 (v3 clock; clip 22.38).

## E. Step 11, items 1 to 10, on the whole of v3

1. **Calls and counts match `calls-3run.json` and the duck readings, inside the windows: PASS.**
   - Mills is as in C.
   - Segments 1 to 4 are unchanged from v2. I diffed spec-c-v2 against spec-c-v3: every non-Mills line differs only by the expected constant clock shift (Fleischer -0.70, Grasso -1.40, Gonzalez -2.10). The only other changes are the three underline marks.
   - Windows: Trump 0 to 8.367, Fleischer 0 to 10.2, Grasso 0 to 32.2, Gonzalez 0 to 22.833, Mills 0 to 34.885. Every scored line falls inside its window.
2. **Caption words and speakers match the transcripts; no caption sits under another person's name line: PASS.**
   - Mills is as in B, including the "let's" note.
   - The other segments are unchanged from v2, which v1 and v2 passed.
   - Name lines on the frames I sampled are correct: Reporter and then Gonzalez at 64 and 72 s; Mills at 123.0 s.
3. **Captions locked to the audio: PASS.** Offsets at each segment's first and last line, final clock, caption minus voice:

   | Segment | First line | Last line |
   |---|---|---|
   | Trump | -0.02 | -0.05 |
   | Fleischer | 0.00 | +0.03 |
   | Grasso (Cooper first) | +0.05 | 0.00 |
   | Gonzalez (reporter first) | -0.01 | -0.04 |
   | Mills | -0.03 | 0.00 |

   - **Fleischer first line:** his speech starts at clip 0.36, which is where the caption sits. The level detector first fired at the card transition, not at his voice.
   - There is no constant slip from one segment to the next.
4. **Every cut in silence; no fragment of another speaker in the first or last 0.3 s: PASS.**
   - The Mills in and out points are as in B. The margin is tight: 40 ms to the anchor's "But wait".
   - The Gonzalez clip's audio is bit-identical to the original. His cut is unchanged from v2.
5. **The set is honest: PASS.** Unchanged from the v1 ruling. Mills still answers the shared question; his key line is "There is no benefit to charging a 12-year-old as an adult." The anchor's question was already off-screen in v2.
6. **Balance: PASS (reported, not graded).**
   - Networks: 4 of 5 clips are Fox-owned (Fox News: Trump, Fleischer; FOX 5 New York: Gonzalez, Mills). 1 is CNN (Grasso).
   - Positions on the end screen: 3 yes (Trump, Fleischer, Grasso), 1 no (Mills), 1 ducked (Gonzalez).
7. **Loudness and true peak: PASS.**
   - **Integrated:** -14.1 LUFS by ebur128, -14.17 by loudnorm.
   - **True peak:** -1.51 dBTP by loudnorm. astats at 192 kHz gives -1.507 dB.
   - **The margin is 0.007 dB.** Upload final-v3.mp4 as is. Do not re-encode or re-limit.
   - **LRA:** 6.8 LU.
   - **Per segment (integrated):** Trump -14.0, Fleischer -13.9, Cooper -14.6, Grasso -13.9, reporter -14.2, Gonzalez -14.6, Mills -13.9. All are within 0.7 LU, and no join is plainly louder or quieter.
8. **Text overflow and overlap on frames: PASS (one note).**
   - **Frames read:** the opening card at 1.0, 3.0 and 5.2 s; every verdict card (Trump 13.8 to 16.0, Fleischer 26.8, Grasso 61.3, Gonzalez 86.4, Mills 123.0 to 125.03); the headers and captions in the Gonzalez and Mills segments; the end screen at 127.0, 128.8 and 131.9 s. Sheets: `sheet1.png`, `card-trump.png`, `card-mills.png`.
   - **No overflow, no overlap, and no empty or gray footage box** on any card.
   - **The 2.3 s cards are readable.** The Trump card is fully drawn by 14.1 s and holds until about 16.0 s, so about 1.9 to 2.2 s of full hold. The text is short: label, name, role, stamp, and a why line of 5 to 9 words.
   - **Note:** the Mills card is not 2.3 s. v3-voice cuts to the end screen at 119.6 s (`render-v3.log`: close/endcard 119.6), but the slate runs 117.7 to 120.0. So the card is fully up from about 123.2 to 124.97 s, about 1.8 s, and the end screen takes over at 125.0 s.
     - It is still legible: big name, "ANSWERED", and a 7-word line.
     - The end screen then repeats "MILLS … NO".
     - It is the shortest hold in the video. If the card should get its full 2.3 s, trim v3-voice at 120.0 and not at 119.6.
9. **Music: PASS.**
   - **One pass, never restarted.** I cross-correlated the final against the bed at 1, 125.5, 127.5, 129.5 and 130.6 s: r = 0.997 to 1.000, always at bed position = final time - 0.010 s.
   - **No loop is possible.** The bed is 132.36 s and the video is 132.03 s.
   - **The opening does not return at the end.** The tail (130.6 to 132.0 s) correlates with the bed's first 8 s at no more than r = 0.18.
   - **On the end screen** the bed plays at its full level, -29 to -37 dBFS in 0.25 s blocks, from 125.0 to about 130.4 s. Then it fades: -44 (130.5), -53, -57, -66, -76, -89 dB (131.75). So it plays for about 5.4 s on the end card, then fades.
   - The bed is also present under the opening card: r = 0.998 at 1 s.
10. **Names, titles and credits: PASS (note).**
    - Cards, name lines and end-screen roles are unchanged from v2, which v2 checked. Mills is "Criminal defense attorney" everywhere.
    - **Note:** the description's credit block lists Fleischer as "Video: Fox News, Outnumbered". His card label and the manifest credit say "Fox News". This is accurate (v1 established it is an Outnumbered panel), just more specific than the manifest. It is not a defect.

## F. package.json: PASS

- **Quotes.** I checked every quoted span in the description against that speaker's joined captions in spec-c-v3.json, after normalizing case and punctuation and splitting on "..." (`quotes.py`). All match:
  - Trump
  - Fleischer
  - Cooper
  - Grasso
  - Reporter
  - Gonzalez
  - Mills
  - "childish things" and "childish mistakes"

  The only non-match is "Jacky", which is a nickname in quotation marks, not a quote.
- **Counts against compile-report.json:**

  | Speaker | Description | Compile report |
  |---|---|---|
  | Trump | 4 of 4 played it up | up 4 / 4 |
  | Fleischer | 2 of 2 played it up | up 2 / 2 |
  | Grasso | Answered, 2 of 2 straight | answered, 2, 0 up, 0 down |
  | Gonzalez | Ducked | ducked 1 |
  | Mills | No; Answered; 2 of 8 played it down, 6 straight | answered, 8, down 2 |

  Every row matches.
- **Other fields:**
  - `social_text` "3 of 5 said yes, 1 said no, 1 ducked" matches the end screen.
  - `video_file` is "final-v3.mp4".
  - The title is 94 characters.

## Notes outside the items

- **The full machine check had not finished when I wrote this.** `out/full-check-v3/` holds only a partial `run.log`, and `check_short.py` was still running. It is running against `v3-voice.mp4`, not `final-v3.mp4`. I found no evidence that the step 10 machine check passed on the final file.
- **Mills's audio-only verdict** (`verdict.json`, "Grounded" 2.4) is not shown on screen and is not graded.

GATE: FAIL. Three things need fixing before upload:
- **(A)** Gonzalez's footage still reads as stalled. The 1.00 to 1.07 push is smooth but cannot be seen during the 1.3 to 2.1 s source holds.
- **(C)** The opening card shows Mills's gauge as straight (needle 0). His rescored data and his own segment say played it down.
- **(D)** The Fleischer "a pipe dream" and Mills "no benefit" underlines start about 0.34 s after their first word. Set `at0` to 13.17 and 105.18 on the v3 clock.

Everything else passes. True peak passes by only 0.007 dB, so do not re-encode the final.
