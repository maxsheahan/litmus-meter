# Independent audit: Leverette / Gallego LITMUS Short (v2 final.mp4)

Auditor did not build this Short. Read/measure only; nothing edited or uploaded.
Working files: /tmp/claude-0/s/359477686497/scratchpad/audit/ (frames in fr/, contact sheets sheet0-5.png, whisper segs in seg/).

## Summary

| # | Item | Result |
|---|---|---|
| 1 | Calls and counts vs calls-3run.json / ducked.json | PASS (note on duck rule) |
| 2 | Caption words and speakers | PASS (notes) |
| 3 | Captions locked to audio | PASS |
| 4 | Cut points | PASS |
| 5 | Card fields traced | FAIL (moves "def" missing -> "undefined"; see 7) |
| 6 | Loudness / true peak | FAIL (I = -15.13 LUFS, 0.13 LU below the -15 floor); TP PASS |
| 7 | Text overflow/overlap and on-screen text | FAIL ("SELECTIVE ANSWER / undefined" on the "What he used" page) |
| 7b | End-card music tail | PASS |
| 8 | Names, titles, party, "Interior Department" | PASS |

Viewer-facing problems (not a checklist line, but should be fixed): the "PLAYED DOWN" and "DUCKED THE QUESTION" chips stay on screen under every later caption, including straight lines and Gallego's questions; the in-body box reads "DUCKED" during his final line, which the duck reading scores as "answers".

## 1. Calls and counts: PASS

- The 12 Leverette spec lines match calls-3run.json lines 0-11 word for word (scripted compare: all `text` equal).
- Calls: line 0 noclaim (spec `claim:false`, `call:null`); line 1 (spec gallego-c1) `smaller` -> spec `downplaying`, move selective_answer -> tag "Selective answer"; lines 2-11 `straight` = spec `straight`. Heat values equal the scores (1.2, 1.1, 1.1, 1.2, 1.1, 1.1, 1.2, 1.2, 1.2, 1.2, 1.3).
- calls-3run.json: claims 11, made_smaller 1, made_bigger 0. Card shows "1 of 11 / PLAYED IT DOWN / 10 STRAIGHT" (frames 127-133 s). Verdict line "1 of 11 played it down." Matches.
- Line 1's call has `runs_agree: 2` (2 of 3 runs), `unanimous_smaller: 0`. That is a majority call. The Short does not claim it was unanimous, so it is fine.
- Ducked: ducked.json gallego-2..12 (the 11 claims) carry `label:"Ducked"` on gallego-5,6,7,8,9,10,11 = **7**. gallego-1 (the "Thank you", `aside`) is excluded. Card "DUCKED: 7 OF 11" (frame 145 s) and spec `answers.ducked 7, asked 11` match.
- Note: the raw reading is `ducks` on **9** of 11 claims. gallego-2 and gallego-4 are unlabelled because they were answered later (answered_at gallego-3). gallego-11 is also answered later (answered_at gallego-12) but keeps the "Ducked" label because of `carried_from: gallego-10`. The 7 follows the tool's labels, but the rule is applied unevenly. A strict "answered later = not ducked" reading gives 6.

## 2. Caption words and speakers: PASS (with notes)

I re-ran whisper.cpp small.en on all of clip.wav (beam 8), with word timestamps, and on 18 short intervals around the disputed spots.
- Whole clip: matches the spec captions apart from Whisper's usual drops of a leading "So"/"And". The interval passes restore them.
- 29.8-37.0 / 32.8-35.0: "specifically to tribal land(s), not BLM land. What is your opinion of that?" No "I'm" and no "speaking" heard. Caption "Specifically to tribal land, not BLM land..." agrees.
- 48.0-56 / 49.0-52.5: "So if it does apply to travel [tribal]... do you believe in the tribal consultation would be needed". Caption agrees ("So if", "in the").
- 65.6-71.2: "So I'm not sure that it would be required for tribal lands as well". Agrees.
- 72.8-76.5: "And that's one thing that we're trying to, we would like to work with". Agrees.
- 82.5-85.2: "...so we still have some questions as well". Agrees.
- 84.9-87.8 and 85.25-87.8: "And since you have a lot of questions". Agrees with v2. The full-interval pass from 84.6 hears "So since". There is a 0.24 s burst at 85.02-85.25, before the caption's 85.32 start, which is the dropped false start. It falls outside both captions.
- 95.45-99.2 / 95.55-100.5: "Okay, you [support] the intent of the bill, but you actually don't know the scope and fallout". Supports "OK ... actually".
- 113.8-121.0: "...on the scope shouldn't have talked to, shouldn't you have talked to the sponsor..." The false start sits right at the end of Leverette's "scope" (word time 114.43-115.08) and is not captioned. This is disclosed.
- 57.5-61.0: "I will -- I am not sure about that". There is a 0.45 s "I will" (58.04-58.82) before the caption at 59.1, not captioned and not scored. This is disclosed in the description ("false starts left out").
- Speakers: no Leverette caption overlaps Gallego's audio. c9 ends 95.55 and Whisper puts Gallego's "You" at 95.40-95.56. That is about 0.15 s of crosstalk at the boundary, inside Leverette's caption, and it is acceptable. c10 ends 114.95, and Gallego's caption starts at 115.0. All Gallego captions carry "SEN. RUBEN GALLEGO (D-ARIZ.)" (checked in frames 3, 35.5, 52, 90, 99, 105, 118).
- "held, passed?" is interpretive punctuation; Whisper hears "held passed".

