# warsh-email-20261210: REPORT

**Mode: FULL. Result: NOT UPLOADED.** The independent audit (step 11) still has FAILs after the two rebuilds the run is allowed, so nothing went to YouTube. No video id. `final.mp4` (v2) is committed here for a session to finish.

- **Paper tie:** the LEAD of 2026-12-10, "The Federal Reserve raises interest rates a quarter point while President Trump demands a cut".
- **Pitch:** issue #11, `pitch (paper): Kevin Warsh on the president's email to Fed governors (2026-12-09)`. Format `did-they-answer`.
- **Exchange:** Chris Rugaber (Associated Press) asks Chairman Kevin Warsh about the president's email to Fed governors, the Fed's news conference of Dec. 9, 2026.
- **Source:** the Federal Reserve's own page and player, `https://www.federalreserve.gov/monetarypolicy/fomcpresconf20261209.htm` (Brightcove video 6409483368112), U.S. government footage. Window: video 793.0 to 881.7 s (clip.mp4 = video 792.0 to 882.2, re-timed from 29.97 to 30 fps with ffmpeg `framerate`). The player has no captions, so the exchange was found with five 3-minute audio-only pulls and one 140 s video pull.
- **Dashboard:** template-meter65.html, render23.mjs, duck reading, check_short gates.
- **File:** final.mp4, 1080x1920, 123.5 s, 14.9 MB, -14.8 LUFS, -2.1 dBTP, md5 974a245ce3559de75a36b6403b1bef69.

## Reading
- 11 claims (12 sentences; the first is not a claim by 2 of 3 runs). **7 played it down, 4 straight, 0 played up** (calls-3run.json, strict rule, all 7 unanimous across the three runs).
- **Heat 1.3, Proportionate** (verdict runs 1.3, 1.3, 1.4). Style: "Calm reassurance, sidesteps the removal question".
- Made smaller: the concern that the president's email undercuts his authority (5 of the 7 lines; the other 2 shrink the email's significance).
- Move: Selective answer x4; leaned on 7 reasoning, 4 trust (3-run majority, video-dial-majority.json).
- **Duck reading: 6 of 11 claims ducked** (rugaber-3 direct, rugaber-4 to -8 carried; none voided).
- Attack-only lines counted as made smaller: none.

## Gates
| Gate | Result |
|---|---|
| Current-dashboard gate (template-meter65, render23, duck reading, check_short in producer.md) | pass |
| spec_diff (spec-v2.json) | exit 0, 20 justified |
| check_short --stills (v1 spec) | first run FAIL (items 7, 17, 25, 26, 40: a badge and a duck chip colliding, a 31-word caption over the chip row); fixed in the spec; then STILLS PASS |
| check_short --stills (v2 spec) | STILLS PASS, 0 FAIL |
| precheck.mjs | exit 1: CLIPPED "CALM"/"HOT" (the same finding the accepted Leverette v2 run carries) and overlaps at one sample (88.5 s) inside the footage-to-card cross-fade; no finding on the held card except CARD TOO DENSE (accepted) |
| precheck-worst.mjs | crashed on template-meter65 (`strip.closest` on a null element: the tool predates the v63+ card). Not a pass. check_short item 17 measured the real layout and passed |
| open_card.mjs | exit 0, all text inside the safe box |
| Gates check 7b (`check_short --gates`) | not run as a separate step; the full check on the final file covers the same items |
| end_tail.py | PASS, tail 1.485 s, music -18.9 dBFS in the tail |
| Loudness | -14.8 LUFS, -2.1 dBTP (limiter 0.76; the checker's limit is -2.0, stricter than producer.md's -1.5) |
| check_short full, build 1 | FAIL: 29.97 fps source repeated and slipped frames against the 30 fps render (items 1, 28), true peak -1.8 (item 20). Rebuild 1: clip re-timed to 30 fps, limiter 0.76 |
| check_short full, v1 after rebuild 1 | 0 FAIL, 5 NOT-MEASURED (INCOMPLETE, exit 3) |
| Audit v1 (`audit-v1.md`) | FAIL on items 2, 5, 8. Rebuild 2 (v2): "I will say" and the asker's "Thank you." captioned; move count and leaned-on taken from the 3-run majority (x5 to x4, 6/5 to 7/4); narration line 4 re-voiced ("Four times"); "Fed chairman" in the title; description reworded |
| check_short full, v2 (`full-check/check-final.md`) | **0 FAIL**, 5 NOT-MEASURED (1 partly, 22 no social file, 31 and 37 no narration stem, 39 no RULINGS.md): INCOMPLETE, exit 3, the same class the Leverette v2 run shipped with |
| social_text.py | exit 0 |
| **Audit v2 (`audit-v2.md`)** | **FAIL, two items. This is what stopped the upload.** |

## What still fails (audit v2)
1. **Card page 2 reads "3 of 11 made it smaller" while page 1 reads "7 of 11 played it down"**, and the narration says "Made smaller" over page 2. The template writes that headline from the count of claims whose move is "answered narrower" (3); the other 4 played-down claims are "took credit or comforted". The wording is in template-meter65.html (line 574), which a run may not edit. Fix in the template: headline "7 of 11 played it down" with the 3 / 4 / 4 legend, or label the 3 "answered narrower".
2. **The "Straight" chip and the "Ducked the question" chip (and the gray "Ducked" call box) stay on screen for the whole answer**, so "Straight" sits under seven lines the card calls played down, the title quote among them, and "Ducked" sits under four lines the duck reading says answer. producer.md step 5 prescribes this (first claim's call, first duck's chip, `badge: false` on the rest, because v64/v65 hold every chip through a single answer clip). Fix in the template: clear a call when the next claim lands and clear the duck state after the last ducked line; or split the answer into clips per stretch.
3. Left as machine readings and disclosed: "disappointed to hear" (small.en hears "here", medium.en and three news reports give "to hear"), "worried it undercuts" ("that" in some passes), "and communicating" ("in" in some passes). See transcript-fixes.md. No one listened to the audio.
4. Minor: the style line is the median run's wording; the tag "Trump" names someone not named in the cut.

## Narration
vo-v1, six lines, ElevenLabs. **Billed characters: 180** (161 for the six lines, 19 for the re-voiced line 4). The first take of line 4 ("Five times") is in `v1-audited/`. Starts in final.mp4: 91.2 96.2 101.6 107.1 111.0 119.1.

## What I could not do
- Upload: stopped by the audit gate. No video id, nothing unlisted, nothing public.
- Listen to the audio: every word reading is a machine pass.
- Read apnews.com/author/christopher-rugaber: HTTP 403 (a site challenge page), so the reporter is labeled only as the Fed's own lower third names him.
- No proxy refusal on any host this run used.
