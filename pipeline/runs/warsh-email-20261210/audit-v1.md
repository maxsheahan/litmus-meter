# Independent audit: final.mp4 (LITMUS Short, Warsh / Rugaber, Dec. 9, 2026 news conference)

Audited 2026-12-10. final.mp4 md5 8c01aa7fa99063f7989cedea01b300d0, 1080x1920, 30 fps, 123.5 s.
Everything below was measured or read by me (ffmpeg/ffprobe, numpy RMS, Whisper small.en, frames viewed). I cannot listen to audio; "heard" below means Whisper passes plus RMS/high-band envelopes. No file was modified except this report.

## Verdicts

| # | Item | Verdict |
|---|---|---|
| 1 | Calls and counts vs calls-3run.json / ducked.json | PASS (with an on-screen warning) |
| 2 | Caption words and speakers | **FAIL** |
| 3 | Captions locked to audio | PASS |
| 4 | Cut points in silence, no foreign fragment | PASS |
| 5 | Report-card fields traced, scopes, contradictions | **FAIL** |
| 6 | Loudness | PASS |
| 7 | Text overflow and overlap | PASS (tight spots noted) |
| 7b | End-card music tail | PASS |
| 8 | Names, titles, package.json | **FAIL** (small items) |

---

## 1. Calls and counts: PASS

- Spec lines against calls-3run.json (strict rule: call "smaller" only when all 3 readings runs shrink, runs_agree 3):
  line 0 noclaim / call null; c1, c2, c8, c9 straight; c3, c4, c5, c6, c7, c10, c11 downplaying. That is 7 smaller, 4 straight, 0 bigger, 11 claims; calls-3run says claims 11, made_smaller 7, made_bigger 0, unanimous_smaller 7. Match.
