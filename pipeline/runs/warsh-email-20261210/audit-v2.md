# Independent audit v2: final.mp4 (LITMUS Short, Warsh / Rugaber, Dec. 9, 2026 news conference)

Audited 2026-12-10. final.mp4 md5 974a245ce3559de75a36b6403b1bef69, 1080x1920, video 123.500 s, audio 123.477 s.
Measured or read by me: ffmpeg ebur128, numpy RMS, Whisper small.en and medium.en, 3-run majority recomputed from dial-1..3.json, frames viewed at output 1, 15, 26.2, 26.55, 26.95, 33.7, 34.0, 34.6, 60, 70, 71.9, 73, 89, 93, 105, 114, 121. I cannot listen; "heard" means Whisper passes plus RMS. No web lookups were made. No file was modified except this report.

## Verdicts

| Item | Verdict |
|---|---|
| A. v1 FAILs | **FAIL**: one v1 FAIL still present and not disclosed (card page 2 headline); the rest fixed, or left and disclosed |
| B. Captions "I will say" and "Thank you." | PASS |
| C. Card pages 2 and 3 vs 3-run majority, narration line 4, description | PASS |
| D. Narration vs lines.md, spoken numbers vs card | PASS |
| E. Loudness and end tail | PASS |
| F. package.json | PASS (one claim CANNOT-VERIFY, one small overstatement) |
| G. Anything else a viewer would notice | **FAIL** (chip row "STRAIGHT" under played-down lines; carried from the v1 warning) |

Judgment on upload: nothing here should block an **unlisted** upload for review. The two FAILs (page 2 headline, chip row) should be fixed before the Short is made public.

---

## A. Every v1 FAIL

| v1 item | v2 state | Evidence |
|---|---|---|
| 2: "I will say" missing (clip 70.4-72.1) | **Fixed** | Frames at output 70, 71.9, 73 show "As to emails that he sent to my fellow governors, I will say I heard about it from them." My passes on clip.wav: "I will say" in 4 of 4 short chunks (small.en and medium.en, tempo 1.0 and 0.7); an 8 s medium.en chunk drops it. Disclosed in spec deviations `lines[].text` (it names the line "rugaber-9"; the caption id is rugaber-c8, same line). spec_diff.txt lists that deviation as "unused"; cosmetic. |
| 2: asker's "Thank you." not captioned | **Fixed** | Frame at output 26.2. See B. |
| 2: "disappointed **to hear**" vs "here" (clip 28.3-29.1) | **Deliberately left; disclosed** | Caption unchanged (frames 33.7, 34.0). My passes: medium.en "to hear" 2 of 2, small.en "here" 2 of 2. transcript-fixes.md says Fortune, CBS12 and 2paragraphs quote "to hear"; I did not verify those (CANNOT-VERIFY). The description says the captions are a machine transcript with disputed words checked against news reports. |
| 2: "worried **it** undercuts" vs "that" (clip 11.5-12.3) | **Deliberately left; partly disclosed** | Caption unchanged (frame 15). My passes: "that" 3 of 4, "it" 1 of 4 (medium.en, slowed). transcript-fixes.md settles it by one medium.en chunk, not by a published quote. Still unresolved by machine; meaning unchanged. The word sits inside the description's quoted question. |
| 2: "frequently, **and** communicating" (clip 63.6-63.9) | **Deliberately left; partly disclosed** | Caption unchanged. My passes: "and" 2 of 4, "in" 2 of 4. transcript-fixes.md: "the reading that makes sense". Unresolved by machine; meaning unchanged. |
| 5: Selective answer ×5 from one run | **Fixed** | Card page 2 "SELECTIVE ANSWER ×4"; majority gives 4. See C. |
| 5: Leaned on 6 / 5 / 0 from one run | **Fixed** | Card page 3 "7 Reasoning / 4 Trust / 0 Emotion"; majority gives 7 / 4 / 0. |
| 5: page 2 headline "5 of 11 made it smaller" contradicts page 1 "7 of 11 played it down" | **Still present, not disclosed** | Frame at output 105: "WHAT HE DID WITH HIS CLAIMS / **3 of 11 made it smaller** / 3 made it smaller / 4 took credit or comforted / 4 plain". Frame at 93: "7 of 11 PLAYED IT DOWN". The narration over page 2 (101.6-106.5 s) says "Made smaller: the concern that the president's email undercuts his authority" straight after "Seven played it down". calls-3run.json calls the 7 "made_smaller". So the viewer hears 7 made smaller and reads 3 of 11 made it smaller. The gap is now wider than in v1 (3 against 7; was 5 against 7). Nothing in package.json or the spec deviations explains it. Also the 3 here (rugaber-6, -8, -11) are not the same lines as the "Selective answer ×4" box above it (rugaber-2, -3, -7, -11). |
| 5: style line from one of three runs | Left; not disclosed | "Calm reassurance, sidesteps the removal question" (frame 114). v1 called this acceptable; I agree. |
| 5: spec report.use.numbers has no source | Left (now 7, was 6) | Not rendered on any frame I viewed. Harmless on screen; the spec value is still mislabeled. |
| 8.1: "Fed chair" in title and social text | **Fixed** | package.json title, title_options 1 and 2, social_text all say "Fed chairman". |
| 8.2: description quotes inherit caption doubts | Left with item 2 | "to hear" and "it" as above. |
| 8.3: "7 played down the concern..." overstated | **Fixed** | "7 played it down, most of them the concern that the president's email undercuts his authority". |
| 8.4: "false starts are left out" | **Fixed** | "one false start is left out"; "I will say" is now captioned. |
| 8.5: "checked against published quotes" | Now recorded; CANNOT-VERIFY | transcript-fixes.md names outlets for "to hear" and "I have a good relationship". It records no published quote for "it"/"that" or "and", so the description's "disputed words checked against news reports' quotes" is true for two of the four disputed spots. |
| 8.6: tags not in the cut | Mostly fixed | "inflation", "rate hike", "FOMC" are gone. "Trump" remains (the cut says "the president"). Owner's call. |

