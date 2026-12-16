# Independent audit: final.mp4 (Trump / Zelensky step-down Short), v1

Auditor did not build the video. Scratch work in /root/audit-scratch. Nothing else in /root/run was changed.
Time mapping measured by cross-correlation of clip.wav against final.mp4 audio: clip second c is heard at final c + 5.017 (nominal + 5.000; audio is 17 ms late, under one frame).

## 1. Calls and counts: PASS
- spec-v1.json has 24 lines: 4 by Steve Holland (no call) and 20 by Trump. All 20 Trump lines match calls-3run.json one for one on text, call and score (script compare: 20 of 20 OK).
- Counts: overplaying 4 (claims 5, 13, 14, 17 of 20: "for forever" 3.3; "he'd have the whole country" 3.4; "I wouldn't have even had to make a deal" 3.3; "a million people ... or dead" 3.1), downplaying 0, straight 16. calls-3run.json header: claims 20, made_bigger 4, made_smaller 0.
- package.json: "4 of 20 claims played it up", "none played it down; 16 were straight", "3.4 out of 5, Mixed Signals". verdict.json score 3.4, band Mixed Signals, line_stats.lines 20. The three verdict runs read 3.4, 3.4, 3.3.
- Note: claims 10, 15 and 18 were read "bigger" by one run of three (call_or = bigger) and are shown as straight by majority; dial-2 alone calls claim 15 overplaying. The field runs_agree is 0 on every line (looks unfilled).

## 2. Caption words and speakers: PASS (with word flags)
Speakers, looked at on frames: final 17.6 "Is this..." under STEVE HOLLAND REUTERS; 18.5 "Well, then he should do it. Let him do it. He talks about it." under DONALD TRUMP PRESIDENT; 20.5 "Do you take this seriously?" under STEVE HOLLAND REUTERS; 22.5 "Well, let him do an election. You know, there's no election." under DONALD TRUMP PRESIDENT. Frames at 8, 30, 45, 60, 77.45, 87, 100, 110, 115.5 all carry the right name. No caption under the wrong name.

Words where the readings disagree (W1 = clip.json, W2 = words.json, W3 = my own short Whisper windows, CBS = subs.vtt):
| Caption | Whisper | CBS | Caption follows |
|---|---|---|---|
| "We at Reuters" | W1 "We we have Reuters" | "We at Reuters" | CBS |
| "if it would help end the war" | W1 "if it helped in the war"; W3 "if it would help end the war" | same as caption | CBS (+W3) |
| "Well, then he should do it. Let him do it." | W1/W2 "well that he should do something?"; W3 "well that he should do it" ("Let him do it" absent in all three) | "Well, then he should do it. Let him do it." | CBS only. The title quote "Then he should do it" rests on CBS's "then"; every Whisper pass hears "that". Spoken over the reporter. |
| "Do you take this seriously?" | W1, W2, W3 all "Do you think this seriously" | "take" | CBS. Three machine passes disagree with it; "take" is the grammatical reading. Not checked by a human ear. |
| "Well, let him do an election. You know, there's no election." | W1 "let him do it. I mean, you know, there's no election"; W3 "let him do it on action you know there's no" | "Well, let him do an election. There's no election." | Hybrid: CBS for "an election", Whisper for "You know" |
| "you just start a war and you could, you could be" | "you just ... you could you could" (W1, W3) | "you'd just start a war. And you could be" | Whisper |
| "We didn't delay" | same | "And we didn't delay" | Whisper |
| "I mean, he's not, look, ... right? A whole country." | same | "Look, ... a whole country, a whole country." | Whisper |
| "You know, somebody said" | same | "Somebody said" | Whisper |
| "in mental institutions, or dead" | "are dead" | "or dead" | CBS |
| "And you have people that have fled" | W1/W2 "Yet people"; W3 "and you have people" | "And you have people" | CBS (+W3) |
Spelling: caption "Zelensky"; CBS "Zelenskyy". No disagreement changes the sense of a scored line except possibly "then/that" in the title quote.

