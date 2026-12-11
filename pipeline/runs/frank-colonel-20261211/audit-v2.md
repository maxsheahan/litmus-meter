GATE: PASS

# Independent audit: Frank / Wicker Short, rebuild v2, /root/run2/final.mp4 (md5 6ba1bf85747ebac6c36c0455d37e1efe), 2026-12-11

Auditor did not build the Short. Nothing in /root/run2 was changed except this file. Nothing uploaded.
I cannot listen; "from the audio" means Whisper passes, 40-100 ms RMS envelopes and cross-correlation. No item fails. The notes at the end are not gating; two of them are judgement calls the owner may want to see.

Measured mapping: final t = clip2 time + 1.95 (cross-correlation at four points, +1.95 each; the spec rule gives +1.94). clip2 time 1.0 = clip.mp4 34.0, as stated. 1080x1920, 60.43 s. Close fade starts 30.14, card pages from 30.4 / 39.1 / 48.5, end card 56.0.

## 1. Calls and counts vs calls-3run.json: PASS
- calls-3run: line 0 "smaller" (3 of 3), line 1 "smaller" (3 of 3), line 2 "straight" (dial downplaying 3/3, shrinks false 3/3, so strict = straight). claims 3, made_smaller 2, made_bigger 0.
- spec-v2 lines: downplaying, downplaying, straight; heats 1.4 / 1.7 / 1.6 = medians of the runs (1.4, 1.3, 1.4 / 1.8, 1.7, 1.7 / 1.5, 1.6, 1.6).
- Card page 1: "2 of 3 PLAYED IT DOWN, 1 STRAIGHT", rows 1.4 / 1.7 / 1.6. Page 2: "2 of 3 played it down".
- Narration (Whisper on the final): "Three claims, two played it down, none played it up." package.json: "of his 3 claims in this answer, 2 played it down"; social_text "2 of 3 claims played it down. Language 1.3 of 5."
- Window: the three scored lines are spoken at clip2 6.99-26.32, inside the cut 0.56-28.60.

## 2. Caption words and speakers: PASS, with one note
Passes run by me (small.en): clip2.wav 0.5-29; 0.62-12; 5.5-29 at 0.85x; final.mp4 audio from 2.4 s (with music).
- All clean-audio passes agree with the captions word for word except one stray word: all three passes that cover the start hear "I just you I think you should answer the question" where the caption has "I just, I think you should ...". The "you" is a false start the caption drops; the description now says the captions leave out stutters.
- The music-mixed pass alone hears "I'm just" and "Chairman it the general"; the clean passes do not. Resolved for the captions.
- "15-6" is printed "15 6" / "15-6" by the passes; the caption is right. "I just," was resolved in audit v1 (two bursts at clip 33.72 and 33.96, now clip2 0.72 and 0.96, visible again here).
- Speakers: Wicker's captions run 2.77-8.93 s, Frank's 8.93-30.5 s. Wicker's last word ends before Frank's "Chairman" (clip2 6.99, a 0.3 s gap of -53 to -58 dB before it). No Frank caption sits on the chairman's words and none of the chairman's on Frank's.

## 3. Captions locked to the audio: PASS
Caption change times on 30 fps frames against spec at + 1.94: +0.11, +0.02, 0.00, +0.03, +0.03 s. Spec "at" values sit on the measured onsets in clip2.wav (0.72, 6.99, 13.20, 22.20 all rise from below -47 dB within 40 ms). The first caption is 0.11 s behind the first word (it comes up with the footage); nothing appears before its words.

## 4. Cut points in silence: PASS
- In, clip2 0.56: the chairman's dropped "...someone of" ends by 0.36 (-34 dB at 0.36, -41 at 0.40); 0.44-0.68 is -49 to -57 dB; "I" rises at 0.72 (-17 dB). In v2-card-voice.mp4 the track is digital silence to 2.50, then -62 / -54 / -53 / -52 dB, then the first word at 2.66 (-13 dB). No fragment of the dropped words is audible.
- Out, clip2 28.60: "officer." ends about 26.3; in the render 28.3-30.4 is -41 to -54 dB, digital silence from 30.5; narration starts 30.54. The next speaker ("Senator Moody.") is at clip 64.6 = clip2 31.6, outside the file. No internal cut (constant offset at four points; the machine check matched every footage frame to clip2).

