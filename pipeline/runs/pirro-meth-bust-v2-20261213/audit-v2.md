# Audit v2: Pirro / McEnany, "Did anyone push back?" (friendly), rebuild after the own-side credit rescore

Independent audit of `final.mp4` (1080x1920, 30 fps, 123.133 s = intro 5.30 + footage + end 16.12). The auditor did not build the Short. No file was changed except this one. Frames were pulled with `ffmpeg -ss T -i final.mp4 -frames:v 1 -vf scale=540:-1` and looked at. Final time = 5.30 + (clip t - 0.30).

## 1. On-screen numbers match the data: PASS

- Data: `calls-3run.json` bust: claims 18, made_bigger 13, made_smaller 0. `verdict.json` score 2.9, band Mixed Signals (verdict_runs 2.9, 2.9, 3.0, so the median is 2.9). `standing.json` claims 13, left_standing 13, checked 0. `spec-v1.json` card.verdict "13 of 18 played it up.", report.heat 2.9, standing 13/13.
- Running counter: 100 s "10 of 14 PLAYED IT UP", heat 2.6. 101.5 s "10 of 15", heat 1.7. 104 s "11 of 16", heat 2.6. 105 s and 106 s "13 of 18 PLAYED IT UP", heat **2.9**/5. The dial ends on the UP side, with no down count shown.
- End screen: 107 to 114 s "LEFT STANDING 13 OF 13 CLAIMS", "Kayleigh McEnany moved on without checking", 3 rows, then "10 more stood too". 13 = 3 + 10, which is consistent. At 118 s: "PIRRO'S ANSWER: 13 OF 18 LINES PLAYED IT UP". The "Her question: Straight" beat matches end-data host_call Straight, 3 of 3 runs.
- None of the frames sampled at 100 to 122 s shows "7 of 18".
- Minor cosmetic issue: at 118 s, "13  OF  18" has wide gaps around "OF". This also happened in v1 and does not affect the numbers.

## 2. Spec tags match the 3-run majority: PASS (data). The on-screen chip timing is flagged below.

I recomputed the majority from `runs/dial-1..3.json`. All 18 scored lines match the spec `call`. 13 lines are overplaying: c2, c3, c4, c7, c8, c9, c11, c13, c14, c15, c17, c18, c19. 5 lines are straight: c1, c6, c10, c12, c16. bust-5 is noclaim in all 3 runs and has no tag in the spec. The 2-to-1 lines are bust-9 (up), bust-12 (straight) and bust-16 (straight); each matches the spec. `calls-3run.json` reports `runs_agree: 0` on every line, which is a cosmetic field defect only.

**FLAG (viewer-visible, template behaviour, also noted in audit v1):** the chip under each caption shows the *previous* line's call until the current line's call lands at its end. I measured the chip colour at 25% and 75% of every line. Under the new rubric, 9 of the 18 scored captions sit over the opposite chip for most of their time on screen:
- c2 "largest ... bust in American history" shows grey/STRAIGHT; its own call is up.
- c6 "cartels are relentless" shows PLAYED UP; its own call is straight.
- c7 "the poison into our neighborhoods" shows STRAIGHT; its own call is up.
- c10 "468,000 kilograms" shows PLAYED UP; its own call is straight.
- c11 "two and a half billion individual doses" shows STRAIGHT; its own call is up.
- c12 "murder, to torture, to kidnap" shows PLAYED UP; its own call is straight.
- c13 "we are on top of it" shows STRAIGHT; its own call is up.
- c16 "that's why we are working so hard" shows PLAYED UP; its own call is straight (frame at 100 s).
- c17 "And fentanyl deaths are lower than ever" shows STRAIGHT (frames at 101.5 s and 103 s); its own call is up. This is the Short's title quote.

The data is right. A viewer who reads the chip as the call on the caption above it will see the title line marked "STRAIGHT".

## 3. package.json: PASS. A FLAG applies to stale files outside the listed set.

