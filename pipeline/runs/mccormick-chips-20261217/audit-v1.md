# Independent audit v1: McCormick / chips Short (final.mp4, 62.07 s)

Auditor did not build this. Measured with whisper.cpp small.en (about 40 passes and slices of clip.wav / clip-70), 5 to 20 ms RMS envelopes, ffmpeg ebur128, and frames of final.mp4 / src.mp4 that were looked at. Nothing in /root/run was changed except this file.

| # | Item | Result |
|---|------|--------|
| 1 | Calls and counts vs calls-3run.json | PASS |
| 2 | Caption words and speakers | PASS (notes) |
| 3 | Captions locked to audio | **FAIL** |
| 4 | Cut points in silence | PASS |
| 5 | On-screen fields traced, scopes | **FAIL** |
| 6 | Loudness | PASS |
| 7 | Text overflow / overlap / safe area | **FAIL** |
| 7b | End-card music tail | PASS |
| 8 | Names, titles, party | PASS |
| P | package.json checks | PASS (one sub-claim not verified) |

## 1. Calls and counts: PASS
- calls-3run.json: 6 claims, made_smaller 1 (index 3, runs_agree 3), made_bigger 0. Index 0 and 5 have call_or "smaller" but strict call "straight".
- spec-v1.json lines: straight, straight, straight, downplaying (line 4, "lagging chips"), straight, straight. card.verdict "1 of 6 played it down."; report.use narrower 1 / bigger 0; answers ducked 6 / asked 6.
- end-data.json: same six calls and heats (1.5, 1.3, 1.7, 1.8, 2, 1.3), heat 1.9, band Grounded, ducked 6, payoff "1 shrunk. Ducked 6 of 6."
- package.json: "ducked, on 6 of 6 lines. Of his 6 claims, 1 played it down ... 0 played it up. ... 1.9 out of 5, Grounded."
- verdict.json score 1.9 Grounded (three runs: 1.9, 1.8, 1.9). duck-out/ducked.json: 6 of 6 labelled Ducked (3 "ducks", 3 "aside" carried from a ducking line).
- All six lines sit inside the window (16.82 to 48.30 of 48.38).

## 2. Caption words and speakers: PASS, with notes
Whole-file passes (default and -bs 8 -bo 8), three long slices, clip-70 both ways, and about 25 targeted slices.
- "You know, do you have anything": heard in 13 of 24 of my passes that cover it (every slice starting at 10.5 s or later, plus the 5 to 17 s and 10 to 30 s slices); dropped in the whole-file passes and in slices starting 8 to 10 s. Acoustic evidence: a separate 0.24 s voiced burst at clip 11.38 to 11.62, then a 0.24 s gap, then the next word at 11.86; an isolated 11.3 to 12.3 s slice returns "Um, you know,". So a filler is spoken before "do"; "You know" is supported. Note: one tight slice suggests there may also be an "um" before it (not captioned; disfluency only).
- "And the president's": 7 of 10 passes. "But the more advanced": 9 of 12. "And so I won't": 7 of 13, plus 1 "So I won't", 5 "I won't". All three conjunctions are majority readings; the whole-file passes are the ones that drop them.
- Minor disagreements that do not change the captions: one pass "President has been" (others "President's been"); two passes "unverified report" (others "reports"); slice-end artefact "I won't don't respond".
- spec-v1.json lines, package.json quotes and out/dash-spec.json pages carry the same words. On-screen body captions differ only in capital "President's" and commas ("and I think, wisely,").
- Speakers: dash pages U001 to U005 are host, U006 to U010 guest. Frames: MARTHA MACCALLUM · FOX NEWS label through "Do you think it's true?" (final 21.93 s); label switches to DAVE MCCORMICK · SENATOR, R-PA on the same frame "Well," appears (final ~21.97 s). No caption seen under the wrong name at 6, 9, 12, 14, 17, 20, 22.5, 24.5, 28, 33.5, 37, 43, 46, 50.5, 53.3 s.

## 3. Captions locked to audio: FAIL
Audio onset = clip.wav RMS onset + 5.30. Caption time = first frame of final.mp4 showing the word (30 fps, so ±0.033 s).

| Word | Audio onset (clip) | Audio in final | Caption first seen | Offset |
|---|---|---|---|---|
| "There's" (first question word) | 0.175 | 5.475 | ~5.47 to 5.50 | 0 to +0.03 s |
| "You know, do" | 11.38 | 16.68 | ~16.43 | **about 0.25 s early** |
| "Well," (first answer word) | 16.82 | 22.12 | ~21.97 | **about 0.15 to 0.18 s early** |
| "lagging" | 31.25 | 36.55 | ~36.33 | **about 0.22 s early** |
| "unverified" | 47.00 to 47.02 | 52.30 to 52.32 | ~52.30 | 0 to -0.02 s |