## 3. Captions locked to audio: PASS

- Audio: cross-correlating final.mp4 against clip.wav (3 s windows at spec 5, 20, 40, 60, 80, 100, 118 s) gives final = spec + **1.51 s** at every window (normalised corr 0.94-0.97). Nominal is +1.50, so the drift is 10 ms and constant, and there is no internal cut.
- Caption onsets (first changed frame in the caption band, 30 fps) against speech in final (spec + 1.51):
  - "Thank you" spec 12.57 -> caption 14.103, +23 ms
  - c1 16.88 -> 18.413, +23 ms
  - Gallego 33.03 -> 34.53, -10 ms
  - c2 38.45 -> 39.983, +23 ms
  - c4 59.10 -> 60.60, -10 ms
  - Gallego 85.32 -> 86.82, -10 ms
  - c11 121.67 -> 123.203, +23 ms
  All are within one frame.
- Spec `at` against speech onset in clip.wav (10 ms RMS, -38 dB): 1.22/1.24, 12.57/12.57, 16.88/16.89, 33.03/33.03, 38.45/38.46, 48.30/48.32, 121.67/121.67.

## 4. Cut points: PASS

- In (spec 1.00): clip.wav 5 ms RMS is -49 to -51 dB at 0.99-1.10 and -57 to -70 dB at 1.105-1.18. Gallego's "So" rises from 1.21 (-46 dB), reaching -27 dB at 1.25. Whisper's "tribal sovereignty" (the lead-in) is before 0.7. Correlating final against clip over spec 0.3-1.0 gives 0.00 / -0.01, so no pre-roll speech is in the Short.
- Out (spec 1.00 + 125.07): "security" decays to -40 dB by 125.00. The gap 125.01-125.15 sits at -48 to -61 dB, and "Mr." starts at 125.155 (-30.6 dB). Correlating final against clip over spec 125.15-125.30 ("Mr.") gives **0.04** (and -0.01 for 125.3-125.6), so no fragment of Gallego's next words survives. Over 124.6-124.9 it gives 0.91, so the last words are present.

## 5. Card fields traced: FAIL

- "1 of 11 PLAYED IT DOWN / 10 STRAIGHT": calls-3run.json claims 11, made_smaller 1. OK.
- Line rows and heats: the spec `short` labels and scores equal calls-3run scores. OK.
- "HIS MOVES: SELECTIVE ANSWER **undefined**": label from video-dial.json gallego-2 `move: selective_answer` (spec report.moves). The second line is template-meter65.html line 575, `esc(m.def)`. Spec `report.moves[0]` (and `report.speakers[...].moves[0]`) has only `{label, n}` and no `def`, so the literal word "undefined" is rendered. **FAIL.**
- "Faulty reasoning: None named": verdict.json fallacies []. OK.
- "Hottest line 1.3 We support the intent of this bill because...": c11 score 1.3. OK.
- "What he did with his claims: 1 of 11 made it smaller; 1 made it smaller, 10 plain": spec report.use narrower 1 / plain 10. OK.
- "Style: Admits uncertainty, promises to follow up / Heat 1.1 Proportionate": verdict.json style_name, score 1.1, band. OK. Runs 1-3 gave 1.1, 1.1, 1.2.
- "Leaned on 11 Reasoning 0 Trust 0 Emotion": video-dial appeal `logos` on all 11 claims. OK.
- "DUCKED: 7 OF 11": ducked.json labels. OK (see the note in item 1).
- Narration (whisper of final 126.3-154.67) matches lines.md: "...admitted uncertainty, then promised to follow up / 11 claims, one played it down, none played it up / Made smaller, the concern that the bill reaches tribal land / Once, he answered a narrower question / ...1.1 out of 5. Calm is not the same as straight. / Litmus, litmustimes.com".
- Scope mixing:
  - "Ducked 7 of 11" (the D1 duck reading) and "1 of 11 played it down" (the dial) are two different readings, shown on different pages. That is OK.
  - The in-body box switches from "N of 11 PLAYED IT DOWN" to "DUCKED" and greys the gauge (from about final 76 s). Duck-reading output then replaces the dial count mid-body, and stays up during c11, which ducks.json marks `answers` (frame 124 s). On screen this reads as "this line ducked". It is a viewer-facing scope problem.
  - The header "Does the bill apply to tribal lands?" paraphrases the follow-up. The first question was about consultation (spec `asked` says so). Minor.