- Title: "“Fentanyl deaths are lower than ever”: Jeanine Pirro on Fox News with Kayleigh McEnany. Did anyone push back?" It names Fox News and both people.
- Description: "13 checkable claims ... All 13 were left standing"; "Of Pirro's 18 scored lines, 13 played it up and none played it down; 5 were straight"; "2.9 out of 5, Mixed Signals". All of these match.
- social_text: line 1 is the title. Line 2 is "13 of 13 claims left standing. 13 of 18 lines played it up. Language 2.9 of 5." Line 3 is the link. All match.
- Quotes in the description match the transcripts.
- "7 of 18": package.json 0 hits, end-data.json 0 hits, thumb.json 0 hits. spec-v1.json has 1 hit, only in the reference_note history line ("Count 13 of 18 (v1: 7 of 18)"). That text is never rendered, so it is acceptable.
- **FLAG:** `REPORT.md` is still the v1 report. Line 7 says "7 of 18 played it up, 0 played it down, 11 straight", and line 45 says "end screen '7 of 18 lines played it up'". The style name is also stale: "Record bust as policy vindication", where verdict.json has "Record numbers, then credit to the president". `SHORT.txt` holds the v1 LITMUS-SHORT line, with the title "... Jeanine Pirro to Kayleigh McEnany ...", which does not name Fox News, and video id 48_ey-DSFEg. `upload.json` is the v1 upload. All three need updating before anything reads them for v2.

## 4. First 0.3 s is the thumbnail, then the intro: PASS

- Frames at 0.00, 0.10 and 0.25 s match `thumb.jpg` (compared side by side). They show McEnany over "How did you do it?", the band "13 OF 13 CLAIMS UNCHECKED", and Pirro with the "LEFT STANDING" stamp.
- At 0.35 s the intro card is building ("LITMUS" mark). At 0.6 s, 1.5 s and 4 s: "KAYLEIGH MCENANY ASKED PIRRO:", then the question word for word, then "DID ANYONE ... ?".
- **FLAG (recipe rule):** producer.md says the thumbnail band for a friendly Short names the network, for example "13 of 13 stood on Fox News". The band here reads "*13 of 13* claims unchecked" (`thumb.json` band), with no Fox News. The word "unchecked" can also read as a fact-check claim, which the foot ("LITMUS reads the words on screen, not whether the numbers are true") disclaims. "Left standing" or "stood" is the safer word.
- Note: the intro's bottom slot cycles through "push back?", "check it?" and "follow up?" by design (`intro-friendly.html` STAMPS). At 4 s it reads "DID ANYONE FOLLOW UP?" while the title asks "Did anyone push back?". That is template behaviour, not a defect.

## 5. Other viewer-visible checks: PASS, with notes

- Captions against both transcripts (spot checks):
  - "force them into a port": src-tr has "force", clip-tr has "forced"; this was resolved in v1 against 13 of 17 windows.
  - "amount to two and a half billion individual doses": src-tr has "amount to 2.5 billion"; clip-tr's "amounts" is a minority reading.
  - "willing, these cartels, to murder, to torture, to kidnap" matches.
  - "can not only get these drugs when they're here" matches.
  - "And fentanyl deaths are lower than ever, / meth deaths are lower than ever." matches.
  - "I mean, it's working, Kayleigh." matches. Both Whisper passes spell "Kaylee", and the correct spelling "Kayleigh" is used.
- Names and roles are consistent everywhere: "Jeanine Pirro, U.S. Attorney for D.C." and "Kayleigh McEnany, Fox News". No typos were seen in the intro, footage header ("“How did you do it?” [the record meth bust]"), end screen, or credits ("Video and audio: Fox News, Saturday in America, December 12, 2026. Scored by the LITMUS meter on December 13.").
- Note: Fox's own chyron, visible in the thumbnail and footage, reads "U.S. SEIZES RECORD 468KG OF METH-MAKING CHEMICALS", while Pirro says "468,000 kilograms". The discrepancy is Fox's and is not a LITMUS error, but a sharp viewer may notice it.
- The end-screen rows are the 3 Unsupported-superlative claims on played-up lines (c14, c17, c18). That matches the end-data rows_note and the spec tags.

## Summary

No FAIL on items 1 to 5. Flags for the owner:
1. Chip lag: 9 of 18 captions, including the title quote, sit over the opposite call's chip (template behaviour; more visible after the rescore).
2. The thumbnail band does not name Fox News, as the recipe requires, and says "unchecked".
3. REPORT.md, SHORT.txt and upload.json are still v1 (REPORT.md says "7 of 18").
4. `runs_agree: 0` on every line in calls-3run.json (a cosmetic data field).
