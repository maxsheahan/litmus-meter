GATE: FAIL (items 2, 8)

# Independent audit: Frank / Wicker Short, final.mp4 (v1), 2026-12-11

Auditor did not build the Short. Nothing in /root/run was changed except this file. Nothing uploaded.
I cannot listen to audio; "from the audio" below means Whisper passes, 5-40 ms RMS envelopes, spectrograms and cross-correlation.

Measured mapping (differs from the brief): footage in final.mp4 at time t = clip time t - 1.95 (cross-correlation of clip.mp4 audio against final.mp4 at five points: +1.96 each; v1-card-voice.mp4 +1.95). The template has LEAD=0, so there is no 0.5 s lead-in; the brief's "t - 2.45" and producer.md step 7's "close = 0.5 + ..." are stale. Close = 63.15, card pages at 63.15 / 72.15 / 81.45, end card 89.45, file end 94.04. Audio, picture and captions all use the same +1.95, so nothing is out of sync.

## 1. Calls and counts vs calls-3run.json: PASS
- calls-3run: lines 0-3 "smaller" (runs_agree 3), line 4 "straight" (dial downplaying 3/3 but shrinks false 3/3, so strict = straight). made_smaller 4, made_bigger 0, claims 5.
- spec-v1 lines: downplaying x4 (wicker-c1..c4), straight x1 (c5); heats 1.4 / 1.3 / 1.4 / 1.6 / 1.4 = medians of the three dial runs (checked per run).
- Card page 1 (frame 66 s): "4 of 5 PLAYED IT DOWN, 1 STRAIGHT", five rows 1.4 / 1.3 / 1.4 / 1.6 / 1.4, the fifth with the grey straight dot. Page 2: "4 of 5 played it down".
- Narration (Whisper on final 63.3-94): "Five claims, four played it down, none played it up." package.json: "of his 5 claims in these answers, 4 played it down"; social_text "4 of 5 claims played it down. Language 1.3 of 5."
- Window: all five scored lines are spoken at clip 14.44-59.32, inside the cut 0.55-61.6. No scored line is outside the window.
- Note: all three dial runs put move selective_answer on line 5 as well; the card and narration say x4 (the four played-down lines). Internally consistent, stated here for the record.

## 2. Caption words and speakers: FAIL (attribution of the call chips); words resolved
FAIL part. The call chips of Frank's claims sit directly under captions labelled ROGER WICKER R-MISS., CHAIRMAN:
- 22.77-27.00 s: "ROGER WICKER R-MISS., CHAIRMAN / You've already said that. No, but it's unusual. / [PLAYED DOWN] [DUCKED THE QUESTION]"
- 31.90-41.97 s: the same two chips under "How typical is it for it to be someone of...", "I just, I think you should answer the question because you've dodged it now three times." and "It's unusual."
- About 14 s in total. Claim 1's PLAYED DOWN chip first appears at about 22.65-22.7 s, 0.1 s before Frank's caption is replaced by Wicker's, so for claim 1 the viewer sees the call only under the chairman's name. A still of any of these frames reads as "Wicker played it down / ducked the question". Crops at 22.9, 23.3, 26.9, 41.8 s confirm.
- This may be the v66 "live badge in a single answer clip" behaviour; if Max has ruled that layout acceptable under the asker's caption, only he can waive this. As built, it attributes the call to the wrong man on screen.

