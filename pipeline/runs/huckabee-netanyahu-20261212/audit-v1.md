# Audit v1: Huckabee / Netanyahu Short (final.mp4)

Independent audit, 2026-12-12. Nothing was edited, uploaded or paid for. Measured on final.mp4 (1080x1920, 30 fps, video 119.000 s, audio 118.933 s), clip.mp4, src.mp4 and the run files. Mapping used: final = clip + 4.50 s (confirmed: Phillips's first-word onset clip 0.65-0.70 = final 5.15-5.20).

## 1. Calls and counts vs calls-3run.json: PASS
- Recomputed all 13 lines from runs/dial-1..3 and readings-1..3 with the strict rule in combine3.py: 0 mismatches against calls-3run.json (call and median score) and against spec-v1.json (call, heat, text). Totals: 13 claims, 5 bigger (lines 4, 7, 9, 10, 11), 0 smaller, 8 straight.
- On-screen running count, read from frames: "1 of 6" at 58.0, "2 of 8" at 70.0, "3 of 9" at 76.0 and 86.0, "4 of 10" at 90.0, "5 of 11" at 100.0, "5 of 12" at 108.4-108.6, "5 of 13" from about 108.7 through 109.3 and 109.7. Each equals the played-up count among completed lines.
- End screen at 112.0-115.5: 8 stated plainly / 5 made it bigger / 0 made it smaller; "5 claims inflated." All match.
- Note: readings majority says lines 3, 4, 5 shrink "Netanyahu's vow" (call_or = smaller) but the dial majority is not downplaying, so the strict rule gives 0 smaller. The "0 made it smaller" is by rule, not unanimity of the readings.

## 2. Caption words and speakers: PASS (with two flagged frames groups, see item 4)
- All 16 caption lines match CBS's closed captions (cbs-captions.xml 00:04:55.62 to 00:06:40.87) and the transcript embedded in the CBS page word for word; differences are punctuation only (commas, "U.S.-Israel" vs "US-Israel").
- "court cases filed" (clip 50.5-52.3): RESOLVED in favour of the caption. small.en on two short windows (44-60 and 49.2-59) both print "Court cases filed, usually dropped, often dismissed out of hand as ridiculous"; base.en and the whole-file small.en pass print "(A) court case is filed". CBS captions and the CBS page transcript both read "court cases filed", and the parallel list ("filed, usually dropped, often dismissed") fits the plural. Judged correct.
- "Said yesterday" (clip 7.0): Whisper disagrees with itself. small.en prints "he said yesterday" in 3 windows that include the preceding word and "said yesterday" in the whole-file pass and in 2 windows starting at 6.6 and 6.85. Audio: "Eisenkot" ends 6.72; 6.74-6.98 is at -44 to -51 dB with one bump of -39.6 dB at 6.86 (speech vowels here are -20 to -26 dB); "said" starts 7.00. No voiced "he". CBS captions: "Said yesterday". Resolved in favour of the caption.
- "Eisenkot": Whisper prints Eisenkart / Eisenhower / Eisenkartz; CBS captions and page give Eisenkot. Caption correct.
- "But it still is extraordinary pressure": base.en whole-file printed "it still is. It's extraordinary pressure"; small.en and base.en on 57.3-62.6 and 56-66 both print the caption wording; CBS agrees. Resolved.
- "Look, it's something we" (dropped by base.en whole-file): present in small.en, base.en window 86.6-98.6 and CBS.
- Speakers: Phillips's three lines sit under "TREVOR PHILLIPS CBS NEWS" (frames 10.0, 20.0); Huckabee's 13 under "MIKE HUCKABEE U.S. AMBASSADOR TO ISRAEL". No Huckabee caption is on Phillips's spoken line.
- Flag (picture, not words): CBS cuts to Huckabee at final 21.733 while the name line and caption stay Phillips's until 21.900 (5 frames, 0.17 s, both men silent). The reverse case at the close is in item 4.

## 3. Captions locked to audio: PASS
- Caption change in final vs spec `at` + 4.50: +0.00 to +0.03 s on all 16 lines (one frame).
- Caption vs first-word onset (30 ms RMS on clip.mp4): captions land in the pause before the line, early by 0.26 s (17.40 vs 17.66), 0.47 (22.84 vs 23.31), 0.53 (29.84 vs 30.37), 0.26 (38.83 vs 39.09), 0.41 (50.12 vs 50.53), 0.66 (62.00 vs 62.66), 0.38 (98.16 vs 98.54); one is 0.04 s late (87.04 vs 87.00). Every switch falls after the previous line's last word. If the house limit on an early caption is 0.5 s, the lines at 29.84 and 62.00 exceed it.
- Underlines seen drawing on their words at 61.0, 70.0, 86.0, 90.0.

## 4. Cut points: FAIL (picture at the close; audio is clean)
- In: clip 0.00-0.60 is -50 to -60 dB (50 ms RMS), onset 0.65. Source check: laughter ends by src 19.5 (clip -0.5). Clean.
- Out, audio: Huckabee's last word ends clip 105.18 (20 ms RMS: -47 at 105.16, -61 at 105.18); -59 to -66 dB from 105.18 to 105.70. Phillips's next question starts src 125.75 = clip 105.75, outside the close at clip 105.28. No audio fragment.
- Out, picture: CBS cuts the camera to Phillips at clip 105.20 = final 109.700. Footage stays up until 109.800. Three frames (109.700, 109.733, 109.767) show Trevor Phillips under the name line "MIKE HUCKABEE U.S. AMBASSADOR TO ISRAEL" and Huckabee's caption. That is a visible fragment of the next speaker and a wrong name under a face. The camera cut is 0.02 s after the last word, so there is no room to close on Huckabee without holding his last frame.

## 5. End-screen and header fields, scope, pivot framing: FAIL (one mixed-scope field)
Traced:
- Header "TREVOR PHILLIPS / If you had a message for him [Netanyahu], what would it be?": the last sentence of the question, word for word, bracket marked as an insertion. "him" is "the outgoing prime minister"; Huckabee's answer ("longest-serving prime minister in Israel's history") and Phillips's follow-up ("sympathetic to Mr. Netanyahu") confirm Netanyahu. Fair. The two premise sentences are shown as captions.
- 8 / 5 / 0 and "5 claims inflated.": calls-3run.json, whole answer, 3-run strict rule.
- "He leaned on: 2 reasoning / 0 trust / 11 emotion": spec lines[].appeal, which is run 1's dial. Run 2 reads 1 reasoning / 1 trust / 11 emotion. The 3-run majority is also 2 / 0 / 11, so the number holds, but the field is single-run while the calls are 3-run and nothing says so.
- "Declines, then pivots to grievance": verdict.json style_name (run 2's wording; the other runs say "Declines the question, pivots to grievance" and "Sidesteps, then pivots to grievance"). Kicker above it reads "What it did to the facts".
- Source line "Video and audio: CBS News, December 11, 2026. Scored by the LITMUS meter on December 12.": CBS page uploadDate 2026-12-11T15:44-05:00; runs scored 2026-12-12.
- Three words for one count: "Played it up" (dashboard), "Made it bigger" (end tile), "inflated" (bottom line). Same 5.

FAIL: the dashboard "HEAT" number under "HEAT · LINE BY LINE". It shows per-line heat (2.3, 2.8, 2.2, 2.0, 3.6, 1.8 in the frames read), then at final 108.23 it switches to 3.0, the whole-answer verdict score (verdict.json score 3, runs 2.9 / 3 / 3), and holds it to the close at 109.8 with no change of label. The last line's own heat (2.0) is never shown. Per-line and whole-answer scope under one label, unsaid. This looks like template behaviour (stills-check item 11 "live heat equals card heat"), so it may be a ruling for Max rather than a rebuild.

Pivot framing: supported. Question premise is Netanyahu's promise; answer lines 1-5 (clip 17.4-46.4, 29 s) are about Netanyahu, lines 6-11 (46.4-87.0, 40.6 s of an 87.8 s answer) are about Trump, his court cases, "Trump derangement syndrome" and the Washington Post. All three verdict runs name a red herring on "President Trump has experienced very much the same thing in America" and all three style lines say "pivots to grievance". Caveats: "He talked about TRUMP" leaves out that he answered first (duck reading: line 1 "answers", 0 ducked) and spent 29 s on Netanyahu; the Short shows the whole answer, so the viewer sees it. The intro background (first.jpg) is the blurred first frame, which is Phillips, under "Asked Huckabee about" and "He talked about".

## 6. Loudness: PASS
ebur128 peak=true: integrated -14.7 LUFS, true peak -2.2 dBTP, LRA 6.6 LU.

## 7. Overflow and overlap: PASS with flags
Frames looked at: 1.2, 2.6, 4.7, 4.85, 10, 20, 45, 49.5, 58, 61, 70, 76, 86, 90, 100, 109.3, 109.7, 110.5, 112, 112.5, 115.5, 117, 118.5, 118.9.
- No text overlaps other text, no clipping, nothing cut by the frame.
- Flag: intro arrowhead (2.6 and 4.7 s) ends inside the "HE TALKED ABOUT TRUMP" box, about 17 px past its right edge and roughly 6-8 px from the "P", in the same orange (visual estimate from a 1:1 crop).
- Flag: the three-line caption "I've often said, if President Trump walked across the surface of" (75.4-86.6) runs to x = 894, 7 px past the column's right edge (footage and rules end at x = 887). Touches nothing.
- Flag: a grey bar appears left of the last caption from about 108.9 at x 32-42, outside the 60 px left margin.
- Underlines at 61, 70, 86, 90 sit under their own words and clear the next line.
- End screen 112.5 and end card 117 / 118.5: clean.
- stills-check item 17 FAIL lists card pages after the close; those pages are not in final.mp4.

## 7b. End-card music tail: PASS
100 ms RMS 116.0-118.7: -31 to -45 dBFS, no gap. Fade from -43 at 118.70 to -60 at 118.90; audio stream ends 118.933, video 119.000. No cut-off, no dead silence. Builder's end_tail.txt (-35.3 dBFS, PASS) agrees.

## 8. Names, titles, package: PASS with one flag
- CBS page (HTTP 200): title "Extended interview: Mike Huckabee on Eisenkot's call with Trump, what's next for Netanyahu"; description "Mike Huckabee, the U.S. ambassador to Israel, told CBS News' Trevor Phillips that the new Israeli Prime Minister Gadi Eisenkot ..." and "Benjamin Netanyahu"; duration 23:17; uploadDate 2026-12-11. All four names and both titles confirmed. No party label on screen.
- package.json: quotes match the captions; "13 claims, 5 played it up, none played it down, 8 straight", "3.0 out of 5, Mixed Signals", "11 of the 13 lines leaned on emotion", "no line as ducked", "critics as irrationally hostile to Trump" (video-readings.json message-9 inflates_what) all trace. social_text numbers match.
- Flag: "the man he replaced, Benjamin Netanyahu, has vowed to bring his government down" is stated in LITMUS's own voice. In the files it rests only on Phillips's question ("promised to do all he can to bring down Mr. Eisenkot"); the CBS page description does not state it. "On Dec. 11, 2026 ... asked" is the publication date; the recording date is not in the files.

GATE: FAIL items 4, 5