## 5. Card fields traced: PASS, with notes (no field mixes scopes)
Every number on the card is over the three lines in the window.
- Header: ROGER WICKER / "You've dodged it now three times. It's unusual." In quote marks, and it is a contiguous run of his words in the clip; only the capital Y is added.
- Page 1: counts and heats from calls-3run.json (item 1).
- Page 2: "SELECTIVE ANSWER x2 / Answers a narrower question." = the tags of the two played-down lines (dial move selective_answer on lines 1 and 2 in all runs; line 2 "both" in run 1). "Faulty reasoning: None named" = verdict fallacies []. "Hottest line 1.7 / The colonel, also a very seasoned operational..." = line 2. "2 answered narrower, 1 plain" = lines[].use.
- Page 3: style "Gives a reason, not the answer" (verdict.json; runs: "Explains the choice, not whether unusual", "Gives a reason, not the answer", "Gives the reason, not the answer"); heat 1.3 Proportionate (runs 1.3 / 1.3 / 1.3); "Leaned on 1 Reasoning, 2 Trust, 0 Emotion" = appeals logos / ethos / ethos (line 3: ethos in 2 of 3 runs); "DUCKED: 3 OF 3" = duck-out/ducked.json (1 direct, 2 carried from wicker-1, none voided).
- report.use.numbers = 1 is not drawn anywhere: page 2 shows only "2 answered narrower" and "1 plain". It still matches no line (use sums to 4 for 3 claims).
- Opening card (same card.json as v1): the quote is line 1 without "Chairman,"; the turn line is checked under point (a) below.

## 6. Loudness: PASS
ffmpeg ebur128=peak=true: I = -14.9 LUFS, true peak -2.2 dBTP.

## 7. Text overflow and overlap: PASS, with one note
Every 5th frame tested for ink outside x 60-888, y 230-1500; the five captions, three card pages, opening and end card read on frames. No text outside the box, no text over text on any held frame (30.2-30.5 s is the cross-fade into the card).
- Note: the call bar left of the caption (x 32-41, y 805-908) is 19-28 px outside the left edge on 13 sampled frames between 14.8 and 30.2 s. Not text. Same as v1.

## 7b. End-card music tail: PASS
06.wav starts 56.01, lasts 2.881 s, ends 58.89; the file ends 60.43: tail 1.54 s. 100 ms RMS after the line: -26, -21, -19, -20, -20, -22, -25, -21, -19, -24 dB (59.0-59.9), then -26, -28, -31 dB to the end. Music audible, fades, no cut-off, no dead silence.

## 8. Names, titles, party labels: PASS
Official pages fetched by me earlier today (HTTP 200, no host refused): armed-services.senate.gov/about/members "Chairman Roger F. Wicker (R - MS)", "Tim Kaine (D - VA)"; senate.gov/senators "Wicker, Roger F. Mississippi Republican", "Kaine, Tim Virginia Democratic"; armed-services.senate.gov/hearings "Lieutenant General Patrick D. Frank, USA to be general and Commander, United States Northern Command/Commander, North American Aerospace Defense Command ... Date: 12/10/26".
- Short: "ROGER WICKER R-MISS., CHAIRMAN", "PATRICK FRANK ARMY LIEUTENANT GENERAL", opening card "Lt. Gen. Patrick Frank · Senate hearing, Dec. 10", end card "U.S. Senate Committee on Armed Services, December 10, 2026". package.json: "Lt. Gen. Patrick Frank, the Army general nominated to lead U.S. Northern Command", "Sen. Tim Kaine (D-Va.)", "the chairman, Sen. Roger Wicker (R-Miss.)". All correct.