Words. Passes run by me (small.en): clip.wav from 0.3 s, from 12.4 s, 20.4-40.4 s; final.mp4 audio from 2.45 s (with music); plus 0.8x and 1.0x slices of the disputed spans. Also read: clip.json, words.json, /root/scout/pulls.json and pullw.json, the Senate captions.
Words the passes disagree on:
- "No," in "You've already said that. No, but it's unusual.": present in 6 passes (three of mine, the final-audio pass, both wider-pull transcripts), absent in 3 (clip.json and my two 20.7-25.3 slices). Audio: after "that" (ends about clip 21.96) there are three separate short bursts at 22.12, 22.32 and 22.64, then a 0.55 s pause (22.8-23.35), then "it's unusual". A reading without "no" leaves bursts unexplained; "no, but, but" fits. Resolved in favour of the caption. The second "but" is a stutter the caption drops.
- "I just," in the third ask: present in 6 passes, absent in 3. Audio: after "someone of" (ends 33.36) and a pause, two short bursts at 33.72-33.80 and 33.96-34.08 before "I think" at about 34.2. Resolved in favour of the caption. Three passes also hear a stray "you" ("I just, you, I think"), dropped by the caption.
- "do" in "But do answer": one pass (on the music-mixed final) hears "to answer"; all clean-audio passes and the Senate captions say "do". Resolved: "do".
- Stutters heard by several passes and dropped by the captions: "But but do answer", "the the colonel", "Senator, that it could be". None changes meaning. The captions are clean verbatim, not stutter-for-stutter.
- "O-6": passes print '06 / 06 / o6; "15-6": passes print 15-6 or '15, '06. The builder's "O-6 colonel" and "15-6 officer" are right (pay grade O-6; AR 15-6).
- Whisper vs Senate captions (not a pass disagreement, all 9 Whisper readings agree): Whisper "it could be a general officer or it could be a O-6 colonel" / Senate "IT CAN BE A GENERAL OFFICER OR AN 06 COLONEL"; Whisper "our 15-6 officer" / Senate "THE 15-6 OFFICER". The Senate captions are condensed stenography (they also drop "But", "No, but", "of... I just", "now"). I cannot settle could/can and our/the by ear; the unanimous Whisper reading is what the Short shows.
Speakers: every caption label follows the voice. Frank's captions end before Wicker's words start (c1 caption off 22.77, Wicker's "You've" at 22.79; c2 off 31.90, Wicker at 31.88; Wicker's "It's unusual." off 41.97, Frank's "Chairman" at 41.94). No speaker caption sits on the asker's line.

## 3. Captions locked to the audio: PASS
Caption change times measured on 30 fps frames against spec at + 1.95: +0.05, +0.02, +0.01, +0.01, -0.02, 0.00, +0.02, +0.03, +0.01, +0.03, +0.02, +0.02 s for the 12 lines. Spec "at" values sit on the measured voice onsets in clip.wav (40 ms RMS rises at 0.70, 12.71, 14.44, 25.05, 29.93, 33.72, 39.99, 46.20, 55.20). Offset: at most 0.05 s late, never early by more than 0.02 s.

## 4. Cut points in silence: PASS
- In, clip 0.55: 50 ms RMS -46 / -52 / -53 / -55 / -52 dB over 0.40-0.65; Kaine's "Chair." ends by 0.38 (-30 dB), Wicker's "But" rises at 0.66-0.70. In v1-card-voice.mp4 the first sound is at 2.60-2.65 s (-35, -17 dB) after -58 / -49 dB: no fragment of Kaine.
- Out, clip 61.60: Frank's "officer." ends 59.3; 59.4-62.0 is -48 to -59 dB throughout. Next speaker ("Senator Moody.") starts at src 150.6 = clip 64.6, outside the clip. In v1-card-voice.mp4 the footage audio is -42 to -53 dB from 61.3 to 63.4 and digital silence from 63.5; narration starts 63.55. No internal cut (cross-correlation offset constant at five points).

