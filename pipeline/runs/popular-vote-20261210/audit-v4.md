# Audit v4: popular-vote Short (final.mp4, 145.7 s), before publishing

Independent audit, Dec. 10, 2026. No existing file was changed. Scratch files are in /tmp/audit4.

**Time bases used below**
- **src**: seconds into /root/run/src/losapio-full.mp4
- **clip**: seconds into seg5/clip.mp4 or seg6/clip.mp4
- **final**: seconds into out5/final.mp4

**Measured mapping (by audio cross-correlation, score 0.95 to 1.0)**
- seg5 clip piece 1 = src 4155.08 + clip.
- seg5 clip piece 2 = src 4173.91 + clip, so the join at clip 13.24 is src 4168.32 to 4187.15.
- seg6 clip = src 4211.20 + clip.
- In final, the body starts at **5.654 s**, not 5.600: the intro concat adds one frame. Audio sits at 5.663, so A/V sync is within 10 ms. Every final time below includes this offset.
- D'Avanzo = final 88.10 + clip. Steinau = final 118.83 + clip.
- Slates: D'Avanzo 115.82–118.82, Steinau 134.62–137.25. End screen 137.2–145.7.
- Segs 1–3 sit exactly where expected (final 5.663 + tape offset).
- The package's `video_file` out-v4/final.mp4 is byte-identical to out5/final.mp4.

## Summary table