## 6. Loudness: FAIL (marginal)

- `ffmpeg ebur128=peak=true`: **I = -15.1 LUFS**, LRA 6.5 LU, true peak -1.7 dBFS.
- `loudnorm` analysis: input_i **-15.13**, input_tp -1.69.
- loudness.txt reports the same -15.1. The target is -14 to -15, so the file is 0.13 LU too quiet. True peak -1.69 dBTP is within the -1.5 dBTP ceiling (PASS).

## 7. Text on frames: FAIL

Frames checked at 1.0, 2.3, 3, 4, 14.5, 20, 26, 30, 35.5, 41, 44, 52, 62, 76, 80, 90, 95.5, 99, 105, 112, 118, 124, 126.0, 126.17, 127, 130, 133, 136, 139, 142, 145, 148, 150.0, 150.5, 152 and 154.4 s, plus full-resolution crops.

- Opening card (1.0, 2.3): the quote, attribution and turn line all fit, with no overlap.
- Captions: the long 3-line captions (c1, Gallego 48.3, 85.32, 95.6, 102.4) fit the box with no overlap.
- Report card pages (127-148) and end card (150.5-154.4): no overflow or overlap.
- **FAIL**: the "What he used" page (135.4-142.3 s) shows "SELECTIVE ANSWER / undefined" (crop fr/used.png). Narration line 4 ("Once, he answered a narrower question") plays over it.
- **Viewer problem (chip persistence)**:
  - "▼ PLAYED DOWN" first appears at final 31.1 (spec 29.6), after c1's caption is gone (c1 ends 29.45). It never sits under the line it belongs to.
  - It then stays under every later caption: Gallego's questions, and straight lines c2 "I think it would apply to tribal lands as well," and c3 (fr/ch.png at 41, 62, 76, 99 s).
  - "DUCKED THE QUESTION" appears at final 68.1 (spec 66.6), during c5, not c4 (where the spec puts it). It stays to the end of the body, including under Gallego's lines and under c11.
  - A viewer will read each straight line as "played down".
- Minor: the in-body counter reads "1 of 3" while c4 is on screen (frame 62). It appears to update at the end of the line.

## 7b. End-card music tail: PASS

- End card is up by 150.17 (frame 150.0 still shows the card; 150.5 shows the end card).
- Narration 06 starts at 150.27 (starts.txt). It is 2.885 s long, with speech ending about 2.75 s in, so it ends at about 153.02.
- 100 ms RMS of the final audio:
  - 153.2-154.0: music at -17 to -20 dB
  - 154.0-154.6: fades -20 -> -33 dB
  - 154.6: -42 dB
  - File end: 154.667
- That is about 1.5-1.6 s of music after the sign-off, the last ~0.6 s of it a fade (end_tail.json says 1.512 s). It is within 1.0-2.5 s.

## 8. Names, titles, party, label: PASS

- energy.senate.gov hearing page (fetched, HTTP 200): "Date: Wednesday, December 9, 2026 ... Witnesses Mr. Mitchell Leverette Eastern States State Director Bureau of Land Management". Also "S. 157 ... (Ms. Blackburn)". The spelling "Leverette" matches every caption, card and package field.
- The written testimony PDF linked from that page is headed "Testimony of Mitchell Leverette, Eastern States State Director, Bureau of Land Management, **U.S. Department of the Interior**". It says "The Department ... supports S. 157" and "The Department would like to work with the Committee and sponsors to provide additional clarity regarding the scope and implementation". He testified for the Department, so "Interior Department" / "Interior Dept." is a fair plain label. The package description gives the full BLM title.
- energy.senate.gov/about/membership (HTTP 200): "Democratic Members ... Ruben Gallego Arizona". gallego.senate.gov (HTTP 200): "Home - Senator Ruben Gallego", "United States Senator for Arizona". "Sen. Ruben Gallego (D-Ariz.)" is correct.
- Whisper and the TTS say "Leverett". The on-screen text is right.

## Other things a viewer may notice

- The opening card and title quote "I think it would apply to tribal lands as well..." leave out the hedge that follows immediately ("but I can go back and ask that question and get back to you"). The ellipsis signals the cut and the hedge is in the description, but the card reads more certain than he was.
- At spec 33-37 Gallego's caption runs over a shot of Leverette. This is the feed's camera, and the label is correct.
- The description says "with no internal cuts". This is confirmed by the constant 1.51 s offset across the whole body.
