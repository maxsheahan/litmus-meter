# Audit v1: LITMUS Short, Rep. Troy Carter (Meet the Press NOW, Dec. 8, 2026)

Independent audit of `/root/run/final.mp4` (1080x1920, 30 fps, 96.667 s). No file was modified except this report. Nothing was uploaded, pushed, or sent to a paid API. Nobody was identified from a face.

Measured clip-to-final offset: **+2.71 s** (cross-correlation of clip.mp4 audio against final.mp4 on five segments, NCC 0.966-0.976, same offset on all five). The stated +2.70 is correct to within 10 ms.

## 1. Per-line calls, counts, report vs verdict.json: PASS

- All 7 Carter line texts in `spec-v1.json` equal `calls-3run.json` and `video-plan.json` character for character.
- Heat and call per line: 1.4 straight, noclaim (1.1), 1.1 straight, 1.3 straight, 1.3 straight, 1.6 straight, 1.5 straight. Identical in both files.
- Counts: 6 claims, 0 made smaller, 0 made bigger, 1 noclaim ("The parts are moving."). `shrank`/`grew`/`tag` are null on every line. `readings-1..3.json`: shrinks=false and inflates=false on all 7 lines in all three runs.
- Report: style "Defers commitment until final text" (2 of 3 style runs), heat 1.1, band Proportionate, dims 1.2 / 1.1 / 1 / 1 / 1.2. All equal `verdict.json` (verdict runs 1.1, 1.1, 1.2). Fallacies empty in both.
- Rendered frames (80 s, 91 s) show the same numbers: "0 of 6 played up or down: straight", "1.1 Proportionate", 1.2 / 1.1 / 1 / 1 / 1.2, "None named", "6 Reasoning 0 Trust 0 Emotion".
- Note, not a defect: run 3 (`dial-3.json`) scored "The parts are moving." as a claim (1.3); runs 1 and 2 called it noclaim. The 6-claim count is a 2-of-3 majority, not unanimous.

## 2. Caption words and speakers: FAIL

One word is missing from a Carter caption.

**Caption 11 (clip 51.20-58.15, final 53.9-60.85)** reads "...very important to me, **but also understand** that because this is a moving mosaic,". The evidence says he said "**but I also understand**":

| Reading | Result |
|---|---|
| NBC captions (subs.en.vtt, 201.0-202.5 s) | "VERY IMPORTANT TO ME, BUT I ALSO UNDERSTAND THAT" |
| Whisper small.en, full clip.mp4, word-level (mine) | "but also understand" |
| Whisper, full final.mp4 (mine) | "but also understand" |
| clip.json, src-whisper.json (builder's) | "but also understand" |
| Excerpt 54.3 +3.2 s, 1.0x | "but also understand" |
| Excerpt 45.4 +13 s, 1.0x, beam 8 | "but **I** also understand" |
| Excerpt 51.05 +7.2 s, 0.75x | "but **I** also understand" |
| Excerpt 51.1 +14 s, 0.8x, beam 8 | "but **I** also understand" |
| Excerpt 54.3 +3.2 s, 0.7x | "but **I** also understand" |
| Excerpt 54.3 +3.2 s, 0.5x, beam 8 | "But **I** also understand" |
| Excerpt 53.0 +5 s, 0.6x | "but **I** also understand" |
| Excerpt 54.45 +1.4 s, 0.5x | "but **I** also understand" |

Seven of eight excerpt passes, including one at normal speed, plus NBC's human captions, hear the "I". Only the fast full-file passes drop it. I could not listen to it myself, so this is a weight-of-evidence call, but the evidence is one-sided.

The error propagates: the same text is in `video-plan.json` (the scored line), `calls-3run.json`, `verdict.json` (hottest line, 1.6), `spec-v1.json` `report.hottest.text`, and the `package.json` description. The description also says the captions were "checked against NBC's own captions", which is not true for this word.

Known disputed spots, both resolved in favour of the caption:

- "**Because** I'm not hearing": NBC has "BECAUSE I'M NOT HEARING"; my full-clip pass, the final.mp4 pass, clip.json, and excerpts at 1.0x/0.7x/0.5x/0.75x all have "Because". Only src-whisper.json drops it. Caption correct.
- "**I've given** you": NBC has "I'VE GIVEN YOU"; my full-clip pass and excerpts at 0.7x, 0.5x, 0.75x, 0.8x and 1.0x beam 8 have "I've given you". "giving you" appears in src-whisper.json and two short excerpts; the final.mp4 pass (under music) heard "leaving you". Caption correct.

Everything else: all other caption words agree between my Whisper pass, NBC's captions and the spec. Punctuation only differs ("So, it's", "top line,").

Speakers: no cross-attribution. O'Donnell's last word "war." ends at clip about 32.9; Carter's "Well" starts at 33.88-33.90 and his first caption starts at 33.90. Frames at final 36.5 (O'Donnell label, her line) and 36.7 (TROY CARTER label, his line) confirm the switch. The quote caption carries the KELLY O'DONNELL label while she reads it over NBC's graphic, which is correct.