## 5. Card fields traced: PASS, with notes (no field mixes scopes)
Scope: the scored plan is exactly Frank's five lines inside the window; Kaine's question and Frank's first reply are context in the brief only. Every card number is over those five lines.
- Header "ROGER WICKER / Is that unusual, a colonel rather than a higher rank?": a condensation of spec.asked, shown under his name without quote marks. His words, shortened; not verbatim.
- Page 1 "4 of 5 played it down, 1 straight" and rows: calls-3run.json (item 1).
- Page 2: "SELECTIVE ANSWER x4 / Answers a narrower question." = the four played-down lines' tags; "Faulty reasoning: None named" = verdict.json fallacies []; "Hottest line 1.6 / The colonel, also a very seasoned operational officer..." = line 4, median 1.6; "4 answered narrower, 1 plain" = lines[].use.
- Page 3: style "Answers a different question, calmly" = 2 of 3 verdict runs (third: "Restates the choice, never characterizes it"); heat 1.3 Proportionate = verdict runs 1.3 / 1.3 / 1.2; "Leaned on 2 Reasoning, 3 Trust, 0 Emotion" = lines' appeal (logos c2, c3; ethos c1, c4, c5); "DUCKED: 5 OF 5" = duck-out/ducked.json (3 direct, 2 carried from wicker-3; none voided).
- Notes: (a) "Ducked 5 of 5" counts two carried asides; the screen does not say so (pipeline rule 4b allows it). (b) The made-smaller line is narrated ("Made smaller: the charge that picking a colonel to investigate was unusual", word for word calls-3run lines 0 and 2) but is not printed on any card page. (c) spec report.use has "numbers": 2, which matches no line and makes use sum to 7 for 5 claims; it is not drawn (noUse), but it is a stray value in the spec.
- Opening card: quote "The general officers were engaged in combat operations at the time." = line c3 without the leading "Chairman,"; "Lt. Gen. Patrick Frank · Senate hearing, Dec. 10"; turn line "The chairman had asked three times..." = three asks by the chairman inside the window before that line. "the strike" is context from the pitch, not said in the clip.

## 6. Loudness: PASS
ffmpeg ebur128=peak=true on final.mp4: I = -14.6 LUFS, true peak -2.1 dBTP, LRA 5.2 LU. 1080x1920, 94.04 s.

## 7. Text overflow and overlap: PASS, with notes
Every 5th frame (470 frames) tested for ink outside x 60-888, y 230-1500; twelve captions, three card pages, opening and end card read at full size.
- Opening card text x 70-880, y 825-1365. Footage phase x up to 887, y 230-1499. Card pages x 60-887, y to 1354 / 1087 / 1115. End card x 81-873, y 740-1150. No text overlaps other text on any held frame (the 63.2-63.6 s cross-fade into the card is a transition).
- Note: the call bar left of the caption (x 32-41, y 805-908) is 19-28 px outside the left safe edge at 22.6, 31.2-31.8, 47.8-48.0 and 61.4-63.2 s. Not text.
- Note: on page 3 the italic "A" of "Answers" overhangs 3 px (x 57-59).
- The chip placement under the asker's caption is failed under item 2.

## 7b. End-card music tail: PASS
06.wav starts 89.55, lasts 2.986 s, ends 92.54; file ends 94.04: tail 1.50 s. 100 ms RMS after the line: -24, -17, -19, -19, -18, -17, -20, -21, -21 dB (92.7-93.5), then -25, -29, -33, -42 dB over the last 0.4 s. Music audible, fades, no cut-off, no dead silence. End card on screen from 89.45.

