# rubio-chips-20261210: REPORT

**Mode: FULL. Result: NOT UPLOADED.** The independent audit (step 11) FAILs on six items after one rebuild. A second rebuild cannot clear them inside a run: one needs the template changed, one needs a human ear. No video id. `final.mp4` (v2) is committed here for a session to finish.

- **Slot:** second daily Short (format rotation). **Format:** `pivot`.
- **Pitch:** issue #12, `pitch (slot 2): Marco Rubio on the Nvidia chips China now has (2026-12-09)`.
- **Exchange:** Andrea Mitchell (NBC News) tells Secretary of State Marco Rubio the CIA director judged the chip matter a failure, "the failure is that China has those chips"; he answers that protecting access is "an ongoing challenge". State Department year-end news conference, Dec. 9, 2026, as aired by NBC News, Meet the Press NOW.
- **Source:** NBC's own page and player, `https://www.nbcnews.com/meet-the-press/video/rubio-100-confident-state-department-accurately-informed-government-on-ai-chip-dangers-274980933903`. Network footage, not public domain. One 100 s pull (`*10-110`, 1920x1080); clip.mp4 = NBC clip 45.0 to 76.0, re-timed 29.97 to 30 fps with ffmpeg `framerate`; footage window clip 0.83 to 30.55.
- **Dashboard gate:** pass (template-meter65.html, render23.mjs, duck reading and check_short named in producer.md).
- **File:** final.mp4, 1080x1920, 63.3 s, 5.8 MB, -14.5 LUFS, -2.3 dBTP, md5 589d7666938450d881c93545236eb962.

## What changed from the pitch
The pitch planned Rubio's "100 percent confident" statement as the lead-in. NBC joins that statement to the Mitchell exchange with its own edit (a dip to white, clip 0.47 to 0.80), so the two may not be adjacent in the news conference. The Short starts after the edit, the statement is not shown, and the scoring brief says the two may not be adjacent. NBC's burned-in banner about "100% confident" stays on the footage.

## Reading (three runs, with the corrected brief)
- 3 claims. **3 played it down, 0 straight, 0 played up** (calls-3run.json, strict rule, all three unanimous). The first three runs, with the uncorrected brief, gave the same calls.
- **Heat 1.4, Proportionate** (verdict runs 1.3, 1.4, 1.5). Style (median run): "Reframes failure as ongoing challenge"; the three runs word it three ways.
- Made smaller, worded as the asker's charge: "the charge that China having the chips is a failure".
- Move: Selective answer x2 by `devices` (unanimous). The runs' `move` field is "both" on line 2 in 3 of 3 runs, which would make it 3; unruled.
- Leaned on: 3 reasoning, 0 trust, 0 emotion (unanimous).
- **Duck reading: 0 Ducked; every line "not asked" in 3 of 3 runs** (Mitchell made a statement, not a question). One earlier run, with the uncorrected brief, read 3 of 3 Ducked (`duck-out-build1-superseded/`); it is not used.
- Attack-only lines counted as made smaller: none.
- B5 flag: 3 of 3 on a three-sentence answer is a thin count.

## Gates
| Gate | Result |
|---|---|
| spec_diff (spec-v2.json) | exit 0, 18 justified |
| check_short --stills | build 1: FAIL item 19 ("Line by line" page 42% blank, limit 40%); fixed with longer line labels in the speaker's words; then STILLS PASS. v2: STILLS PASS, 0 FAIL |
| precheck.mjs (v2) | exit 1: CLIPPED "CALM"/"HOT" at the clip switch (the finding earlier accepted runs carry) and CARD TOO DENSE (accepted); nothing outside the safe box on the held card |
| precheck-worst.mjs | crashed on template-meter65 (the tool predates the v63+ card). Not a pass |
| open_card.mjs | exit 0, all text inside the safe box |
| Gates check 7b (`check_short --gates`) | not run as a separate step; the full check on the final file covers the same items |
| Narration before render | reordered: the six lines were voiced before the render so the card hold could be timed once |
| check_short full, build 1 | FAIL items 1 (NBC's dip to white at the in point read as flash frames) and 14 (two card pages turned 0.1 to 0.2 s too soon after their line). Rebuild 1 (v2): in point moved to 0.83, page times and hold moved, brief corrected and rescored, duck chips removed |
| check_short full, v2 (`full-check/check-final.md`) | **0 FAIL**, 9 NOT-MEASURED (no package, social or rulings files; stems not matched): INCOMPLETE, exit 3 |
| end_tail.py | **PASS**, tail 1.577 s, music -18.5 dBFS in the tail |
| Loudness | -14.5 LUFS, -2.3 dBTP (GAIN 0.5, limiter 0.76) |
| social_text.py | exit 0 |
| **Audit v2 (`audit-v2.md`)** | **FAIL: items 1, 2, 3, 4, 5, 8. PASS: 6, 7, 7b. This stopped the upload.** |

## What fails (audit v2)
1. **Two unresolved words in Mitchell's line (items 2, 8).** "It's": heard only by passes that start before the in point; her first word sits under NBC's dip to white, so the cut at 0.83 clips it (item 4). "and there's a failure.": no majority across 30+ passes; a lower voice at clip 6.54 to 6.82 and the on-camera mouth moving suggest Rubio interjects, which would put his words under her name. Needs a person to listen to clip 0.6 to 1.3 and 5.6 to 7.1. The description quotes both.
2. **The card draws "Ducked: 0 of 0" (items 1, 5).** template-meter65.html draws the Ducked row on the last page whenever `answers_page` is not "lines"; the spec cannot turn it off. Template change needed.
3. **Card wording (item 5).** The style line "Reframes failure as ongoing challenge" states the charge as fact while the narration says "a charge of failure". "Answered a narrower question" x2 sits beside "not a question". Overall heat 1.4 is below every line heat (1.6 to 1.8) with no scope label.
4. **One caption 0.28 s early (item 3):** "We now know China has those chips." `at` 9.40, spoken 9.68. One-line fix.
5. Also noted: the live count reaches "3 of 3" as the fade starts; the live heat switches to 1.4 before the third line ends; `devices` (2) against `move` (3) for the Selective answer count needs a ruling; "Nvidia" is in the title and description but not said on the tape (NBC's page text supports it).

## Narration
vo-v1, six lines, ElevenLabs, one take each. **Billed characters: 142.** Starts in final.mp4: 32.22 37.32 41.82 46.72 50.72 58.92. Lines 1 to 6 are unchanged by the rescoring (same count, heat, move).

## What I could not do
- Upload: stopped by the audit gate. No video id, nothing unlisted, nothing public, no cross-post.
- Listen to the audio: every word reading is a machine pass.
- Read www.state.gov (its own 403 page); the auditor confirmed Rubio's title on history.state.gov and NBC's lower thirds.
- No host was refused by the proxy this run. www.state.gov, www.c-span.org and www.cnbc.com returned their own 403 pages.