Smallest fix for the open FAIL (page 2 headline): make the headline agree with page 1, for example "7 of 11 played it down" over the legend "3 by answering a narrower question / 4 by taking credit or comforting / 4 plain". If the template cannot change the headline, relabel the first legend item and headline from "made it smaller" to "answered narrower". One string change plus a re-render of the card; no audio change.

## B. Captions for "I will say" and "Thank you.": PASS

- Spec: "Thank you." at clip 24.58-25.10 (output 26.08-26.60), speaker Chris Rugaber. Frame 26.2 and 26.55: "Thank you." in the asker's upright caption style under "CHRIS RUGABER ASSOCIATED PRESS"; no chip row is on screen yet, nothing overlaps. Frame 26.95: name line has changed to "KEVIN WARSH FED CHAIRMAN" with "So I'm not going to have a ton for you on that." Whisper medium.en on clip 23.5-26.5 hears "Thank you."
- Spec: c8 at clip 67.10-72.16 (output 68.60-73.66). Frames 70, 71.9, 73: the two-line caption with "I will say" under "KEVIN WARSH FED CHAIRMAN"; the chip row ("● STRAIGHT", "DUCKED THE QUESTION") sits below the second line with clear space; no contact. Audio: 4 of 4 short chunk passes hear "I will say".

## C. Card pages 2 and 3 vs the 3-run majority: PASS

Recomputed from dial-1..3.json (tag kept when 2 of 3 runs gave it; appeal and move by majority; rugaber-1 is noclaim in 2 of 3 runs and excluded):
- Selective answer on rugaber-2, -3, -7, -11 = **4**. Card: "SELECTIVE ANSWER ×4".
- Appeals: logos 7 (rugaber-2, 3, 6, 9, 10, 11, 12), ethos 4 (rugaber-4, 5, 7, 8), pathos 0. Card: "7 Reasoning / 4 Trust / 0 Emotion".
- Claims-use row, calls from calls-3run.json and move by majority: smaller + selective or both = 3 (rugaber-6, 8, 11); smaller + comfort_or_credit = 4 (rugaber-4, 5, 7, 12); straight = 4. Card: "3 made it smaller / 4 took credit or comforted / 4 plain", and the 11 squares are in that line order.
- video-dial-majority.json equals my majority on every line (devices, appeal, move).
- Narration line 4 in vo-v1/04.wav (medium.en): "Four times he answered a narrower question." Description: "Four times, he answered a narrower question."
- The numbers are right; the headline wording over them is the open FAIL in A.