## 3. Captions locked to audio: PASS

Speech onset from 20 ms RMS on clip.mp4 (final = +2.71):

| Line | Caption `at` | Measured onset | Caption leads (+) / lags (-) |
|---|---|---|---|
| "Here is what two..." | 0.47 | 0.47 | 0.00 |
| "We will oppose..." | 5.70 | 5.72 | +0.02 |
| "Now, I heard..." | 13.42 | 13.38 | -0.04 |
| "Are you in a place..." | 21.60 | 21.70 | +0.10 |
| "Because I'm not hearing..." | 25.04 | 25.12 | +0.08 |
| "Well, and that's because..." | 33.90 | 33.88-33.90 | 0.00 |
| "The parts are moving." | 37.05 | 37.05-37.07 | 0.00 |
| "We know that even as..." | 40.12 | 40.04-40.08 | -0.04 to -0.08 |
| "So it's prudent..." | 45.55 | 45.55-45.57 | 0.00 |
| "I've given you..." | 51.20 | 51.20 | 0.00 |
| "wisdom dictates..." | 58.20 | 58.30 | +0.10 |

Worst case 0.10 s. Rendered frames confirm the switches in final.mp4: 8.3 old / 8.5 new (expected 8.40), 36.5 / 36.7 (36.60), 53.8 / 54.0 (53.90), 60.8 / 61.0 (60.90).

## 4. Cut points in silence: PASS

- In: clip 0.10-0.40 is room tone at -40 to -50 dB (5 ms RMS); "Here" onset 0.47-0.48 at -18 dB. Cut at 0.30 sits in the gap. Clip 0.00-0.28 (pre-cut) does not appear anywhere in final 2.3-3.2 (NCC 0.15); clip 0.30-0.60 lands at final 3.01 (NCC 0.98). Whisper on final 0-6 s starts with "Here is what two of your house colleagues have said"; no "govern".
- Out: clip 64.78-65.77 is -40 to -49 dB; "Let" onset 65.80 at -22 then -12 dB. Cut at 65.30 is 0.5 s before it. "Let me" (clip 65.78-66.30) is not present in final 67.9-69.5 (NCC 0.09). Whisper on final 65.5-70 returns only "And then we can make a proper analysis." My full-file pass goes straight from "analysis." to "Troy Carter deferred".
- Footage audio in the voice-only intermediate (`v1-card-voice.mp4`) drops from -38 dB to digital silence at 67.95-68.0.
- Observed, not a defect: final 68.36-68.60 has a -21 dB onset before the narration (which lands at 68.61). Its energy is at 54-113 Hz, so it is a bass note in the music, not speech.

## 5. Card fields traced to source and scope: FAIL (one wording overclaim)