- Per-line heat in the spec equals calls-3run `score` on all 11 claims (1.4, 1.3, 1.6, 1.3, 1.3, 1.3, 1.6, 1.1, 1.1, 1.3, 1.7).
- I rechecked the strict rule from the raw runs: readings-1..3 shrink on rugaber-4,5,6,7,8,11,12 in all three runs; rugaber-2 and -3 are 0 of 3 (so "straight" although all three dial runs say downplaying). rugaber-1 is noclaim in dial-2 and dial-3 (2 of 3), consistent with video-dial-strict.json.
- Split sentence: the two caption lines with id rugaber-c7 (second has `cont: true`) count once. Card page 1 shows 11 rows, "Quite secure" once.
- Card verdict line "7 of 11 played it down." and on-screen "7 of 11 / PLAYED IT DOWN / 4 STRAIGHT" match.
- Ducked: ducked.json labels "Ducked" on rugaber-3..8 = 6 lines, all of them claims; spec answers.ducked 6 / asked 11, answer_row.ducked 6; screen "DUCKED: 6 OF 11". Match. (duck.log says "6 Ducked of 12" because it counts the noclaim line in the denominator; the card's 11 is the claim count.) The duck chip is on c2 = rugaber-3, the first ducked line. Match.
- Id naming: the spec uses rugaber-c1..c11 while the scoring files use rugaber-1..12 (c_n = rugaber-(n+1)). The spec's own deviation note calls c7 "rugaber-8". Consistent once mapped, but confusing.

Warning (seen on frames at 62.5, 76, 83, 89.5, 90.7 s): the chip row keeps "● STRAIGHT" and "DUCKED THE QUESTION" on screen for the whole answer (33.9 s to 91.2 s). So "● STRAIGHT" sits directly under seven captions whose call is "played it down", including the hottest line "So none of them took it as that consequential of news." at 89.5 s, and "DUCKED THE QUESTION" plus the dashboard box "DUCKED" sit under c8 to c11, which ducked.json marks "answers". The spec's deviation note (`lines[].badge`) says this is by design, but a viewer reads the chip as the call for the caption above it. Not a spec/file mismatch, so item 1 stays PASS; I would treat it as a real on-screen accuracy problem.

## 2. Caption words and speakers: FAIL

My passes: one word-level Whisper pass on final.mp4 audio, and about 110 short-chunk passes on clip.wav / src48.wav at tempo 1.0, 0.8, 0.7, 0.65, 0.6, plus 20 ms RMS and >3 kHz envelopes on the disputed spots.

Speakers: caption swap to "KEVIN WARSH FED CHAIRMAN" happens at 26.93 s, Warsh's first word onset is 26.91 s. All five Rugaber captions sit under "CHRIS RUGABER ASSOCIATED PRESS", all Warsh captions under Warsh. No caption on the wrong speaker.

Word findings:

| Spot (clip time) | Caption | What the audio evidence says | Result |
|---|---|---|---|
| 28.3-29.1 | "You might be disappointed **to hear** I did not..." | "disappointed **here**. I did not" in 24 of 24 short-chunk passes (all tempos, both clip.wav and src48.wav), and in clip.json, clipw.json, w2.json and my final.mp4 pass. Only src-whisper.json (the 140 s pass) has "to hear". The envelope has a weak voiced stretch 28.80-28.94 between "-pointed" and "here/hear" that could be "-ed" or "-ed to"; not decisive. | **FAIL**: evidence is against the caption; at best unresolved |
| 70.4-72.14 | "...my fellow governors, I heard about it from them." | "**I will say** I heard about it from them" in 9 of 10 short passes, in src-whisper.json and in my final.mp4 pass. Envelope: after the final /z/ of "governors" (70.30) there is a second sibilant at 70.62-70.70 (high band -39 dB) inside the phrase; "I heard about it from them" has no sibilant, "I will say" does. Resolved: he says "I will say". | **FAIL**: three spoken words missing; not a false start |
| 80.4-81.7 | "...from them is what the email said is what the president..." | "is **what they said in the**, what the email said is..." in 16 of 16 short passes, clip.json, clipw.json, src-whisper.json and my final pass (w2.json alone drops it). Envelope: a 160 ms sibilant + vowel ("said") at 80.90-81.18, a weak voiced tail, a 0.36 s pause 81.32-81.68, then "what the email said". Resolved: the false start is real and is left out of the caption. | Omitted false start; the description discloses "false starts are left out". Not counted as a fail on its own |
| 82.0-82.5 | "what the **email** said" | "email" (singular) in 16 of 16 short passes and all files except src-whisper.json ("emails"). | Resolved for the caption |
| 11.5-12.3 (asker) | "are you worried **it** undercuts your authority" | Split: "it" in 8 short passes + clip.json, clipw.json, w2.json; "that" in 8 short passes + src-whisper.json + my final pass. Same window flips with tempo. | **FAIL**: unresolved disputed word (also inside the description's quote) |
| 63.6-63.9 | "as I do frequently, **and** communicating with oversight..." | "and" in src-whisper.json, my final pass and 4 short passes; absent in clip.json, clipw.json, w2.json and 4 short passes that include the preceding words. Envelope shows 240 ms of continuous voicing after "frequent-" which fits either "-ly" or "-ly and". | **FAIL**: unresolved disputed word |
| 24.55-24.75 (output 26.05-26.25) | no caption | "Thank you." (-29 dBFS, 0.2 s) heard by every pass (clip.json, clipw.json, w2.json, src-whisper.json, mine). It falls after the question; Rugaber's last caption is still on screen, Warsh is on camera. | Spoken words not captioned (minor) |
| 42.24 | "**I** have a good relationship" | "I have" in 12 of 12 short passes; RMS onset 42.24 after 0.8 s silence. clip.json/clipw.json/src-whisper.json run it on as "..., have a good". | Resolved for the caption |
| 44.6 | "very good one" | No "a" in 15 short passes, w2.json, src-whisper.json. | Resolved for the caption |
| 55.18 | "**And** I'm quite secure" | "And" in all short passes. | Resolved for the caption |

Other captions match all passes word for word (ignoring Whisper's spelling of "Rugaber").

The Fed's published transcript (federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf, fetched, HTTP 200) is marked PRELIMINARY and holds only the opening statement, no Q&A, so it could not settle any of these.

Smallest fixes:
- c1 caption: have a person listen to clip 28.3-29.1. If it is "here", change to "You might be disappointed here. I did not receive one of those emails." (and the plan line, description quote and title option 3 follow).
- c8 caption: "As to emails that he sent to my fellow governors, I will say I heard about it from them." The scored line text in video-plan.json lacks these words too.
- "it"/"that" and "and": one human listen each at clip 11.5-12.3 and 63.5-64.0.
- Either caption the reporter's closing "Thank you." or leave it and say so.

## 3. Captions locked to audio: PASS

- Footage audio in final.mp4 against the source: cross-correlation in four windows (4-14, 30-40, 60-70, 80-90 s) gives the same lag, -15.0 ms from the mapping output = clip + 1.5 (r 0.97 to 0.99). Same lag everywhere, so no internal audio cut.
- Caption `at` against speech onsets (10 ms RMS, -45 dB threshold, on src48.wav): 17 of 18 lines within -0.02 to +0.02 s; the 18th (c6, 52.68) has no pause before it to measure. `until` against offsets: within 0.02 s except line 0 (until 27.75, speech ends 27.65).
- On-screen caption swaps, detected from frame differences in the caption area of final.mp4: +0.00 to +0.03 s from `at` + 1.5 for all 18 lines (first caption 2.77 s for an expected 2.74).
- Net: captions appear 0.00 to about 0.06 s after the spoken onset.

## 4. Cut points: PASS

- In point (clip 1.00 = src 23.00 = output 2.50). Source 50 ms RMS: -59 to -64 dB over src 21.55-23.15 (one -54/-56 bump of room noise at 22.4-22.8), "Thank you" onset at src 23.20 (-34 then -20 dB). In final.mp4: 2.50-2.65 s is -42 to -46 dBFS (bed plus room tone), speech rises at 2.70 (-32) and 2.75 (-14). The moderator's "Chris" tail (src 21.0-21.5, -52 to -57 dB) is 1.5 s before the in point. No fragment.
- Out point (clip 89.70 = src 111.70 = output 91.20). Source: "news" decays to -54 dB by src 111.40, then -59 to -62 dB through 111.75; the next voice starts at src 113.10. In final.mp4 the speech component falls to the floor by 90.95 s, 0.25 s before the cut. No fragment of the moderator or the next question.
- Note: the music bed swells from about -37 to -25 dBFS starting at 90.80 s, so it sits only 4 to 6 dB under the last 0.1 s of "news". Not a cut fault.

## 5. Report-card fields: FAIL

| Field on screen | Source | Scope | Finding |
|---|---|---|---|
| "7 of 11 / PLAYED IT DOWN / 4 STRAIGHT" + 11 rows with heat | calls-3run.json | 11 claims, 3 runs, strict | OK |
| "SELECTIVE ANSWER ×5 / Answers a narrower question." | video-dial(-strict).json `devices` on rugaber-2,3,5,7,11 | 11 claims, **one run** | video-dial's devices equal dial-1.json on every line. dial-2 has 4 (rugaber-2,3,7,8), dial-3 has 4 (rugaber-2,3,4,11). Per-line majority of the three runs gives 4 (rugaber-2,3,7,11). The card and the narration ("Five times, he answered a narrower question") rest on run 1 alone while the calls beside them use a 3-run rule. Not said anywhere. |
| "FAULTY REASONING None named" | verdict.json fallacies [] | whole answer | OK |
| "HOTTEST LINE · 1.7 None of them took it as that consequential..." | verdict.json line_stats.hottest seq 11, 1.7; calls-3run index 11 | line | OK ("So" dropped, ellipsis shown) |
| "WHAT HE DID WITH HIS CLAIMS: **5 of 11 made it smaller**; 5 made it smaller, 2 took credit or comforted, 4 plain" | spec report.use (narrower 5, credit 2, plain 4), derived from calls-3run `move` on the 7 smaller lines | 11 claims | **Contradiction on screen.** Page 1 says 7 of 11 played it down; calls-3run calls the same thing made_smaller 7; the narration over this very page says "Made smaller: the concern..." right after "Seven played it down". The 5 here is only the subset of the 7 whose move is selective/both (c4,c5,c6,c7,c10); the other 2 are "took credit or comforted". The viewer sees "7 played it down" and "5 of 11 made it smaller" with no explanation. Also this 5 is a different set of lines from the "Selective answer ×5" above it (c1,c2,c4,c6,c10). |
| "STYLE Calm reassurance, sidesteps the removal question" | verdict.json style_name = run 3's string (verdict3-3.json) | whole answer | The three runs gave three different strings ("Downplays the email, skips...", "Calm reassurance, skips...", "Calm reassurance, sidesteps..."). One of three; acceptable but single-run. |
| "HEAT 1.3 Proportionate" | verdict.json score 1.3 (runs 1.3, 1.4, 1.3) | whole answer | OK. Note verdict.json line_stats.score (mean of lines) is 1.4; the card uses the whole-answer verdict. Live dashboard ends at 1.3. |
| "LEANED ON 6 Reasoning / 5 Trust / 0 Emotion" | video-dial `appeal` | 11 claims, **one run** | Equals dial-1.json only. Per-line majority of the three runs: rugaber-3 and rugaber-12 are logos in 2 of 3, giving 7 Reasoning / 4 Trust. Same single-run issue as the moves. |
| "DUCKED: 6 OF 11" | duck-out/ducked.json | 11 claims, 1 duck run | OK. It sits two lines under nothing that conflicts, but note that ducked.json marks rugaber-2 ("did not receive one") as "answers" while the dial tags the same line "Selective answer". Different instruments, not explained. |
| not rendered | spec report.use.numbers = 6 | - | No source for "numbers: 6" (he cites no numbers; it equals the logos count). Not on screen (noUse/legend shows three items), but the spec value is wrong or mislabeled. |

Smallest fixes:
- Change the page-2 headline from "5 of 11 made it smaller" to a line that agrees with page 1, for example "7 of 11 played it down" with the legend "5 by answering a narrower question / 2 by taking credit or comforting / 4 plain", or drop the headline and keep the legend with the label "5 answered narrower".
- Take the Selective-answer count and the leaned-on counts from the same 3-run majority as the calls (4, and 7 / 4), or say on the card or in the description that they come from one run. If the move count becomes 4, narration line 4 ("Five times") and the description change with it.

## 6. Loudness: PASS

ffmpeg ebur128=peak=true: integrated -14.8 LUFS, LRA 4.2 LU, true peak -2.1 dBFS. loudnorm print: input_i -14.82, input_tp -2.07. Inside -14 to -15 LUFS and under -1.5 dBTP.

## 7. Overflow and overlap: PASS

Frames viewed: 1.0 (opening card), 5.0, 12.5-23 (question captions), 26.15, 30.5, 37, 44.5, 58.5, 62.5, 76, 83, 89.5, 90.7, 93, 103, 113, 120.5, 123.3.
- Opening card: quote, attribution and turn line all inside the frame, no overlap.
- Captions: nothing clipped or overlapping. Longest (output 61.1-68.6 s, three lines): measured ink bands at 1080x1920 are name line y 780-796, caption lines 805-835 / 841-871 / 877-907, chip row 914-955. Gaps 8 px above and 6 px below. Tight, no contact. Two-line caption at 58.5 s: gaps 11 and 9 px.
- The fourth question caption ("And also, are you worried about the focus on the Board of Governors...") is drawn in a visibly smaller size than the other captions; legible, no overlap.
- Card pages 1 to 3 and the end card: no overflow, no overlap. Pages 2 and 3 use only the left column (right half of the content area empty).

## 7b. End-card music tail: PASS

- 06.wav located in the mix by cross-correlation at 119.110 s; its speech ends at 121.93 s.
- Audio stream ends at 123.477 s (video 123.5 s): tail 1.55 s.
- Tail RMS -21.4 dBFS overall; 100 ms steps: -23, -21, -20, -18, -16, -19, -19, -18, -22, -23, -24, -29, -34. Fade over about the last 0.35 s, last 20 ms window -42 dBFS. No cut-off, no dead silence.

## 8. Names, titles, package.json: FAIL (small)

Pass:
- Official page (warsh.htm, HTTP 200): "Kevin Warsh, Chairman ... took office as chairman of the Board of Governors of the Federal Reserve System on May 22, 2026". On screen "KEVIN WARSH FED CHAIRMAN", card "Fed chairman", description "Chairman Kevin Warsh": consistent.
- The Fed's lower third in the footage (visible in the Short around 9.5-10.5 s and in src.mp4 at 30 s) reads "Chris Rugaber / Associated Press". On-screen name line, header and package match.
- Description quotes: all four are contiguous text of the spec captions, word for word (the question quote is captions 2 to 5 joined). Title quote "None of them took it as that consequential" is inside caption c11.
- Numbers: description 11 / 7 / 4 / five / 6 of 11 / 1.3 out of 5 and social text 7 of 11 / 6 of 11 / 1.3 of 5 equal the card.
- "after the Fed raised interest rates a quarter point": the Fed's preliminary transcript says "by unanimous vote, the FOMC decided to raise the federal funds rate by ¼ percentage point". OK.
- "no internal cuts": constant -15.0 ms audio lag across the footage confirms it.
- Narration: Whisper on 01..06.wav returns lines.md exactly; each fact equals the spec (style, 11 / 7 / 0, target.smaller, Selective answer n=5, heat 1.3).
- "accurate", "calibrated", "unproven": none in package.json, lines.md, card.json or the spec card/report.

Fail or open:
1. Title and social text say "Fed chair"; the official title is "Chairman" and the video says "Fed chairman". Fix: "Fed chairman on the president's email to governors: ..." (title, title_options 1 and 2, social_text).
2. The description's quotes are word for word from the captions, so they inherit item 2: "disappointed to hear" (evidence says "here"), and "worried it undercuts" (unresolved). Title option 3 quotes "I did not receive one of those emails", which is safe. Fix follows item 2.
3. Description: "of his 11 claims, 7 played down the concern that the president's email undercuts his authority". The spec's own target note says that target fits five of the seven (rugaber-4 to -8); rugaber-11 shrinks "the significance of the White House email to governors" and rugaber-12 "the email's impact on his authority". Fix: "7 played it down, most of them the concern that the president's email undercuts his authority".
4. Description: "false starts are left out". True for "is what they said in the"; but "I will say" (c8) is not a false start and is also left out. Fix with item 2.
5. Description: captions "checked against published quotes of the answer". CANNOT-VERIFY: nothing in /root/run records such a check, and the Fed's transcript has no Q&A yet.
6. Tags "inflation", "rate hike", "Trump", "FOMC" name things that are not said or shown in this cut (the clip says "the president"; the rate rise is context only). Judgment call for the owner.

## Notes on full-check/check-final.md

Its numbers that I re-measured agree with mine: loudness -14.8 LUFS / -2.1 dBTP, last word end 121.93 s, tail to 123.43-123.48 s, narration take placements, sync within about 10-15 ms. Its overall result is INCOMPLETE (5 NOT-MEASURED), and it does not test caption wording (its item 27 is left to the audit), which is where the main failure is.