## 3. Captions locked to the audio: PASS
Caption start (spec `at`, clip s) minus speech onset (10 to 20 ms RMS on clip.wav). Positive = caption late.
| Line | at | onset | offset |
|---|---|---|---|
| "Thank you, sir." | 0.40 | 0.35 | +0.05 |
| "Is this..." | 12.50 | 12.42 | +0.08 |
| "I mean, he's not, look" | 33.08 | 33.09 | -0.01 |
| "And it was surrounded" | 42.33 | 42.26 | +0.07 |
| "Now you've got 25%" | 49.96 | 49.86 | +0.10 |
| "And he has about 25% less land." | 72.30 | 72.64 | -0.34 (early) |
| "So if you can think" | 75.48 | 75.44 | +0.04 |
| "And he's got a million" | 93.16 | 92.92 ("And"; next word 94.04) | +0.24 |
| "And you have people" | 101.96 | 101.87 | +0.09 |
| "That should have never" | 106.83 | 106.71 | +0.12 |
8 of 10 within 0.12 s. Worst: "And he has about 25% less land." appears 0.34 s before its first sound (silence, -55 to -70 dB, from 71.68 to 72.62); the frame at final 77.45 confirms the caption is already up. Trump's onset on "Well, then he should do it" (at 12.90) cannot be separated by RMS because he speaks over the reporter; CBS's caption boundary is 12.85.

## 4. Cut points in silence: PASS
- In: clip 0.24 to 0.345 is room tone at -37 to -45 dB; "Thank" starts at 0.350 (-24 dB, then -16). In final.mp4, 5.30 to 5.36 rises from -53 to -31 dB (short fade-in) and speech starts at 5.37.
- Out: "much" decays -30 dB at clip 111.43, -44 at 111.46, -50 or lower from 111.47 to 111.88. In src.wav the silence continues (-45 to -65 dB) until "The one bad thing" starts at clip 112.24 (-19 dB). clip.wav itself is only 111.91 s long, so that sentence is not in it. In final.mp4 speech ends at 116.47 and the track is at -46 dB at 116.48 when the end screen starts (116.467). No fragment of the next sentence.
- Note: the footage in final.mp4 closes at clip 111.46 (body 111.16), not at the spec's voice.end 111.86. The end screen starts on the same 10 ms that the last word finishes, with no breath after it; the word itself is whole.

## 5. End screen and intro numbers traced: PASS (scope flags below)
- Intro (1.2, 2.6, 5.0 s): "THEY ASKED: Do you take this [offer to step down] seriously?" and "DID TRUMP ANSWER?". intro-data.json carries the same string. The words asked on tape are "Do you take this seriously?" (CBS reading, see item 2); the bracketed gloss is editorial and marked as such. The gloss shortens "step down and not seek reelection if it would help end the war" to "offer to step down".
- End (117.5 to 121): "ASKED · STEVE HOLLAND", same question, "DID TRUMP ANSWER?", stamp "DUCKED IT", "DUCKED 20 OF 20". duck-out/ducked.json has 20 entries, all labelled "Ducked": 3 read as "ducks" (claims 1, 6, 13) and 17 as "aside" carried from those three. end-data.json: ducked 20, questions 20.
- End card (124): "READ THE FULL STORY", "litmusreport.com", "Video and audio: CBS News, December 15, 2026. Scored by the LITMUS meter on December 16." Matches spec endcard and source_line.
Scope flags:
1. "Ducked 20 of 20" counts 20 lines of one answer to one question. No unit is on screen, and end-data.json names the denominator "questions": 20. A viewer can read it as 20 questions.
2. Claim 1 ("Well, then he should do it...") was spoken over "Is this...", before "Do you take this seriously?" was asked, yet it is counted as ducking that question.
3. Body panel "HEAT · LINE BY LINE": from final 115.2 (or earlier) to the close it reads 3.4/5 while the caption is "That's what angers me so much." tagged "● STRAIGHT". That line's own heat is 2.0; 3.4 is the whole-answer verdict. The line's 2.0 was not on screen in any frame I sampled (115.2, 115.5, 116.0, 116.4).
4. end-data.json payoff "4 claims inflated. Ducked 20 of 20." is not on screen in the sampled frames.

## 6. Loudness: PASS
ffmpeg ebur128 peak=true on final.mp4: integrated -14.3 LUFS, true peak -2.3 dBFS, LRA 4.5 LU. Agrees with check-spotlight.json S6.