| Field | On screen | Source | Result |
|---|---|---|---|
| Opening quote | "Everything is still a moving part." | His words at clip 35.06-37.0 (final 37.8-39.7), inside the window; capital E added | OK |
| Opening attribution | Rep. Troy Carter (D-La.) · Meet the Press NOW, Dec. 8 | NBC chyron "REP. TROY CARTER (D-LA)"; house.gov | OK |
| **Opening turn line** | "Asked for a hard position on a funding bill that pays for the Iran war." | O'Donnell: "...whether you would include a yes vote **if there was** ongoing funding for the Iran war." | **Overclaims** |
| ASKED line | "Do you have a hard position on a yes vote if the bill keeps funding the Iran war?" | Paraphrase of clip 21.6-33.1, conditional kept | OK |
| Style | Defers commitment until final text | verdict.json style_name | OK |
| Count | 0 of 6 played up or down: straight | calls-3run.json, 7 lines in the window, 6 claims | OK |
| Heat | 1.1 Proportionate | verdict.json score/band, same 7 lines | OK |
| Dims | 1.2 / 1.1 / 1 / 1 / 1.2 | verdict.json dims | OK |
| Faulty reasoning | None named | verdict.json fallacies [] | OK |
| What he leaned on | 6 Reasoning, 0 Trust, 0 Emotion | video-dial.json: appeal logos on the 6 scored lines, null on the noclaim | OK |
| End card | NBC News, Meet the Press NOW, December 8, 2026; scored December 9 | spec source_line; video-dial scored_at 2026-12-09 | OK |

The defect: the turn line states as fact that the bill "pays for the Iran war". The question in the audio is conditional ("if there was ongoing funding"), and the report card's own ASKED line keeps the conditional ("if the bill keeps funding"). The two cards disagree with each other and the opening one claims more than the audio supports.

Scope: no mixing found. Count, heat, dims, style and appeals are all over the same 7 lines of the second answer, all of which are in the Short. The first question and first answer went to the meter only as brief context, and the package description labels "It has to end." as "outside this Short".

## 6. Loudness: PASS

`ffmpeg ebur128=peak=true` on final.mp4: integrated **-14.5 LUFS**, true peak **-1.7 dBTP**, LRA 4.1 LU.

## 7. Text overflow and overlap: PASS

Frames extracted from final.mp4 and viewed at full size or 60 % sheets: 1.0, 2.4, 2.8, 3.1, 5, 8.3, 8.5, 12, 20, 26, 30, 36.5, 36.7, 38, 39.2, 39.8, 40.9, 42, 45, 50, 53.8, 54.0, 56, 58, 60.8, 61.0, 63, 66, 67.4, 67.9, 68.2, 69, 72, 76, 80, 84, 88, 91, 92.1, 92.5, 94, 96.5.

- No two text items overlap on any frame. No text is cut off at an edge.
- The longest captions (final 54-60 "I've given you...", 61-67 "wisdom dictates...") wrap to three lines and end at y about 1140, clear of the meter panel at y 1247.
- ASKED line (two lines) clears the LITMUS mark on its right and the video below.
- Report card at 80 s and 91 s: all five boxes complete, numbers right-aligned inside the box.
- End card at 94 s: three text items, no overlap.

Observations, not failures:

- All text and the end card sit in a column from x=60 to x=888, while the footage runs to x=1020. The end card is therefore centred at about x=474, 66 px left of frame centre. This looks like a deliberate right-hand safe zone for the Shorts buttons; confirm it is intended.
- At about final 68.1-68.25 the footage box is a blank dark rectangle for a few frames before the report card fades in.

## 7b. End-card music tail: PASS

- `end_tail.py`: `{"verdict": "PASS", "last_line_end_s": 95.139, "file_end_s": 96.667, "tail_s": 1.528, "tail_music_rms_dbfs": -19.1, "problems": []}`.
- My own measure: 06.wav lands at 92.31 (NCC 0.95), voiced until 2.753 s in, so the last word ends at about 95.06. 100 ms RMS after that: 95.3-96.0 at -15 to -27 dBFS (music), 96.1 -23, 96.2 -23, 96.3 -27, 96.4 -34.5, 96.5 -44.6. Audio ends at 96.62. That is about 1.25 s of music, then a fade of about 0.3 s. No cut-off, no dead silence.

## 8. Names, titles, party labels: PASS, with one CANNOT-VERIFY