## 8. Names, titles, party labels: FAIL (on-screen identification); names and titles themselves verified
Official pages fetched by me, all HTTP 200, no host refused:
- armed-services.senate.gov/about/members: "Chairman Roger F. Wicker (R - MS)"; "Tim Kaine (D - VA)".
- senate.gov/senators: "Wicker, Roger F. Mississippi Republican"; "Kaine, Tim Virginia Democratic". wicker.senate.gov: "Roger Wicker, R-Miss., Chairman of the Senate Armed Services Committee".
- armed-services.senate.gov/hearings: "To consider the nominations of: Lieutenant General Patrick D. Frank, USA to be general and Commander, United States Northern Command/Commander, North American Aerospace Defense Command ... Date: 12/10/26".
- Short: "ROGER WICKER R-MISS., CHAIRMAN", "PATRICK FRANK ARMY LIEUTENANT GENERAL", opening card "Lt. Gen. Patrick Frank · Senate hearing, Dec. 10", end card "U.S. Senate Committee on Armed Services, December 10, 2026". package.json: "Lt. Gen. Patrick Frank, the Army general nominated to lead U.S. Northern Command", "Sen. Tim Kaine (D-Va.)", "the chairman, Sen. Roger Wicker (R-Miss.)". All correct.
FAIL part. The Senate feed holds on Sen. Tim Kaine while others speak, and the Short puts other men's names under his face without saying so:
- 2.65-5.77 s, the first shot of the footage: close-up of Kaine (nameplate "MR. KAINE" small in frame), label "ROGER WICKER R-MISS., CHAIRMAN", caption "But do answer the senator's question." A Democrat's face under a Republican chairman's name and party for 3.1 s at the top of the Short.
- 16.40-19.90 s: the same close-up of Kaine under "PATRICK FRANK ARMY LIEUTENANT GENERAL", "Senator, the colonel was a disinterested officer." (3.5 s).
Kaine is never named on screen, so a viewer has no way to know the face is not the named speaker. (The camera also lags between Wicker and Frank at 27.0-30.2, 31.9-33.1 and 41.97-42.9 s; both of those men are named elsewhere and Wicker's nameplate is legible, so I only note those.)

## Other checks
- Titles name the people: all three options name Wicker and Lt. Gen. Frank. PASS.
- Description line 1 is https://litmustimes.com/. PASS. All six quoted blocks match the spec captions character for character (checked in code); the title quote "you've dodged it now three times" is verbatim. PASS.
- "accurate", "calibrated", "unproven": none in package.json, spec-v1.json, card.json, vo-v1/lines.md. PASS.
- Narration facts all from the spec (style, 5 / 4 / 0, target.smaller, Selective answer n=4, heat 1.3); Whisper on the final confirms the six lines as written. PASS.
- No number of wounded anywhere in the Short, the cards, the narration or package.json ("killed six U.S. soldiers" is deaths; it and "March 1", "Kuwait" come from the pitch and I did not verify them against an official page). PASS.
- python3 social_text.py package.json exits 0; tags 225 characters.
- Should fix, not gating: the description says Frank "was asked why he had a colonel ... investigate"; title option 2 says "asked three times by Wicker why a colonel ran ...". The question in the clip is whether it was unusual, not why. The description also says the captions were "checked against the Senate's own captions"; those captions differ from the Short in could/can, a/an, our/the.

## Fixes needed for a PASS
1. Item 2, spec-v1.json (rebuild as v2), field `clips`: the chips must clear while the chairman speaks. Make his two follow-ups their own question clips and restart the answer after each: add `{speaker: "Roger Wicker", at: 20.84, question: true, ...}`, `{speaker: "Patrick Frank", at: 25.05, ...}`, `{speaker: "Roger Wicker", at: 29.93, question: true, ...}`, `{speaker: "Patrick Frank", at: 39.99, ...}` (the template clears a claim's chips at the next clip's start), or any other spec-only change with the same result. What I need to see: no frame between 22.7-27.0 s and 31.9-42.0 s with PLAYED DOWN or DUCKED THE QUESTION under a ROGER WICKER label, and claim 1's call visible under Frank's own caption. Counts and card must stay 4 of 5 / 5 of 5.
2. Item 8, spec-v1.json `lines[0].who` and `lines[3].who` (or a slate): during 2.65-5.77 s and 16.40-19.90 s the frame must say the named speaker is not the man shown, for example `lines[0].who = "<b>Roger Wicker</b> R-Miss., chairman, off camera"` and the same ", off camera" on `lines[3].who` (split line 3 at the camera change, clip 17.95, if the qualifier should end when Frank appears), or a label naming Sen. Tim Kaine (D-Va.) on those two shots. Check the longer label stays inside x 60-888.
3. Not gating: package.json `description` "was asked why he had a colonel" -> "was asked whether it was unusual to have a colonel"; `title_options[1]` likewise; soften "checked against the Senate's own captions". spec `report.use.numbers` 2 -> 0 if nothing supports it.