Cause: the dash2 body takes Whisper word start times (out/dash-spec.json: "You know, do" page t0 11.12, "Well," 16.64, "lagging" 31.03), and after a pause Whisper puts the word start inside the preceding silence. clip.wav is silent (below -85 dB) from 30.80 to 31.22 and from 16.44 to 16.81, and below -58 dB from 11.04 to 11.37. spec-v1.json's note that "caption times start on 10 ms RMS speech onsets" is true of spec-v1 lines (11.38, 16.82) but the body on screen is rendered from dash-spec.json, not from those. "reports" is also not on its onset (dash 47.65 vs audio 48.02), not frame-checked.
Fix: snap each word t0 that follows a pause to the RMS onset in clip.wav (at least 11.38, 16.82, 31.25; check the rest the same way). Also the three tokens "You know, do" appear as one unit at once.

## 4. Cut points in silence: PASS
- In point: clip-70 shows the previous word ending at 5.03 to 5.06 s (clip -0.17 to -0.14), room tone -50 to -60 dB until "There's" at clip 0.175. final.mp4 speech stem is silent to 5.30, room tone 5.32 to 5.46, speech onset 5.48. No clipped word.
- Out point: src.mp4 (clip t = src 115.2 + t): "reports" decays to -76 dB by src 163.55 (clip 48.35), "but" starts at src 163.58 to 163.59 (clip 48.38 to 48.39), full level at 163.63. clip.wav is digital silence from 48.365. stems/speech.wav is digital silence from 53.65; final.mp4 53.65 to 53.79 reads -36 to -43 dB (music bed only), then a music hit at 53.80. No fragment of "but".
- Notes: the gap is about 0.04 s, not the "0.1 s" the spec's cut_note says, and "but" starts at clip 48.385, not 48.42. clip-70.mp4 is also digital silence after 53.57 s, so it does not carry the original continuing sound; I used src.mp4 instead.

## 5. On-screen fields traced and scoped: FAIL
Traced and fine:
- Question card (intro, end screen, spec card.header, intro-data, end-data all identical): "Reporting from Chinese media that President Trump promised more chips to China. Do you think it's true?" Every word is MacCallum's, in her order ("There's" and "in their meetings at the G20" dropped, middle sentences dropped). It is attributed ("They asked:", "Asked · Martha MacCallum") and does not assert the report is true. Her caveat "not been substantiated on the White House side" is left out of the card, but it is spoken and captioned in the body and stated in the description.
- "Ducked 6 of 6" = ducked.json 6 of 6 lines. "1.9 of 5 heat" = verdict.json 1.9. Thumbnail "Trump-China chip promise? Ducked" is a question, asserts nothing; series tag "Did he answer?".
- Body context line "McCormick on the report that Trump promised China more chips" describes the report, does not assert it.