## The points you asked about
(a) Words outside the window.
- The footage itself never says what "the question" is: the chairman says "answer the question ... It's unusual." The only on-screen statement of it is the opening card, up for 2.5 s: "The chairman had asked three times if it was unusual to have a colonel investigate the strike." That is accurate against the wider clip (his asks at clip 5.2, 21 and 30-39, the third being the one partly shown) and its past perfect marks it as earlier; "the strike" comes from the pitch, not the tape.
- Narration line 3 ("Made smaller: the charge that appointing a colonel to investigate was unusual") uses the meter's wording; the charge itself is in the window ("It's unusual."), the "appointing a colonel to investigate" part is from the earlier asks via the brief and the opening card.
- The duck reading judged line 1 against "How typical is it for it to be someone of" (duck-out/ducks.json "asked"), the clause the cut drops. Same question in substance as the one the opening card states, so the "Ducked" chip and "DUCKED 3 OF 3" hold, but the exact words they were judged against are not in the Short.
- The description's order of events (Kaine first, the chairman twice more, then the shown line) matches the tape. Its quote of the chairman starts at "I just," with no mark that the turn began earlier, and it says the Short shows "the chairman's third ask"; it shows the end of it.
- I judge all of this disclosed well enough to pass: the card and narration state nothing false, and the Short says on screen that the asks came before.
(b) Who is on camera under each label (one camera change in the footage, at 9.87 s): 2.50-9.87 Wicker close-up, nameplate "MR. WICKER CHAIRMAN" legible; 9.87-30.5 Frank. ROGER WICKER label 2.77-8.93: Wicker on camera throughout. PATRICK FRANK label 8.93-30.5: Wicker still on camera for the first 0.94 s (8.93-9.87, the Senate camera lags Frank's first word "Chairman,"), then Frank. No Kaine anywhere in the footage.
(c) Chips: the first chip ("PLAYED DOWN") appears at 14.73 s, 5.8 s after the last ROGER WICKER caption has gone. No chip is ever under a ROGER WICKER caption.
(d) Last call: "PLAYED DOWN" (claim 2's call) stays under the third line, "and I directed this officer to be our 15-6 officer.", from 24.17 to 28.27 s; at 28.27 it changes to "STRAIGHT" with the grey bar, next to "DUCKED THE QUESTION", and stands 1.87 s at full strength before the fade at 30.14. So the line called Straight sits over a Played-down chip for 4.1 s while it is being spoken. This is the v66 rule (one badge, the call of the claim scored last, landing at the claim's last word), and the card states it correctly ("1 STRAIGHT", grey dot on "I directed this officer"). Flagged for the owner; not failed.
(e) In-point: no fragment audible (item 4). Fairness: the dropped clause is the chairman's own abandoned restart of the same question, and Frank's whole reply to the turn is kept, so I see no unfairness to Frank. What the viewer loses is the question form ("How typical is it..."); what remains is an instruction and an assertion, with the question supplied by the opening card.
(f) Earlier notes: the description now says "asked whether it was unusual" and no longer claims the captions were checked against the Senate's; fixed. report.use.numbers is now 1 and is drawn nowhere.

## Other checks
- All three titles name Wicker and Lt. Gen. Frank; the quoted words in titles 1 and 3 are verbatim.
- Description line 1 is https://litmustimes.com/; both quoted blocks match the spec captions character for character (checked in code).
- "accurate", "calibrated", "unproven": none in package.json, spec-v2.json, card.json, vo-v2/lines.md.
- Narration: the six lines are spoken as written and each fact is in the spec (style, 3 / 2 / 0, target.smaller, Selective answer n=2, heat 1.3).
- No number of wounded anywhere. "Six killed", "March 1", "Kuwait" come from the pitch; not verified by me against an official page.
- social_text.py exits 0; tags 215 characters; "Tim Kaine" tag removed.
- spec-check.json differs from spec-v2.json only by opening.secs. The machine check's 9 NOT-MEASURED rows are stem and package rows; items 20 (loudness, peak, ending) and 22-23 are covered above by measurement.

## Notes, none gating
1. (d) above: Played-down chip under the Straight line for 4.1 s before the call flips.
2. (a) above: package.json `description`: "then said:" could be "then said, in part:" (or open the quote with "..."), and "shows the chairman's third ask" could be "shows the end of the chairman's third ask".
3. (b) above: PATRICK FRANK label over Wicker's face for 0.94 s at 8.93-9.87.
4. "Ducked 3 of 3" is one direct duck and two carried; the description says so, the screen does not.
5. spec `report.use.numbers` = 1 matches no line; harmless while noUse is set.
6. The call bar sits 19-28 px left of the safe box.