## 7. Text overflow / overlap on frames: FAIL (one item, strict reading)
Frames looked at: intro 1.2, 2.6, 5.0; body 8, 17.6, 18.5, 20.5, 22.5, 30, 45, 60, 77.45, 87, 100, 110, 115.5 plus panel crops at 35.0, 37.9, 38.6, 86.0, 87.0, 87.6, 89.5, 114.0, 115.2, 116.0, 116.4; end 116.6, 117.5, 119, 120.5, 121, 122.5, 124, 124.9.
- FAIL: end beat, final 119 to 121: the "DUCKED IT" stamp covers the lower half of the word "ANSWER?" in "DID TRUMP ANSWER?". This is text over text. It looks like a deliberate stamp-on-headline design and the word can still be made out, so the owner may choose to waive it; by the rule as written it fails.
- Everything else is clean: no clipped text, no caption over a face, long captions shrink and fit (3 lines at 87). Intro cards sit over a blurred backdrop of Trump (card over the blurred forehead), not over a readable face. "THE STORY" tag sits above the question card without touching its text.
- End card reads litmusreport.com.

## 7b. End-card music tail: PASS
RMS in 0.25 s steps from 122.0: -34, -33, -36, -42, -39, -38, -37, -39, -37, -41, -41, -52 dB. Last 0.5 s in 50 ms steps: -42, -38, -42, -42, -46, -49, -62, -50, -57. Music is audible to about 124.7 and fades over the last 0.25 s. No cut-off and no dead silence. Audio stream is 124.928 s against 125.000 s of video (72 ms short).

## 8. Names and titles: CANNOT-VERIFY (asker's name)
- Donald Trump, President: PASS.
- Steve Holland is Reuters' White House correspondent: confirmed in general; a Reuters G20 story dated Dec. 14, 2026 carries "Reporting by Steve Holland and Andrea Shalal", which places him on this summit.
- That Steve Holland asked THIS question: CANNOT-VERIFY. Evidence in the files: (a) the asker says "We at Reuters" on tape (CBS captions and audio); (b) pitch.md asserts the name and says "the next reporter calls the question 'Steve's question'", but the word "Steve" does not occur anywhere in /root/scout/subs.vtt (whole 55:41 stream) or src.srt, so that claim is not backed by any file here; (c) the split screen shows the asker from behind and cannot identify him; (d) CBS labels him only "AUDIENCE:". Two web searches found no transcript or Reuters story naming the asker. pitch.md itself says to confirm against the Reuters byline before putting the name on screen and otherwise to label him "Reuters"; no file records that confirmation.
- Strength: plausible (Reuters, White House pool, on the G20 byline) but inferred, not shown. The name is on screen for the whole body (header "STEVE HOLLAND", caption label "STEVE HOLLAND REUTERS"), on the end screen ("ASKED · STEVE HOLLAND"), and in the description and tags.

GATE: FAIL items 7

Non-failing observations worth knowing:
- Item 8 is CANNOT-VERIFY: the asker's name rests on inference. "Reuters" alone is the label the tape supports.
- Call badges and the HEAT number land at a line's last word and stay into the next line. Seen: "▲ PLAYED UP" and 3.3 under the straight line "I mean, he's not, look..." at final 38.6; "▲ PLAYED UP" and 3.3 under the straight line "You know, somebody said..." at final 89.5 (gone by 91.0). For a second or two a badge sits under a caption it does not describe.
- The last line's panel shows the whole-answer 3.4 under "HEAT · LINE BY LINE" (item 5, flag 3).
- "Ducked 20 of 20" has no unit (item 5, flag 1).
- "take this seriously" and the title's "then he should do it" follow CBS's captions against every Whisper pass; worth one listen by ear.
- "And he has about 25% less land." appears 0.34 s before it is spoken.
- Overall heat 3.4 (Mixed Signals) sits above the per-line mean of 2.3 (Grounded); verdict.json says it was raised for three fallacies.
- package.json tags include "Vladimir Putin", who is not named in the clip.
- The end screen starts on the instant the last word ends (no pause).
- Web sources used for item 8: gvwire.com/2026/12/14/western-leaders-denounce-putin-over-ukraine-at-trumps-g20/ (Reuters byline).