- house.gov/representatives (fetched): Louisiana, 2nd, "Carter, Troy", D. California, 17th, "Khanna, Ro", D. Arizona, 3rd, "Ansari, Yassamin", D.
- On screen: "Rep. Troy Carter (D-La.)", "Troy Carter", "TROY CARTER", "KELLY O'DONNELL". NBC's own graphic in the footage: "Rep. Ro Khanna (D-CA) & Rep. Yassamin Ansari (D-AZ)". Package: "Rep. Troy Carter (D-La.)", "Rep. Ro Khanna (D-Calif.)", "Rep. Yassamin Ansari (D-Ariz.)", "Kelly O'Donnell". All spellings consistent.
- "chair-elect of the Congressional Black Caucus": NBC chyron at final about 42-50 reads "REP. TROY CARTER (D) LOUISIANA | CHAIR-ELECT, CONGRESSIONAL BLACK CAUCUS", and NBC's captions say he "was elected to lead the CBC in the next Congress".
- **CANNOT-VERIFY: Kelly O'Donnell.** `subs.en.vtt` does not contain "Kelly", "O'Donnell", or "I'm ... in Washington" anywhere (searched the whole file, both apostrophe forms). No chyron in clip.mp4 or the sampled src-win.mp4 frames names the interviewer. The stated text source for her name is not among the files in /root/run. The spelling is the standard one; the attribution itself needs its source added to the run folder.

## 9. Narration and package: PASS, inheriting the item 2 defect

Whisper of the six wavs:

1. "Troy Carter deferred a commitment until the final text."
2. "Six claims, none played it up or down."
3. "Nothing made smaller, nothing made bigger."
4. "The meter tagged no move. All six were plain statements."
5. "The language stayed cool. 1.1 out of 5. Straight is not the same as answered."
6. "Litmus. LitmusTimes.com."

All match `vo-v1/lines.md` and `gen.log` word for word.

Facts against spec-v1.json: style (report.style), 6 claims and none up or down (6 claim lines, shrank/grew null), no move (report.moves [], every tag null), all six plain (use "plain" on the 6 claims, report.use.plain 6), heat 1.1 (report.heat). All supported. "Cool" paraphrases the band "Proportionate"; the card's own scale calls 1 "calm". "Straight is not the same as answered." is editorial and is already flagged in lines.md as not ruled by Max.

Placement in final.mp4 (cross-correlation of each wav):

| Line | Start | End | Gap to next |
|---|---|---|---|
| 01 | 68.61 | 71.93 | 0.18 |
| 02 | 72.11 | 75.55 | 0.21 |
| 03 | 75.76 | 78.42 | 0.19 |
| 04 | 78.61 | 83.09 | 0.22 |
| 05 | 83.31 | 89.55 | 2.76 |
| 06 | 92.31 | 95.15 | n/a |

No overlap. Footage audio ends at 68.0, narration starts at 68.61, so nothing runs over the footage. Gaps between lines 1-5 are tight (about 0.2 s) but clean.

package.json:

- The O'Donnell quote and the Carter quote in the description equal the joined captions exactly (string comparison). They therefore carry the missing "I" from item 2.
- "Captions are a machine transcript (Whisper), checked against NBC's own captions." Not accurate while the "I" discrepancy stands.
- "Earlier in the interview, outside this Short, Carter said of the war: 'It has to end.'" Supported: src-whisper.json at 62.7-65.1 s ("We've seen the atrocities of this war. It has to end.") and NBC captions.
- Title quote, "six claims, and none played the question up or down", style, "1.1 out of 5", and social_text "0 of 6 claims played it up or down. Language 1.1 of 5." all match the spec.

## Fixes required

1. **Item 2.** Change caption 11 to: "I've given you top line hard items that are very important to me, but I also understand that because this is a moving mosaic,". Apply the same text in `video-plan.json` (line 6), `spec-v1.json` (`lines[10].text` and `report.hottest.text`) and the `package.json` description. The scored text changes by one word, so re-run the three scoring runs on the corrected line or record a ruling that the pronoun does not need a re-score, then re-render.
2. **Item 5.** Change `card.json` `turn_line` to keep the conditional, for example: "Asked for a hard position if the funding bill keeps paying for the Iran war." Re-render the opening card.
3. **Item 8 (CANNOT-VERIFY).** Add the text source for "Kelly O'Donnell" to the run folder (the captions or page where the program names her). It is not in `subs.en.vtt`.

AUDIT: FAIL