Failures / scope mixing:
1. **Body and end screen contradict each other on whether he answered.** The last body readout, visible from the "And so I won't" line through the final body frame (checked at 50.5, 53.3, 53.6, 53.63 s), reads "ANSWER SO FAR (still speaking): INDIRECT". The next frame is the end screen "DID MCCORMICK ANSWER? DUCKED IT · DUCKED 6 OF 6". dash-spec.json's final state "REFUSED" is timed at 48.36, 0.02 s before the body closes at 48.38, so it never shows. dash's own scorecard counts "indirectly answered" as partial, not as not answered. Two different analyses (dash2 exchange analysis vs the meter's duck reading) are shown as one result.
2. **"DUCKED 6 OF 6" has no unit on screen.** One compound question was asked; the 6 are answer lines, 3 of them "aside" lines carried from a neighbouring line. end-data.json even names the field "questions": 6. A viewer can read it as six questions ducked. package.json says "on 6 of 6 lines" correctly.
3. The body's emphasis gauge ends on "Overplay · importance of advanced chips" (dash analysis) while the description says "0 played it up" and the meter's one finding is a play-down. Same two-analyses mix.
4. Minor: end screen says "SOUNDED CALM" where the band everywhere else is "Grounded". The body carries an "UNEDITED" badge while the answer is trimmed mid-sentence (no internal cut; the description discloses the trim).

Fix: make the final body state show before the close (move the REFUSED / final update earlier than 48.36, for example at the end of "reports" minus about 1 s, or hold the body), or reconcile the dash "INDIRECT" interim label with the duck reading; add the unit to the end line ("Ducked on 6 of 6 lines").

## 6. Loudness: PASS
ebur128=peak=true on final.mp4: integrated -14.3 LUFS, true peak -2.3 dBFS, LRA 10.6 LU.

## 7. Overflow, overlap, safe area: FAIL
Frames looked at: 0.1, 1.2, 2.6, 5.2; 6, 9, 12, 14, 17, 20, 22.5, 24.5, 28, 33.5, 37, 43, 46, 50.5, 53.3, 53.6; 56, 58.2, 61.5.
- Intro: fine. Card x 60 to 868, y 270 to 620; "DID MCCORMICK ANSWER?" box y ~1300 to 1500. All readable.
- Body: fine. Everything within x 60 to 860, y ~280 to 1490; nothing clipped or overlapping. Fox's own burned-in chyrons are in the footage ("COMMERCE SEC LUTNICK TO TESTIFY ON NVIDIA TOMORROW", later "DAVE MCCORMICK (R-PA) | SENATE FOREIGN RELATIONS COMMITTEE / NOW: MCCORMICK ON NVIDIA NATL SECURITY CONCERNS"); source's, small at this footage size.
- **End screen (56 s and 58.2 s):**
  - Headline "DID / MCCORMICK / ANSWER?": "MCCORMICK" runs from x ~66 to ~1060 of 1080, about 200 px past the x 860 limit and about 20 px from the frame edge.
  - The "DUCKED IT" stamp covers the lower half of "ANSWER?"; the word is only partly readable.
  - "THE STORY" tag sits at x ~740 to 1020, past 860.
  - Question card box runs to x ~888 (its text ends ~830, fine). "SOUNDED CALM 1.9 OF 5 HEAT" ends at about x 860 to 940 (the last word "HEAT" is at or past the limit).
- End beat at 61.5 s ("READ THE FULL STORY / litmusreport.com / source line"): fine, x ~130 to 925 centred; "STORY" ends ~925, slightly past 860.
- Thumbnail (not in the video, noted): "MCCORMICK" runs to x ~1062 of 1080; "CHIP PROMISE?" is set so tight it reads as "CHIPPROMISE?".
Fix: shrink or re-break the end headline so "MCCORMICK" ends by x 860, drop the stamp below "ANSWER?" or let it overlap only blank space, move the "THE STORY" tag left of 860.

## 7b. End-card music tail: PASS
50 ms RMS of final.mp4: 59.0 to 59.5 s -39 to -48 dB (quiet passage, not silence), 59.6 to 61.4 s -30 to -39 dB, then a smooth fall from -34 dB at 61.40 to -55 dB at 61.90 and out by the file end (62.07). Fade is about the last 0.65 s. No digital silence before the fade, no abrupt cut.

## 8. Names, titles, party: PASS
- Fox chyron in src.mp4 (frames at src 60 s and 150 s): "DAVE MCCORMICK (R-PA) | SENATE BANKING COMMITTEE" and "| SENATE FOREIGN RELATIONS COMMITTEE"; lower third "the Story with Martha MacCallum".
- mccormick.senate.gov: title "Home - U.S. Senator Dave McCormick", "Senator Dave McCormick for Pennsylvania". foxnews.com/shows/the-story: title "The Story | Fox News", "Martha MacCallum" 48 times.
- Spellings across spec-v1, dash-spec, package, thumb, intro-data, end-data, fx/meta, video-plan: only "McCormick" / "MCCORMICK", "MacCallum", "R-Pa." / "R-PA", "Republican, Pennsylvania". No variants.
- Builder's own srt has the host: "He is one of those who will be questioning Commerce Secretary Howard Lutnick ... at the Banking Committee hearing", which supports the description.

## package.json: PASS
- Description line 1 is `https://litmusreport.com/`.
- Quoted question and answer match spec-v1 caption lines word for word (on-screen dash captions differ only in "President's" capital and commas).
- Title names McCormick and Trump by name; description gives full names and titles.
- Counts match item 1. social_text matches.
- Not independently verified: the quoted continuation "but I do think the President's made clear that those most advanced chips cannot fall in the hands of the Chinese" (clip-70 is silent there; src.mp4 confirms speech does resume at clip 48.39, I did not transcribe it).

VERDICT: FAIL (items 3, 5, 7)
