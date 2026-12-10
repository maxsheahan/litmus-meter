# Independent audit v3: final.mp4 (LITMUS Short, Warsh / Rugaber, Dec. 9, 2026 news conference)

Audited 2026-12-10. final.mp4 md5 adbbcb252848ac60ed8c4c7cf9cd10c3, 1080x1920, 30 fps, video 125.400 s, audio 125.376 s.
Method: frames pulled with ffmpeg and viewed (output 0.3, 1.0, 1.8, 2.45, 2.6, 2.75, 2.95, 3.1, 3.5, 4.3, 4.37, 4.43, 4.5, 6, 10, 15, 22, 26, 29.3, 30, 33.4, 34, 35.0, 36.1, 36.5, 40, 45.5, 45.75, 46.3, 47, 49.5, 51, 53, 55.9, 56.5, 58.5, 59.3, 62, 66, 70.5, 72, 76.5, 80, 82.5, 86, 87.5, 88.8, 89.25, 89.5, 90.9, 91, 91.6, 92.5, 92.6, 92.75, 92.9, 93.05, 93.5, 95, 100, 105, 110, 114, 118, 121.5, 124); a 10 fps pixel scan of the chip row and of the gray box from 30 to 94 s; audio cross-correlation of final.mp4 against clip.wav and the six narration takes; RMS; ebur128; whisper-cli small.en on final.mp4 (30-60 s, 70-93 s) and on clip.wav (4.2-9.4 s). I cannot listen; "heard" means Whisper plus RMS. No web lookups. No file modified except this report.

Timing map confirmed: template LEAD = 0, so output = 4.4 + (clip − 1.0) = clip + 3.4. Picture: a footage cut at clip 4.733 appears at output 8.133 (+3.400). Sound: clip.wav matches final.mp4 at +3.426 s at six points (clip 2, 10, 30, 50, 70, 85; correlation 0.95-0.98), so the sound runs 26 ms behind picture and captions. That is below what a viewer notices (lip-sync tolerance is about ±45 ms).

## Verdicts

| # | Item | Verdict |
|---|---|---|
| 1 | Per-line calls and counts vs calls-3run.json | PASS |
| 2 | Captions vs transcript; asker line; intro question verbatim | PASS |
| 3 | Captions locked to audio | PASS |
| 4 | Cut points in silence; intro join | PASS |
| 5 | Card fields traced; page 2 headline = page 1 count | PASS (v2 FAIL fixed) |
| 6 | Loudness and true peak | PASS |
| 7 | Text overflow and overlap | **FAIL (minor)**: in the intro, "CHANGE THE SUBJECT?" runs past its box |
| 7a | Live badge, duck chip, gray Ducked box | PASS (v2 FAIL fixed) |
| 7b | Underlines on picked words, timed to them | PASS (with notes) |
| 7c | End-card music tail | PASS |
| 8 | Names and titles | PASS |

**Both v2 FAILs are fixed.** Card page 2 now reads "7 of 11 played it down" (frames 105 and 110), the same as page 1. The chip row now follows the claim scored last, and the duck chip and box clear when c8 scores (see 7a).

---

## 1. Calls and counts: PASS
calls-3run.json: claims 11, made_smaller 7, made_bigger 0; straight on indices 1, 2, 8, 9 (c1, c2, c8, c9); smaller on 3-7, 10, 11 (c3-c7, c10, c11). The spec calls match line for line (c1/c2/c8/c9 straight; c3-c7, c10, c11 downplaying).
On screen:
- Page 1 (frames 93.5, 95, 100): "7 of 11 / PLAYED IT DOWN / 4 STRAIGHT". Rows: ● Did not receive one 1.4, ● Talks with the president 1.3, ▼ A good relationship 1.6, ▼ Happy to engage 1.3, ▼ His remit is broader 1.3, ▼ Interested in his views 1.3, ▼ Quite secure 1.6, ● Heard from governors 1.1, ● They told me 1.1, ▼ Said publicly before 1.3, ▼ Not that consequential 1.7. Every glyph and score equals calls-3run.json.
- The live box counts up correctly as claims score: "5 of 8" (76.5), "5 of 9" (82.5), "6 of 10" (89.5), "7 of 11" (it reaches 7 of 11 during the dissolve at 92.9).
- No line was played up anywhere, which matches made_bigger 0.