| # | Item | Result |
|---|------|--------|
| 1 | Caption words and speakers, seg5/seg6 | **PASS with one item to verify**: every speaker is attributed correctly. Seg6's senator line "Joe Biden won the most votes." is not clearly audible (see below). Small word omissions are noted |
| 2 | Cuts in silence; seg5 internal cut disclosed, meaning kept | **PASS** (notes: seg5's first out point is a 120 ms inter-word dip, not true silence; "Each one is cut in silence" is slightly generous) |
| 3 | Calls (D'Avanzo Played it down 4/4, Steinau Answered); end line | **PASS** (notes on wording) |
| 4 | Context just before and after the new cuts | **PASS with a disclosure recommendation**: Steinau's first, left-out reply was "Joe Biden was president, elected president" |
| 5 | Graphics: intro faces, slates, end screen | **PASS** |
| 6 | Caption timing, first and last line of each new segment | **PASS** (all within 0.3 s) |
| 7 | Loudness / true peak | **PASS**: -14.7 LUFS integrated, -2.3 dBTP |
| 8 | package.json | **PASS with notes**: quotes match the audio, roles match the hearing; the title says "say Biden", not "say Biden won" |

---

## 1. Caption words and speaker attribution (seg5, seg6)

**Method.** Both whisper models (small.en and base.en) were run on the 100 s source window src 4140–4240, on the source windows 4154+16, 4167+22, 4186+17, 4200.5+12 and 4210.5+17.5, on sub-3 s windows around doubtful words, and on both clips with word timestamps. I also used autocorrelation f0 in 0.1–0.5 s steps and contact sheets of camera shots (sheet5.png, sheet6.png, mouth.png).

**Who is who.** The physical name tents settle it.
- The heavyset man in the striped red tie, centre seat, sits behind the "ROBERT STEINAU" tent and reaches over it (src 4218). He is Steinau, f0 about 115–160 Hz.
- The grey-haired man in the bow tie, seen beside D'Avanzo, sits in the row behind. He is not Steinau, even though the D'Avanzo shot frames him right above the STEINAU tent.
- D'Avanzo's f0 is about 200–260 Hz. Blumenthal's is about 71–90 Hz.

### seg5: Maria D'Avanzo (final 88.10–115.82)

| clip | Caption (speaker) | Audio check | Result |
|---|---|---|---|
| 0.03 | "Who won the popular vote in 2020?" (Blumenthal) | Both models. Blumenthal is on camera | PASS |
| 5.84 | "Thank you for the question, Senator." (D'Avanzo) | Both models. She is on camera, f0 ~210 Hz | PASS |
| 7.76 | "Honestly, I do not track popular vote, and I couldn't tell you what the numbers are." | base: "numbers are". small: "numbers"/"number is". The 4167 window says "are" | PASS |
| 13.92 | "Who got the most votes?" (Blumenthal) | Both models on src 4187.0/4187.3: "Who got the most votes". The clip-level small run's "I'm asking" is a hallucination across the cut | PASS |
| 15.94 | "I don't know who had the most votes, but I do know that Joe Biden was certified as President of the United States in 2020." | Both models | PASS |
| 21.76 | "Okay, so why don't you just say, 'I won't answer that question'?" (Blumenthal) | base hears "Okay, so". small drops "Okay" | PASS |
| 25.32 | "It's not that I won't answer it." (D'Avanzo) | Speech starts at clip 25.0 with "Sorry,"/"Sir,"/"So," depending on model. The caption drops this leading word | PASS (note: optional "Sir," at the start) |
| 26.40 | "I honestly don't know the numbers." | Both models | PASS |

### seg6: Robert Steinau (final 118.83–134.62)

| clip | Caption (speaker) | Audio check | Result |
|---|---|---|---|
| 0.25 | "And who won the most votes in the 2020 presidential election?" (Blumenthal) | Both models, f0 77–89 Hz, Blumenthal on camera | PASS |
| 5.45 | "Listen, no one would call me an election expert, but I would say Joe Biden." (**Steinau**) | Both models. src 4216–4222 shows Steinau on camera, speaking, f0 115–160 Hz. Not Blumenthal | PASS |
| 8.20 | "Like I said, I don't know the numbers, but I would say..." (**Steinau**) | "Like I said" confirmed by both models on a short window (src 4219.6). Steinau's pitch, Steinau on camera | PASS |
| 10.72 | "Joe Biden won the most votes. Absolutely correct." (**Blumenthal**) | **"Joe Biden won the most votes" is not confirmed** (details below) | **VERIFY** |
| 12.48 | "Not a difficult question. Thank you for answering it." (Blumenthal) | Both models, ~80 Hz, Blumenthal on camera from src 4223 | PASS |

**Details on the unconfirmed senator line (clip 10.72, final ~129.55–130.4, src 4221.9–4222.4).**
- Short windows give only "I would say-- Absolutely correct." (small, 4221.2+2.4), "I would say yes, absolutely correct" (base), or just "Absolutely." (both models, 4221.75 and 4221.85).
- Only longer contexts produce a fragment: base gives "The most votes" / "The votes vote", and small on the whole clip gives "Joe Biden won the most votes". Small on 4218.2+6 hallucinated "Joe Biden" five times in that slot.
- Between Steinau's "say" (ends ~4221.8) and "Absolutely" (~4222.0) there is ≤0.2 s. Seven syllables cannot fit there. If the words were said, they were said underneath Steinau's "but I would say" (f0 shows a mix at 4221.4).
- Whether the senator actually says "Joe Biden won the most votes" therefore can't be confirmed by machine. A person must listen to final 129.0–130.6 (src 4221.0–4222.6).
- If the words are not clearly there, change the caption to "Absolutely correct." (or "…the most votes. Absolutely correct."). This caption puts a sentence in a senator's mouth.

## 2. Cuts

| Cut | Where | Level | Result |
|---|---|---|---|
| seg5 in | src 4155.08 (clip 0) | silence before "Who" (onset ~4155.4) | PASS |
| seg5 internal out | src 4168.32 | -40 to -47 dB dip, 4168.26–4168.38, between "are." and the senator's "I'm" (4168.40). After the 40 ms fade it is -92 dB in the clip. No word is clipped | PASS (tight: a 120 ms inter-word gap, not a pause) |
| seg5 internal in | src 4187.15 | -60 to -67 dB from 4187.0 to 4187.58; "Who got…" starts 4187.60 | PASS |
| seg5 out | src 4201.62 | dip after "numbers." Her "If you're telling me that--" follows | PASS |
| seg6 in | src 4211.20 | < -50 dB; "And" at 4211.4 | PASS |
| seg6 out | src 4227.0 | -58 to -62 dB, 4226.5–4227.4 | PASS |

**What the seg5 internal cut leaves out (src 4168.34–4187.20, 18.9 s).** Blumenthal says:
- "I'm asking about the popular vote for president … in the contest between Joe Biden and Donald Trump"
- "I'm just asking you who won. Who won the election? Who won the popular vote?"

D'Avanzo says: "Yes, sir, I understand. I don't know what the numbers were. I can tell you that. I don't know what the numbers were."

**Disclosure.** The package says: "about 19 seconds of the senator repeating the question and her repeating 'I don't know what the numbers were' are left out." This is accurate (18.9 s). The cut is not marked on screen, and I saw no flash or marker at final 101.3.

**Meaning.** The cut does not change the meaning. She says the same thing twice more inside the gap. If anything, it shortens how many times she was pressed (five follow-ups become one), which is gentler to her, not harsher. "Who got the most votes?" was the last of the senator's string of questions, so the order is kept.

## 3. Calls

**D'Avanzo: "Played it down", 4 of 4 claims.**
- calls-3run: all four claims are "smaller" with runs_agree 3/3 (c2 and c3 selective answer, c4 comfort/credit, c5 both). Line c1 "Thank you…" is noclaim.
- duck-out reading: answers/aside, no duck. So "Played it down" rather than "Ducked" is consistent with the data.
- Fair to what she said: she never named the winner and turned to certification ("I do know that Joe Biden was certified"). PASS.
- Note: c4 ("It's not that I won't answer it") and c5 ("I honestly don't know the numbers") are claims about herself. Counting them as "played it down" is defensible (they minimise the dodge), but they make "4 of 4" heavier than two substantive lines would.

**Steinau: "Answered".**
- calls-3run: 2 claims, both straight. duck-out: both "answers".
- Fair: he names Biden directly to "who won the most votes", hedged ("I would say"). The senator then calls it "Absolutely correct… Thank you for answering it." PASS.

**End screen: "THREE DIDN'T SAY IT. TWO SAID BIDEN."**
- LoSapio, Chamberlain and D'Avanzo never said who won. Priebe and Steinau named Biden. Accurate.
- Wording note: Chamberlain ("Joe Biden was the president…") and D'Avanzo ("Joe Biden was certified…") also said "Biden", just not as the winner. Read against the question header it is clear. "Two said Biden won" would remove the ambiguity.
- Sub-line "Nov. 19, 2026. Asked by a senator on the committee that votes on their nominations." is correct: HSGAC, and the chairman's panel introduction in src/losapio-base.txt line 521 names D'Avanzo (GSA IG) and Steinau (NASA IG).

## 4. Context around the new cuts (src 4120–4270)

**Before seg5.**
- Blumenthal addresses both together: "As inspectors general, Ms. D'Avanzo and Mr. Steinau, you have one of the most important positions of trust … So I'm going to ask you a question that I think reflects whether or not you will be independent. Who won…"
- So the question went to both, framed as a test of independence. D'Avanzo answered first.
- Not strictly needed. The question header already gives the question.

**Between seg5 and seg6 (src 4201.6–4211.2, left out).**
- D'Avanzo: "If you're telling me that--". Blumenthal: "Don't know who won the most votes." D'Avanzo (220 Hz, on camera 4206–4207): "I don't know who won the most votes. I know that-- I know."
- Then, src ~4208.0–4210.7, a male voice off camera says "**Joe Biden was president, elected president.**" Blumenthal is on camera with his lips closed through ~4209.6 and f0 is 114–142 Hz, so it is not Blumenthal. It is consistent with Steinau. Only then does Blumenthal ask Steinau "And who won the most votes…".
- This matters in two ways:
  - **(a)** Steinau's first reply was the same "Biden was president" line that the Short calls a duck for Chamberlain. He named Biden as the vote winner only when asked again. "Answered" is still fair for his reply to the question asked of him.
  - **(b)** His shown "Like I said, I don't know the numbers" refers back to something the viewer never sees.
- The cut_note records this. **The package description does not.**
- **Recommendation:** add one line to the description, for example: "Steinau first said 'Joe Biden was president, elected president'; asked again who won the most votes, he said…"
- Optionally, start seg6 about 3 s earlier (src ~4208.0, silence at 4207.5–4207.9 is -58 dB) so the viewer hears it. That also explains "Like I said."

**After seg6 (src 4227–4275).**
- Blumenthal praises Steinau's record, then: "I'm disappointed, Ms. D'Avanzo, that you are unable to follow that example." This supports both calls and is not needed for fairness.
- The later January 6 exchange with both nominees (src ~4255+) is outside the question and not needed.

**Conclusion.** Nothing left out reverses either call. The one fact a fair viewer would want is Steinau's first reply.

## 5. Graphics (frames: fr_*.png, intro_strip.png, slate_strip.png, end_strip.png)

**Intro (0–5.6).**
- Header: "SAME QUESTION. Who won the popular vote in 2020?" plus a red tag "OLDIE BUT GOODIE · SENATE HEARING · NOV. 19".
- Five faces, all checked against the source video:
  - LOSAPIO: right (matches seg1).
  - CHAMBERLAIN: right (seg2).
  - PRIEBE: right (seg3).
  - D'AVANZO: right.
  - STEINAU: right. It is the heavyset man in the striped tie, not the bow-tie man.
- Names are spelled right. "FIVE ANSWERS." lands at ~5.3. PASS.
- Note: "Oldie but goodie" for a hearing three weeks old is an editorial choice. The description also says it.

**Between-clip slates (final 32.3, 64.9, 85.1, 115.8, 134.6).** Each name and role is right, and the face scoreboard order (LoSapio, Chamberlain, Priebe, D'Avanzo, Steinau) matches the play order. Stamps accumulate correctly:
1. LoSapio: DUCKED. Others "?".
2. + Chamberlain: DUCKED.
3. + Priebe: ANSWERED (dashed).
4. + D'Avanzo: "4 OF 4 CLAIMS · PLAYED IT DOWN" (teal), line "Doesn't track it. Points to certification."
5. + Steinau: ANSWERED, line "\"I would say Joe Biden.\"" (a verbatim quote).

All stamps match the calls. PASS.
- Note: the Steinau slate is on screen only ~2.6 s (134.62–137.25), not 3.0 s, because the body is cut at 131.567. Readable, but shorter than the others.

**In-segment lower thirds.**
- seg5 lines sit under "MARIA D'AVANZO TRUMP NOMINEE, GOVERNMENT PURCHASING WATCHDOG". Senator lines sit under "RICHARD BLUMENTHAL SENATOR (D-CONN.)".
- seg6 "Listen…" sits under "ROBERT STEINAU TRUMP NOMINEE, NASA WATCHDOG" with the "ANSWERED THE QUESTION" chip.
- "Joe Biden won the most votes…" sits under Blumenthal's name while Steinau is still on camera (final ~129.9). The label is right; the picture lags the speaker change by about 1 s, which is normal.

**End screen (137.2–145.7).** Faces fill in with DUCKED / DUCKED / ANSWERED / PLAYED IT DOWN / ANSWERED, which is right. Then "THREE DIDN'T SAY IT. TWO SAID BIDEN." Then "READ THE FULL STORY litmustimes.com" with the source line "Video: U.S. Senate Committee on Homeland Security and Governmental Affairs, Nov. 19, 2026. Scored by the LITMUS meter on Dec. 10." PASS.

**Old three segments unchanged (spot check).**
- All seg1–3 caption lines in spec-c-v1.json equal seg1–3/spec-v1.json at the right offsets.
- seg1–3 clip audio lands in final at exactly 5.663 + tape offset (correlation 0.92–0.98).
- The audit-v1 fixes are present: seg3 now reads "Joe Biden won the popular vote, was certified…" without the "and", and seg1's first line is at 1.10.

PASS.

## 6. Caption timing at the new segments' first and last lines

| Line | Caption (clip) | Speech (clip) | Gap | Result |
|---|---|---|---|---|
| seg5 first, "Who won…" | 0.03 | "Who" onset ~0.30 | 0.27 s early | PASS |
| seg5 mid (after cut), "Who got the most votes?" | 13.92 | 13.64 | 0.28 s late | PASS (borderline) |
| seg5 last, "I honestly don't know the numbers." | 26.40–27.71 | 26.40–27.60 | ≤0.1 | PASS |
| seg6 first, "And who won…" | 0.25 | 0.20 | 0.05 | PASS |
| seg6 Steinau first, "Listen…" | 5.45 | ~5.3–5.45 | ≤0.15 | PASS |
| seg6 last, "…Thank you for answering it." | –15.38 | ends ~15.3 | ≤0.1 | PASS |

## 7. Loudness (ffmpeg ebur128, final.mp4)

| Part | Integrated loudness |
|---|---|
| Whole file | **-14.7 LUFS**, true peak **-2.3 dBTP**, LRA 18.7 LU |
| seg1–3 (5.65–88.1) | -14.9 LUFS |
| D'Avanzo (88.1–115.8) | -13.9 LUFS |
| Steinau (118.8–134.6) | -14.8 LUFS |
| Intro (music only) | -33.4 LUFS |
| End screen (music only) | -34.7 LUFS |

PASS. D'Avanzo runs about 1 LU hotter than the rest. That is acceptable.

## 8. package.json

- **Title:** "Blumenthal asks 5 Trump nominees who won the 2020 popular vote. Only 2 say Biden." It names Blumenthal; the five nominees are named in the description and tags. The claim is accurate (Priebe, Steinau).
  - Note: "say Biden" is loose, because Chamberlain and D'Avanzo also say "Biden", just not as winner. "Only 2 say Biden won" is tighter.
  - Note: Steinau's version of the question was "who won the most votes", not "popular vote". It is the same thing, fine.
- **Quotes:** the D'Avanzo, Steinau and Blumenthal ("And who won the most votes in the 2020 presidential election?") quotes match the audio word for word. The old three quotes match the audited captions.
- **Roles:** "Inspector General of the General Services Administration" and "Inspector General of NASA" match the chairman's introduction (src/losapio-base.txt line 521).
- **Calls in the description** match the slates.
- **"Each one is cut in silence."** True in substance. The D'Avanzo out point at src 4168.34 is a 120 ms inter-word gap, not a pause.
- **The disclosure of the 19 s D'Avanzo cut** is accurate.
- **Missing:** Steinau's left-out first reply (see item 4).
- **"Captions are a machine transcript (Whisper small.en)."** Some captions were evidently hand-reconciled across models (for example "Okay," appears only in base). Harmless.
- **video_file** out-v4/final.mp4 = out5/final.mp4 (byte-identical).

---

## Must-fix before publishing

1. **Verify by ear the seg6 senator caption "Joe Biden won the most votes."** (final ~129.5–131.3, src 4221.0–4222.6).
   - Neither model hears it on short windows. They hear only "Absolutely correct", sometimes a fragment like "the most votes"/"yes".
   - If a person cannot clearly hear "Joe Biden won", change the caption to "Absolutely correct." (or "…the most votes. Absolutely correct.").

## Should-fix (recommended, not blocking)

2. **Disclose Steinau's first reply** in the description: "Joe Biden was president, elected president", src ~4208–4210.7, attributed to Steinau by pitch and because Blumenthal's lips are closed. Or start seg6 at about src 4208.0. Two reasons:
   - It is the same kind of answer the Short calls a duck for Chamberlain.
   - His shown "Like I said…" points back to it.

## Notes (optional)

- Title and end line: "say Biden" / "said Biden" could read "say Biden won" / "said Biden won".
- D'Avanzo "It's not that I won't answer it." drops a spoken leading "Sir,"/"Sorry," (clip 25.0).
- "Who got the most votes?" caption is 0.28 s late (final ~101.74 vs speech 101.74−0.28).
- "Each one is cut in silence" is slightly generous for the D'Avanzo out point at src 4168.34 (-47 dB, 120 ms gap). Nothing is clipped audibly.
- The Steinau slate shows 2.6 s against 3.0 s for the others.
- The body starts at final 5.654 rather than 5.600 because of one extra intro frame. A/V sync is within 10 ms, so this is harmless.
- "4 of 4 claims" for D'Avanzo counts two self-referential lines (c4, c5). They are unanimous in calls-3run but light as claims.
- "Oldie but goodie" for a three-week-old hearing is an editorial choice.
- In the D'Avanzo shots, the bow-tie man behind her sits right above the ROBERT STEINAU tent, so viewers might take him for Steinau. The graphics use the correct face, so no change is needed.
