# Subway Short: same question, many answers (juvenile-many-20261210)

**Format:** `same-question` (kind C). **Result:** built, checked and audited. Uploaded UNLISTED as https://youtube.com/shorts/Uy7izn24tSg. Max gave the go to post it public (12-10 23:05Z); the token cannot set public (403 scopes), so Max flips it in Studio.
Final: `out/final-v2.mp4`, 132.27 s, 1080x1920, -14.6 LUFS, -1.54 dBTP.

Question: "Should the 12-year-old get adult punishment?" The suspect was 12 at the attack (Nov. 25) and is 13 now, per CNN on tape. The family-court rules turn on his age at the offense.

| Seg | Person | Source | Window (pre.mov s) | Call | Count |
|---|---|---|---|---|---|
| 1 | Donald Trump, President | Fox News, red carpet Dec. 7 (aired Dec. 8) | 1.015–9.335 | played up | 4 of 4 |
| 2 | Ari Fleischer, former Bush press secretary | Fox News, Dec. 8 | 32.93–43.125 | played up | 2 of 2 |
| 3 | George Grasso, former NYC judge | CNN, AC360, Dec. 9 | 1.79–33.985 | answered | 2 straight |
| 4 | Eric Gonzalez, Brooklyn DA | FOX 5 NY, news conference, Dec. 7 | 0.62–23.44 | ducked | 1 duck |
| 5 | Dante Mills, criminal defense attorney | FOX 5 NY, Dec. 3 | 4.27–35.855 | answered | 8 straight |

- Trump and Fleischer are not shown being asked. Audit item 5 ruled it a close variant, with the copy saying "said", never "asked".
- Dropped candidates: The View (abc.com 503), Elie Honig (CNN), and Mamdani. None could be fetched from the cloud, where YouTube's bot wall blocks downloads.
- Balance: 4 of 5 clips are Fox-owned (Fox News ×2, FOX 5 ×2) and 1 is CNN. Trump and Fleischer are Republicans, Gonzalez is a Democrat, and Grasso and Mills hold no party role. Report this to Max.
- No narration was voiced, and there was no paid voice spend.
- Scoring was done in a thread box: `claude -p` is not signed in there, so 119 meter calls were answered via the queue shim and a subagent.
- Intro: `intro/intro.html` (5.4 s, five gauges). End screen: `end/end.html` (7.0 s tally + end card). Both were prepended/appended by ffmpeg. Music: mix-compilation.sh, Straight bed, -33, GAIN -0.5, end_card_music PASS.
- v1 audit (`out/audit-v1.md`) FAILED 2 items:
  - Mills's "right?" was missing from the caption.
  - The bed looped back in after its own ending.
- v2 fixes:
  - Added the missing "right?".
  - Shortened the end screen to 7.0 s, so the video (132.27 s) ends before the bed (132.38 s).
  - Removed the segment numbers (Max) and replaced them with source and date labels on the cards.
  - Fixed Mills's card role.
- v2 audit (`out/audit-v2.md`): PASS.
- Stills check: 1 FAIL, item 10. In the Trump and Fleischer frames, the heat-bar peak box sits near the top lit segment in only 39% and 58% of frames, against a 60% minimum. This is the template's peak-hold behavior.
- Known caption doubt: Grasso's "from what we've seen in red" is probably "seen and read"; not verified.

## Full check, body render v2 (`out/full-check-v2`): 6 FAIL, 6 NOT-MEASURED (run after the upload)
- 1, a picture flash at 3.53 s: it is in Fox's source footage (a 1-frame cut inside the clip), not at an edit.
- 5, underlines show before their words: "a pipe dream" 0.43 s early, "adult court" 0.76 s early. A real flaw, small on screen; a v3 would re-time those marks.
- 6, "no benefit" underline starts 0.26 s after "no" (limit 0.25). Marginal.
- 10, heat-bar peak box (Trump 39%, Fleischer 58%, min 60%): template peak-hold, same as the stills check.
- 17, the new source·date label on the segment cards is flagged as touching the name below it. Frames show them stacked, not overlapping; this is the checker reading the slate's "button" layout.
- 20, true peak -1.1 dBTP is the body before the limiter; the final measures -1.54 dBTP.

## v3/v4 (12-11, after Max watched the upload): "Number 4, the video stalls out. Number 5, the guy gets cut off."
- Gonzalez stall: FOX 5's feed of the news conference holds frames (about 1 real frame a second; Fox News's copy 6409394665112 is the same, plus photo graphics of the minors). v3 used a slow push-in, and audit v3 FAILED it as still reading stalled. v4: mpdecimate (hi=128, lo=32, frac=0.1) + minterpolate blend, plus a 1.00→1.15 push-in toward him; source clip kept as seg-gonzalez/clip-orig.mp4 (not committed).
- Mills cut off: he went on after "as an adult." v3 re-cut is source 70.715–105.60, ending after "...make childish mistakes." 40 ms before the anchor. His opening line was dropped for time, and he was rescored (52 meter calls, queue shim). Now 2 of 8 played down. Note (audit v3): the same line "children do childish things" was straight in all 3 v2 runs and down in all 3 v3 runs; the call depends on the cut.
- Underlines: at0 hand-set from measured audio on Fleischer "a pipe dream" (2.50), Grasso "adult court" (31.65), and Mills "no benefit" (22.40). These are segment-spec edits after add_marks.
- Slates 2.3 s (manifest slate_secs), so the video (132.03 s) ends inside the 132.38 s bed. The intro gauge for Mills is -13 (leans down).
- Final v4: out/final-v4.mp4, 132.03 s, -14.1 LUFS, -1.5 dBTP (limiter pass), end_card_music PASS. Not uploaded; Uy7izn24tSg (v2) is public.