## D. Narration: PASS

medium.en on final.mp4 from 90.5 s:
"Kevin Warsh offered calm reassurance and sidestepped the removal question. Eleven claims. Seven played it down. None played it up. Made smaller. The concern that the president's email undercuts his authority. Four times he answered a narrower question. The language stayed calm. 1.3 out of 5. Calm is not the same as straight. Litmus. LitmusTimes.com"
Word for word equal to vo-v1/lines.md (punctuation aside). Numbers: 11 and 7 = page 1 ("7 of 11", 11 rows); four = "×4"; 1.3 out of 5 = "HEAT 1.3", scale 1 to 5. "None played it up" has no number on the card to contradict (calls-3run made_bigger 0).

## E. Loudness and end tail: PASS

- ebur128: integrated -14.8 LUFS, LRA 4.2 LU, true peak -2.1 dBFS.
- Last narration word ends about 121.93 s (100 ms RMS falls to -31 dB at 121.9-122.0). Music then: -26, -22, -21, -22, -15, -19, -19, -19, -21, -23, -24 dBFS from 122.1 to 123.2, fading -28, -33, -39 over 123.2-123.48. Audio ends 123.477 s: tail 1.55 s, audible throughout, fade about 0.3 s, not cut off.

## F. package.json: PASS

- "Fed chairman" in title, title_options 1 and 2, social_text. No "Fed chair" without "man".
- Quotes: the question quote is spec captions 2 to 5 joined, word for word; "You might be disappointed to hear I did not receive one of those emails.", "I have a good relationship with the president, very good one." and "So none of them took it as that consequential of news." are whole captions; the title quote "None of them took it as that consequential" is inside caption c11 (capital N added).
- Numbers: 11 claims, 7 played it down, 4 straight, four times, 6 of 11 ducked, 1.3 out of 5; social text 7 of 11, 6 of 11, 1.3 of 5. All equal frames 93, 105, 114.
- "accurate", "calibrated", "unproven": 0 matches.
- CANNOT-VERIFY: "disputed words checked against news reports' quotes" (see A, 8.5). Smallest fix for the overstatement: "with disputed words checked against news reports' quotes where reports quoted them".

## G. Other things a viewer would notice: FAIL (one item)

- **Chip row (v1 warning, unchanged).** Frame 89: "● STRAIGHT" and "DUCKED THE QUESTION" sit under "So none of them took it as that consequential of news.", the line the card marks ▼ played down at 1.7 and the line the title quotes. Frame 60: "● STRAIGHT" under "And I'm quite secure..." (card: ▼ 1.6). Frames 70 and 73: "DUCKED THE QUESTION" and the "DUCKED" box under c8, which ducked.json marks as answering. Disclosed in spec deviations `lines[].badge`, not in the description. A viewer reads the chip as the call for the caption above it. Smallest fix: clear the "● STRAIGHT" chip when the next claim lands (or label it with its line, "Did not receive one: straight"), and clear the duck chip and box after the last ducked line (rugaber-8, clip 66.5).
- Frame 1 (opening card): quote, attribution, turn line clean. Fine.
- Frame 15: asker caption, correct name line. Fine.
- Frame 34.0: a short grey vertical bar appears left of the caption (x about 33 px at 1080) for the moment the call lands; gone by 34.6. Looks intended; noted.
- Frames 34 and 15: broadcast cutaways to the press seats while Warsh's caption is up; the name line is correct.
- Frames 93, 105, 114: no overflow or overlap. Pages 2 and 3 use the left column only; the right half is empty (as in v1).
- Frame 121 (end card): "READ THE FULL STORY / litmustimes.com / Video and audio: Federal Reserve Board, news conference of December 9, 2026. Scored by the LITMUS meter on December 10." Clean. All content sits left of centre by about 66 px at 1080 (safe box for the Shorts buttons); consistent across frames.

## Notes on full-check/check-final.md

Same md5 as the file I audited. Its loudness (-14.8 LUFS, -2.1 dBTP), last word end (121.93), fade and take placements agree with mine. Its result is INCOMPLETE (5 NOT-MEASURED: speech at the 91.2 edit, package lints without --social, bed per card page, bed under voice, RULINGS.md). It does not test card wording, which is where the open FAIL is.