## 2. Captions and the intro question: PASS
- Spec captions against words.json and my own passes: the differences are the disclosed ones in transcript-fixes.md ("to hear" for whisper's "here"; "And I'm quite secure"; "I will say"; the false start "what they said in the" left out of c10; "I have a good relationship"). My small.en pass on final.mp4 hears "disappointed here", "I will say I heard about it from them", "is what the email said is what the president has said repeatedly publicly", "So none of them took it as that consequential of news". These carry over unchanged from v2, where they were accepted and disclosed. The description now says "where reports quoted them".
- The asker's lines (output 6, 10, 15, 22, 26) are set in the upright asker style under "CHRIS RUGABER ASSOCIATED PRESS". No Warsh label or chip appears on them. The name line switches to "KEVIN WARSH FED CHAIRMAN" with c0 (frame 29.3).
- Intro question: "So I just have to ask about the president’s email to governors over the weekend." Whisper small.en on clip 4.2-9.4 gives "So I just have to ask about the president's email to governors over the weekend can you". It matches word for word and equals spec caption 2. The label "AP ASKED THE FED CHAIRMAN:" is correct.

## 3. Caption lock: PASS
I compared the frame where the caption changes (from a pixel diff of the caption band) with the speech onset in final.mp4 (20 ms RMS). Measured offset = audio onset minus caption on:
- c2 "My judgment": caption 36.200, onset about 36.20-36.23 → **+0.02 s**
- c4 "I personally": caption 49.300, onset 49.32 → **+0.02 s**
- c8 "As to emails": caption 70.500, onset 70.53 → **+0.03 s**
- c11 "So none": caption 89.300, onset 89.33 → **+0.03 s**
Caption change frames fall exactly on spec `at` + 3.4 (31.267, 36.2, 45.667, 49.3, 52.333, 56.1, 58.6, 70.5, 76.233, 82.233, 89.3). Whisper on final.mp4 puts "I will say … from them" at 73.9-75.0 and "and they" at 76.24, so c8 and c9 are bounded correctly. words.json is wrong by about 2-3 s in that stretch (whisper.cpp interpolation), so it is not a reliable reference there. My passes agree with the spec, not with words.json.

## 4. Cuts and intro join: PASS
- Footage in at clip 1.00 (output 4.40). RMS stays at -35 to -45 dBFS from 4.35 to 4.60, and speech ("Thank you") starts at 4.65. The largest sample-to-sample step in 4.3-4.5 s is 0.0038 (−48 dBFS), with no step outlier, so there is **no click**.
- Picture: a straight cut from the dark blurred intro to the paper layout at frame 4.400. No white frame sits at the join. The 0.12 s white flash in the intro (18 % opacity at 3.08 s, intro-warsh.html `kick`) is a designed beat inside the intro, not at the join.
- Footage out at clip 89.70 (output 93.1). Warsh's "news" decays by clip 89.4 (output 92.8). The out-point falls in the gap, under the card dissolve. There are no internal cuts.

## 5. Card fields: PASS
| Field on screen | Source | Match |
|---|---|---|
| Header "CHRIS RUGABER / Does the president's email undercut you?" | spec card.header: the Producer's paraphrase of the question, not a quote (no quote marks) | OK |
| Page 1 headline 7 of 11, 4 straight, 11 rows, scores | calls-3run.json | yes |
| Page 2 "SELECTIVE ANSWER ×4" | report.moves n=4 (3-run majority, recomputed in audit v2) | yes |
| Page 2 "Faulty reasoning: None named" | report.fallacies [] | yes |
| Page 2 "Hottest line · 1.7 / None of them took it as that consequential…" | max score 1.7 = index 11 in calls-3run.json | yes |
| **Page 2 "What he did with his claims: 7 of 11 played it down"** | template v67 counts the downplaying calls | **equals page 1 (v2 FAIL fixed)** |
| Page 2 strip and legend "3 answered narrower / 4 took credit or comforted / 4 plain" | report.use; per-line use c5, c7, c10 narrower; c3, c4, c6, c11 credit; c1, c2, c8, c9 plain (same as audit v2's majority recompute). 3 + 4 = 7 | yes; strip order matches lines |
| Page 3 style "Calm reassurance, sidesteps the removal question" | report.style (one run; accepted in v1 and v2) | as before |
| Page 3 Heat 1.3 Proportionate | report.heat | yes |
| Page 3 Leaned on 7 Reasoning / 4 Trust / 0 Emotion | spec appeals: logos c1, c2, c5, c8, c9, c10, c11; ethos c3, c4, c6, c7 | yes |
| Page 3 "DUCKED: 6 OF 11" | duck-out/ducked.json: rugaber-3 ducks, -4 to -8 carried "Ducked" (6); rugaber-1 is noclaim and excluded | yes |
| Narration numbers | starts 93.11, 98.11, 103.51, 109.01, 112.91, 121.01 by cross-correlation of the vo-v1 takes; equal to starts-v3.txt; text unchanged from v2 (audited there) | yes |
Carried-over note: page 2 shows "Selective answer ×4" and "3 answered narrower" on the same page. Both are correct but count different things: the move tag fires on c1, c2, c6, c10, while "narrower" means smaller + selective. Audit v2 accepted this. An attentive viewer might ask why it says 4 in one place and 3 in the other.

## 6. Loudness: PASS
ebur128 on final.mp4: integrated **−14.7 LUFS**, LRA 4.4 LU, true peak **−2.1 dBFS**.

## 7. Overflow and overlap: FAIL (minor, intro only)
- **Intro 2.35-3.05 s:** the "DID THEY ___?" slot cycles answer? / dodge? / change the subject? On the "CHANGE THE SUBJECT?" beats (frames 2.6 and 2.95), the dark slot runs about 25-30 px past the right edge of the paper box (box edge x≈1020, slot to x≈1047). It also enters the right-rail button zone of the Shorts player. Each beat lasts about 0.115 s, so it reads as a flicker, but it is a real overflow. Smallest fix: cap the slot with `max-width` or shrink it on that word (for example `font-size` × 0.85 when the text is longer than 12 characters), or widen #bot's box to the slot. Re-render the intro only.
- Intro, other frames (0.3, 1.0, 1.8, 3.1, 3.5, 4.3, 4.37): the question box wraps in 3 lines inside its box; "AP ASKED THE FED CHAIRMAN:" and LITMUS mark are clean; the final "DID THEY ANSWER?" box is clean.
- Captions: the longest is the 3-line c7 continuation (frame 66, full-res). The last line ends about 15 px above the chip row with no contact. All the others are 1-2 lines with clear space.
- Chip row: "● STRAIGHT" / "▼ PLAYED DOWN" plus "DUCKED THE QUESTION" fit at x 60-588 with no overlap (frames 45.5-72).
- Card pages 1-3 (93.5-118): no overflow. Pages 2 and 3 still use the left column only, as in v2.
- End card (121.5, 124): "READ THE FULL STORY / litmustimes.com / Video and audio: Federal Reserve Board, news conference of December 9, 2026. Scored by the LITMUS meter on December 10." Clean.

## 7a. Live badge and duck: PASS
10 fps scan of the chip row and the gray box (output 30-94):
| Output | Chip row | Gray box | Claim scored last (spec until + 3.4) |
|---|---|---|---|
| 30.0-35.7 | empty | empty | none |
| 35.8 | ● STRAIGHT | empty | c1 straight (35.76) |
| 45.5 | ● STRAIGHT + DUCKED THE QUESTION | 45.6 fades in, 45.7 DUCKED | c2 straight (44.80) and ducked |
| 48.6 | ▼ PLAYED DOWN + DUCKED | DUCKED | c3 (48.58) |
| 48.6-75.5 | ▼ PLAYED DOWN + DUCKED, unbroken | DUCKED, unbroken | c3-c7 (c4 51.64, c5 55.90, c6 57.76, c7 69.88) |
| 75.6 | ● STRAIGHT, duck gone | "5 of 8 PLAYED IT DOWN" | c8 straight, answers (75.56) |
| 88.9 | ▼ PLAYED DOWN, no duck | 6 of 10 | c10 (88.90) |
| 92.7-93.1 | dissolve to card | 7 of 11 during the dissolve | c11 (92.80) |
- At every change, the badge equals the call of the claim scored last.
- The duck chip and box show only from c2's score to c8's score, with no blink between the ducked claims c2-c7 (one unbroken run, 45.5-75.5). They never appear under c1, c8, c9, c10 or c11 after those score.
- By design (v67), the badge under a caption in progress is the previous claim's call. Examples: "● STRAIGHT" under c3's caption at 45.75-48.5, "▼ PLAYED DOWN" + duck under c8's caption at 72-75.5, "● STRAIGHT" under c10's caption at 82.2-88.8. That is the spec'd behaviour. It is short, and it is corrected the moment the line ends.
- Note: c11 (the title quote, hottest 1.7) scores at 92.80, 0.1 s after the close fade starts (body scoreAt 88.4 > close 88.3). Its own landing, with the live box at 7 of 11, heat 1.7 and the call pulse, is seen only through the dissolve (frame 92.9). The chip under it reads ▼ PLAYED DOWN from c10, which happens to be the same call. Not a fault, but the strongest line gets no clean landing. Moving the close 0.3 s later would fix it.

## 7b. Underlines: PASS (notes)
- Spec marks sit on c1 "did not receive one of those emails", c3 "a good relationship", c4 "happy to engage", c5 "broader than ours", c6 "always interested", c7 "quite secure", c10 "what the president has said repeatedly publicly", c11 "took it as that consequential". That is **8 caption lines**, 32 of 164 answer words = 19.5 %. The brief says 9 lines. picks.json lists c3-c7 and c11 (plus empty c2); the c1 and c10 marks are in the spec but not in picks.json.
- Frames show each underline under exactly those words: 33.4 "did not", 35.0 "…receive one of", 45.75 "a", 46.3 "a good rel…", 59.3 "quite", 55.9 "broader than ours", 88.8 "…repeatedly", 89.25 "…publicly", 90.9 "took it", 91.6 "took it as that / conse…". Colour follows the call: gray on straight c1, teal on the downplayed lines.
- Timing: the underline draws across with the speech, typically 0.1-0.4 s behind the spoken word. Example: "quite" is spoken about 58.95 and underlined by 59.3. Two marks run past their caption: c1 at1 = clip 32.96, while the caption leaves at 32.80, so the underline is still on "emai…" when c2 replaces the caption at 36.2 and never completes "emails". c10 at1 = 85.96, while the caption leaves at 85.90. A viewer is unlikely to notice. The fix is to clamp at1 to `until`.

## 7c. End tail: PASS
Narration take 06 is placed at 121.01 (cross-correlation), and its speech ends 2.75 s into the take, at about **123.76**. Music: dip at 123.8-123.9 (−31 dBFS), then −15 to −22 dBFS at 124.0-124.8, fading through −23, −27, −31, −36 dBFS at 125.0-125.3. Audio ends 125.376. Tail ≈ **1.6 s**, audible, then a ≈0.6 s fade, not cut off.

## 8. Names and titles: PASS
"KEVIN WARSH FED CHAIRMAN" on every answer frame, and "Kevin Warsh / Fed chairman" on the card. "CHRIS RUGABER ASSOCIATED PRESS" on the asker's lines, and "AP ASKED THE FED CHAIRMAN" in the intro. Both agree with the earlier run (transcript-fixes.md: the Fed's own lower third reads "Chris Rugaber, Associated Press"). package.json says "Fed chairman" in the title, title_options and social_text, and the description reads "where reports quoted them". I made no web lookup.

## Other notes
- The intro bottom line says "Did they answer?" (plural "they") for a single speaker. It is a stylistic choice, not an error.
- The gray or teal vertical bar left of the caption at each call landing (frames 36.1, 55.9, 90.9) is the template's pulse. It is intended.
- A concurrent `full-check` whisper job from another session was running on this machine during my audit. It did not touch final.mp4.

## Judgment
Nothing here should block an unlisted upload. Both v2 FAILs are fixed and visibly correct: page 2 now says "7 of 11 played it down", matching page 1 and the narration. The chip row now tracks the claim scored last, and the duck chip and box clear cleanly when c8 scores. Counts, card fields, captions, sync (about 20-30 ms), loudness (−14.7 LUFS / −2.1 dBTP) and the end tail are all in spec. The one FAIL is cosmetic and brief: on two ~0.1 s flicker beats in the intro, "CHANGE THE SUBJECT?" overruns its box and reaches the player's button rail. Fix it before a public release, but it does not affect the facts. Two smaller items are worth doing in the same re-render. First, c11, the title quote and hottest line, only scores during the card dissolve. Second, the c1 underline never finishes "emails" because its at1 runs past the caption.
