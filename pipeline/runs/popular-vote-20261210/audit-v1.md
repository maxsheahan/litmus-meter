# LITMUS audit v1: "Same question, many answers" (Blumenthal popular-vote questions, HSGAC, Nov. 19, 2026)

Auditor: independent (I did not build this). I changed no existing file. My scratch work is in /tmp/audit.
All "src" times are seconds in src/losapio-full.mp4. All "final" times are seconds in out/final.mp4.
Placement check: I cross-correlated each segment's source audio against final.mp4. The four segments sit at final = 5.4 + tape offset + (src - cut-in) + 0.029 s. Correlation was 0.87 to 0.97, and every segment showed the same +29 ms audio lag, so the placement matches the compile plan.

## Summary

| # | Item | Result |
|---|------|--------|
| 1 | Calls and counts vs calls-3run and the duck reading | **FAIL** (minor): every call and count is supported, but Kirk's "Answered the question" chip sits on the wrong line |
| 2 | Caption words and speakers vs audio | **FAIL** (minor): seg3 "…popular vote and was certified…" has an "and" that isn't spoken. Everything else passes or can't be decided. Kirk says "Okay." |
| 3 | Caption lock at each segment's first and last line | **FAIL** (minor): seg1's first line comes up 0.85 s before the senator speaks. The other seven checks are within 0.3 s |
| 4 | Every cut in silence | PASS (seg4's out point is tight: 55 ms) |
| 5 | Honest set and context | PASS with two notes for a human to check: Kirk keeps talking past the cut, and LoSapio's denial is left out |
| 6 | Balance | Reported: one-sided by design (D senator questions four Trump nominees). One publisher |
| 7 | Loudness and true peak | PASS: -14.9 LUFS, -2.3 dBTP. Segments within 0.6 LU of each other |
| 8 | Text overflow and overlap; slates | PASS (cosmetic notes only) |
| 9 | Music | PASS |
| 10 | Names, titles, party labels, credits | PASS |
| 11 | Framing lines | PASS (one nuance on IG referral) |
| 12 | package.json | PASS on quotes and finding. Two notes: the title doesn't name the nominees, and "shown whole" overclaims |

---

## 1. Calls and counts: FAIL (chip placement only)

All three meter runs agree on every scored line (calls-3run.json `runs_agree` 3 for the downplaying calls; dial-1..3 all "straight" for Priebe and Kirk):

- **LoSapio**: 2 claims, both made smaller (1.7 and 1.5). The duck reading has losapio-1 "ducks / refuses" and losapio-4 "ducks / answers a different question"; the two noclaim fragments carry "Ducked". Slate "Ducked" and "2 of 2 played it down" are supported.
- **Chamberlain**: 2 claims, both made smaller (1.2 and 1.3). The duck reading has chamberlain-1 and chamberlain-2 as "ducks / answers a different question". "Ducked" is supported.
- **Priebe**: 2 claims, both straight. The duck reading has priebe-2 and priebe-3 as "answers". "Answered" is supported.
- **Kirk**: 2 claims straight ("I liked what he said.", 1.1 to 1.2; "Joe Biden won…", 1.0). The duck reading has kirk-1 as **aside**, kirk-2 as aside, and kirk-3 as **answers**. "Answered" is supported by kirk-3.

**The problem:** out/spec-c-v1.json puts the "Answered the question" chip (source "D1 duck reading") on `s4-kirk-c1` "I liked what he said." On screen at final 92.85 s, the "ANSWERED THE QUESTION" box sits under "I liked what he said." The duck reading marks that line as an aside. The answering line is kirk-3 ("Joe Biden won the popular vote in 2020."). **Fix:** move the chip to s4-kirk-c3.

Priebe's chip is correctly on c2, which the duck reading marks "answers".

Also worth a look: calls-3run scores "I liked what he said." as a straight *claim*, and that line makes up half of the "2 of 2 claims straight" in package.json. The verdict stands on kirk-3 either way.

## 2. Caption words and speakers: FAIL (one word)

I re-transcribed with whisper.cpp small.en and base.en. I ran a 160 s source window (2835–2995) plus padded narrow spans, and added RMS, high-frequency and pitch analysis where the transcripts disagreed.

- **seg1 "not going to" vs "not gonna"**: undecided, but leaning toward "going to", so the caption stands. small.en on the 160 s window and on the narrow spans says "going to". base.en on the narrow 1.7 s span, and the pipeline's own src/win-small.txt, say "gonna". Acoustically, between the /t/ of "not" (release at src 2855.36) and the /s/ of "answer" (2855.92–2856.00) there is one voiced stretch (2855.38–2855.65) that ends in a nasal, then a 100 ms unvoiced closure with a faint burst (2855.66–2855.76) just before "an-". That pattern fits a reduced "goin' t'answer" better than "gonna", which has no stop. "Going to" is acceptable, and package.json matches the caption.
- **seg3 "won the popular vote and was certified" vs "won the popular vote, was certified"**: the **caption is wrong on "and"**.
  - Four of six transcriptions have no "and": src/win-small.txt; small.en and base.en on the 2946–2955.4 window; base.en on the 2947.9–2953.1 span. Only small.en on the long window and the pipeline's seg3 words.json have it, and words.json gives "and" zero duration (and@9.22, was@9.22).
  - Acoustics: a sibilant (high-frequency ratio 0.8–1.0) sits at src 2949.14–2949.33, between "Biden" and "won". The line has no other /s/ or /z/ there, which matches a false start "Joe Biden was— won…". Both models heard "Joe Biden was" on 2947.9–2950.3.
  - Between the end of "vote" and "was certified" (the "s" of "certified" starts at 2951.26) there is no separate syllable for "and".
  - What he said, best reading: "Joe Biden was— won the popular vote, was certified to be the President."
  - **Fix:** caption "Joe Biden won the popular vote, was certified to be the President." Dropping the false start is acceptable cleanup. The same "and" appears in compile-report key_line. package.json does not quote this line.
- **seg4, who says "Okay."**: **Kirk**, and the caption is right.
  - The word is at src 2970.64–2971.00.
  - Its median pitch is 141 Hz. Kirk measures 142–144 Hz ("I liked what he said" 144; "Joe Biden won…" 142). Blumenthal measures 80–99 Hz ("factually correct" 80; "Mr. Kirk?" 99; "Well, maybe…" 96).
  - The source frame at 2970.8 shows Kirk on camera with his mouth open.
  - Both models hear "Okay" (base.en: "No, okay").
  - A further low "um"/"I'll be" at 2971.64–2972.15 (~127 Hz) has no caption. It is harmless.
- Lesser differences I could not settle by ear-proxy:
  - seg1 "What I'm here to answer is that-": re-runs give "…is about-", "…answer your about" or just "What I'm here to answer." The last word is uncertain.
  - seg1 Blumenthal "…tell us the facts, so I'm asking you…": base.en (window) and small.en (window) hear "I don't think— I'm asking you a factual question."
  - Neither changes meaning. Both need a human listen.
- **Name lines**: every caption is under the right speaker. I checked frames at the midpoint of all 24 lines. Blumenthal's interjections sit under "RICHARD BLUMENTHAL SENATOR (D-CONN.)", and each nominee's lines sit under his own name line. No caption sits under another person's name line.

## 3. Caption lock: FAIL (seg1 first line)

Caption on-screen time = 5.4 + spec `at`; I confirmed this on rendered frames (e.g. nothing at 5.45 s, the line is up at 5.75 s). Audio onset = 5.4 + tape offset + (RMS onset in src - cut-in) + 0.029.

| Segment | Line | Caption on (final) | Speech onset (final) | Offset |
|---|---|---|---|---|
| seg1 | first: "Mr. LoSapio, who won…" | 5.66 | 6.54 (src 2848.61) | **caption 0.85 s early** |
| seg1 | last: "My only involvement…" | 27.90 | 27.74 (src 2869.815) | 0.19 s late |
| seg2 | first: "Mr. Chamberlain, who won…" | 35.08 | 35.41 (src 2897.81) | 0.30 s early |
| seg2 | last: "Joe Biden was the president…" | 62.64 | 62.60 (src ~2925.0) | 0.04 s late |
| seg3 | first: "Mr. Priebe, who won…" | 67.89 | 67.89 (src 2942.18) | ~0 |
| seg3 | last: "Joe Biden won the popular vote in 2020." | 81.25 | 81.14 (src 2955.39) | 0.11 s late |
| seg4 | first: "Mr. Kirk?" | 87.84 | 88.07 (src 2962.71) | 0.23 s early |
| seg4 | last: "Joe Biden won the popular vote in 2020." | 98.03 | 98.28 (src 2972.92) | 0.25 s early |

The seg1 opener came from Whisper's "Mr.@0.26" (it followed a ">>" token). The source RMS stays at -60 to -66 dB until 2848.61. **Fix:** seg1 line 1 `at` 0.26 → ~1.10. Seg2's first line, 0.30 s early, could also move to ~0.30.

## 4. Cuts in silence: PASS

5 ms RMS in the source:

- **seg1**: in 2847.50, and the first 0.3 s are -59 to -70 dB ("Chairman." is done before 2847.4; "Mr." starts at 2848.61). Out 2874.15: "States." decays under -55 dB by 2874.0, and the last 0.3 s are -50 to -67 dB.
- **seg2**: in 2897.50, with -57 to -70 dB until 2897.81. Out 2927.10: -56 to -64 dB from 2926.70, and "You know" starts at 2927.21 (110 ms after the cut).
- **seg3**: in 2941.95, with -58 to -68 dB until 2942.145 (the senator's own "Mr. Priebe"). Out 2959.15: -57 to -67 dB from 2958.8, and Blumenthal's "Joe Biden won the popular vote…" starts at 2959.30.
- **seg4**: in 2962.50, with -60 to -67 dB until 2962.71. Out 2975.94: the last voiced bit is the tail of Kirk's "2020" (2975.60–2975.82; whisper puts "2020" ending 2975.78–2976.08), then -55 to -65 dB from 2975.85. The next voice starts at 2975.995, **only 55 ms after the cut**. That is inside silence with a 40 ms fade, but there's no slack.

## 5. Honest set and context: PASS, with notes for a human to check

- **Same question.** LoSapio: "who won the popular vote in 2020 in the presidential election?" Chamberlain: "who won the popular vote in the 2020 election?" plus a follow-up, "Did he win the popular vote in 2020?" Priebe: "who won the popular vote in 2020?" Kirk: "Mr. Kirk?". In the source (2959.3–2963.1), Blumenthal says "Joe Biden won the popular vote. That is factually correct. Mr. Kirk?" right after Priebe, so Kirk's turn plainly continues the same question. Kirk's "I liked what he said" refers to Priebe's answer. The header "Who won the popular vote in 2020?" fits all four.
- **Order** in the source is LoSapio, Chamberlain, Priebe, Kirk, matching the video.
- **What follows each cut:**
  - LoSapio (src ~2873.6–2896.5): "You're ducking the question?" / **"No, I'm not."** / "…betrays your lack of independence…" / "Are you gonna answer the question or not?" / "No, sir, I'm here to talk about the future." / "[I'm] not going to answer the question." / "You're disqualified…". The left-out part repeats the refusal, so it backs "Ducked". It also contains LoSapio's denial ("No, I'm not") that he was ducking, which the video doesn't show. That doesn't change the meaning, but a fairness-minded editor may want to know.
  - Chamberlain (2927.2–2941.5): "You know, that answer is really pathetic… I really expected more from you." Consistent with the clip.
  - Priebe (2959.3–2962.7): Blumenthal confirms "That is factually correct." Consistent.
  - **Kirk (2975.995–~2977.5):** right after the cut, someone keeps speaking at 135–143 Hz (Kirk's range, not Blumenthal's), and the camera stays on Kirk with his mouth moving (frames at 2976.2, 2976.6, 2977.3). Transcripts: small.en "Joe Biden, President of the United States."; base.en "Joe Biden, President."; the pipeline's own src/win-small.txt "- Joe Biden was the President for--". Then Blumenthal (on camera by 2978.5): "The contrast is absolutely unmistakable."
    - Kirk probably adds a half-line echoing Chamberlain's "Joe Biden was the President for—" (perhaps as a quip) before Blumenthal talks over him.
    - It does not reverse Kirk's answer, so I don't fail item 5. But a human should listen to src 2975.9–2978.5 before the description's claim "Each answer is shown whole" stands (see item 12).
- No answer is trimmed so that it looks different from what was said.

## 6. Balance (reported, not scored)

- The questioner is a Democrat, Sen. Richard Blumenthal (D-Conn.).
- All four people judged are Trump administration nominees: LoSapio for CISA, Chamberlain for OGE, Priebe for Education IG, Kirk for Interior IG. There are no Democratic or opposing-party answerers, so the set is one-sided by party.
- Within the set the verdicts split 2 Ducked and 2 Answered, all among Trump nominees.
- There is one source and no TV network: the committee's own webcast (senate.gov ISVP, govtaff111926).

## 7. Loudness: PASS

- ffmpeg ebur128 on out/final.mp4: **Integrated -14.9 LUFS, true peak -2.3 dBTP**. LRA is 18.9 LU because the music-only intro and end screen are much quieter.
- Per segment (final): seg1 6.4–32.1 = -14.6; seg2 35.1–65.0 = -15.0; seg3 67.7–85.0 = -15.2; seg4 87.8–101.3 = -14.7 LUFS. The spread is 0.6 LU, so no segment is plainly louder or quieter than the others.
- Intro (0–5.4) is -33.3 LUFS and the end screen (103.87–112.43) is -34.1 LUFS. Both are music only.

## 8. Text overflow and overlap: PASS

I extracted and looked at 44 frames plus close-ups: intro at 0.8, 2.0, 3.2, 4.4 and 5.2; every caption at its midpoint; every slate at +0.6 and +2.2 s; end screen at +1.0, 2.0, 3.0, 4.6, 5.8, 7.0 and 8.3 s; edges at 5.45, 5.75, 35.1, 67.7 and 87.85.

- **Intro:** "SAME QUESTION. / Who won the popular vote in 2020?", the gauges (LoSapio and Chamberlain needles low, Priebe and Kirk at center), and "FOUR ANSWERS." all fit.
  - The "OLDIE BUT GOODIE / SENATE HEARING · NOV. 19" sticker is tilted and overlaps the lower-right corner of the header panel. That is deliberate and covers no text.
  - Cosmetic: "2020?" wraps alone onto its own line in both the intro and the tally header.
- **Headers:** every segment header ("N · RICHARD BLUMENTHAL · Who won the popular vote in 2020?") fits.
- **Captions:** every caption fits its column. The longest, seg2 "Again, you're supposed to be an independent official…", renders smaller on three lines, inside the column.
- **Verdict slates:** all four slates (34.27, 65.27, 85.43, 101.87) are a clean card on plain paper. Name, role, stamp and line all fit, and Chamberlain's name wraps to two lines cleanly. **There is no empty or gray footage box on any slate.**
- **End tally:** the rows, stamps, "TWO WOULDN'T SAY. TWO SAID BIDEN." and the context line all fit with no overlap at 108.47–108.6. At 105.87 Kirk's stamp is caught mid-animation, which is a transient.
- **End card:** "READ THE FULL STORY / litmustimes.com / Video: U.S. Senate Committee on Homeland Security and Governmental Affairs, Nov. 19, 2026. Scored by the LITMUS meter on Dec. 10." fits.

## 9. Music: PASS

0.25 s RMS on final:

- Intro: -30 to -48 dB.
- Slate gaps (e.g. 32.0–35.0, 59.5–62.2, 84.3–87.7): steady -32 to -37 dB. The source silence there is -60 dB, so the music bed is audible.
- Inside a speech pause in seg2 (final ~49.5–50.75, source -60 dB): -33 to -35 dB, so music runs under the body.
- End card (scene E starts at 103.867 + 5.0 = 108.87): music holds at -32 to -43 dB until ~111.0, then fades: -48 at 111.25, -51 at 112.0, -58 at 112.25. That is about 2 s on the card, then a fade.

## 10. Names, titles, party labels, credits: PASS

- The HSGAC page (hsgac.senate.gov/hearings/nominations-16/) gives the hearing as Nov. 19, 2026. It lists Michael LoSapio (Director, CISA, DHS), Michael Chamberlain (Director, Office of Government Ethics), Mark Priebe (IG, Dept. of Education) and Dennis Kirk (IG, Dept. of the Interior).
- On screen they appear as "Trump nominee, cyber defense agency / ethics office / Education watchdog / Interior watchdog". The spellings match, including "LoSapio".
- The on-screen chyrons in the footage read "MICHAEL LOSAPIO", "MICHAEL CHAMBERLAIN", "MARK PRIEBE" and "DENNIS KIRK", and Blumenthal's placard reads "SEN. BLUMENTHAL". Blumenthal is labeled "Senator (D-Conn.)", which is correct.
- No nominee carries a party label; "Trump nominee" is accurate.
- The credit names the footage's own publisher, the U.S. Senate Committee on Homeland Security and Governmental Affairs, on the end card (e-src), in package.json and in manifest.json.
- Note: I saw no on-screen credit during the footage itself. The only visual credit is on the end card.

## 11. Framing lines: PASS

- **"Oldie but goodie · Senate hearing · Nov. 19"**: the date matches the committee page and the webcast filename govtaff111926. The "oldie" is the 2020 question, not the hearing (which is 3 weeks old as of Dec. 10). That is a fair way to acknowledge the staleness, as the owner asked.
- **"Nov. 19, 2026. Asked by a senator on the committee that votes on their nominations."**: Blumenthal questions as a member at this HSGAC hearing, and HSGAC reports the CISA and OGE nominations.
  - Nuance: IG nominations for Education and Interior are also referred to the committee of jurisdiction, with HSGAC taking them on sequential referral. "The committee that votes on their nominations" is still true for all four, but it isn't the *only* committee for Priebe and Kirk.
  - Blumenthal's HSGAC membership is from general knowledge plus his questioning at this hearing. I did not fetch a roster page.
- **"Two wouldn't say. Two said Biden."**: true. LoSapio refused, and Chamberlain twice answered only that Biden "was the president for four years". Priebe and Kirk each said "Joe Biden won the popular vote in 2020."

## 12. package.json: PASS, with notes

- **Title:** "Blumenthal asks 4 Trump nominees who won the 2020 popular vote. Two won't say." It names Blumenthal and Trump but **none of the four nominees**. If "names the people" means the answerers, it falls short. The third title option names LoSapio. The nominees are named in the description and tags.
- **Description quotes vs captions:** every quote matches the captions word for word:
  - Blumenthal's three questions and "Mr. Kirk?"
  - LoSapio's "I'm not going to answer the question about an election six years ago." and "My only involvement in the 2020 election was voting for the President of the United States."
  - Chamberlain's "Joe Biden was the president for four years."
  - Priebe's "Joe Biden won the popular vote in 2020."
  - Kirk's "I liked what he said." and "Joe Biden won the popular vote in 2020."
  - The disputed seg3 "and was certified" line is not quoted.
- **Finding:** correct. Ducked: 2 of 2 claims played it down, for LoSapio and Chamberlain. Answered: 2 of 2 straight, for Priebe and Kirk. "2 of 4 ducked it, 2 of 4 said Biden won" is also correct.
- **Overclaim:** "Each answer is shown whole, cut in silence." "Cut in silence" is true. "Shown whole" overstates it: LoSapio's exchange carries on past the cut, with a denial ("No, I'm not") and a further refusal, and Kirk appears to keep talking at src 2976–2977.5 (see item 5). Suggested wording: "Each answer is shown in order, cut in silence."

## Fix list (in priority order)
1. seg3 caption: drop "and", to read "Joe Biden won the popular vote, was certified to be the President."
2. seg1 line 1 `at`: 0.26 → ~1.10. Optionally move seg2 line 1 to ~0.30.
3. Move Kirk's "Answered the question" chip from "I liked what he said." to "Joe Biden won the popular vote in 2020."
4. Have a human listen to src 2975.9–2978.5 (what Kirk says after "2020") and to seg1's "is that-" and "so I'm asking". Soften "shown whole" in the description.
5. Optional: name the nominees in the title.
