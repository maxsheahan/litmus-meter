# garcia-huang-nvidia-20261217: REPORT

**Mode: FULL. Result: UPLOADED, UNLISTED.** Video id `Dze5DkNm2uU` (https://youtube.com/shorts/Dze5DkNm2uU), 150.1 s, 1080x1920, 25.1 MB. Nothing is public. No ElevenLabs call (narration off).

dash2: yes (direct, 6 units in one exchange per analysis run, three analysis runs, dash-qa failures 0)

- **Slot:** slot 2. **Pitch:** issue #83, `pitch (slot 2): Robert Garcia on whether Jensen Huang can keep running Nvidia (2026-12-16)`. **Format:** `friendly` ("Did anyone push back?"), host_lean left (the last friendly pitch, #35, was right).
- **Exchange:** CNN, "Erin Burnett OutFront", Dec. 16, 2026. Erin Burnett's whole question (35 s, ending "At this point, can he keep running that company effectively?") and Rep. Robert Garcia's (D-Calif.) whole answer ("Absolutely not." through "So a lot of questions to be answered."). One take, no cut inside.
- **Source:** CNN's own video page and HLS stream (1920x1080), https://www.cnn.com/2026/12/16/politics/video/ebof-top-dem-huang-should-not-be-running-nvidia, video seconds 4.95 to 119.03 (only 0 to 150 was downloaded). Network footage, owned by CNN. source_check.py: `"ok": true`.
- **Dashboard gate:** pass (template-meter66.html and render23.mjs exist and are named in producer.md; duck reading and check_short named; intro_render.mjs, focus_end_render.mjs, mix_spotlight.py exist and are named). 72d77a1 and 00832b4 are ancestors of main.
- **Scoring:** the meter's own code through `claude -p` (signed in; no queue), three runs, $0.

## Reading (three runs)
- Garcia: 21 lines, 20 scored. **2 played it up, 0 played it down, 18 straight** (calls-3run.json, strict rule). The two: "This is a national security crisis." and "And what's the most outrageous is here you have the president who is invested himself."
- **Heat 3.5, Running Hot** (verdict runs 3.5, 3.5, 3.5; the line average is 1.9, the whole-answer verdict is raised by "alarm before facts" and one fallacy). Style: "Agrees, then escalates to alarm". Fallacy named: Ad hominem ("He and his family are invested in Nvidia,"). Move: Raising the stakes x4.
- **Left standing: 8 of 8 checkable claims** (standing.json, three runs; all read as charges): the affair with a possible Chinese spy; multiple affairs with women from other countries; not disclosed; should have disclosed under his clearance; the president is invested; he and his family are invested in Nvidia; the president says he should be rehired; J.D. Vance called into the board meeting. Burnett's next words: "Yeah, I mean, and as you point out, it was clear where the board stood, right? They unanimously said you got to get out. You lied to us. At the very least, you lied to us about multiple things. Not even the tip of the iceberg about what you're talking about. He's only CEO because the president told the board that he was exonerated, which was not true." Then a new question. The reading says only that nobody on camera checked the claims, never that they are false.
- **Host:** Burnett's 8 question lines read straight except "That's the whole reason he's the CEO of Nvidia.", played up in 2 of 3 runs (heat 2.7).
- **Duck reading:** 0 Ducked of 21 lines (he answers "Absolutely not").
- Attack-only lines counted as made smaller: none (nothing was read as made smaller).

## Intro and end
- Intro (friendly, 5.3 s, on the Straight bed's beat): "Erin Burnett asked Garcia: '…That's the whole reason he's the CEO of Nvidia. At this point, can he keep running that company effectively?' / Did anyone push back?"
- End screen (cards/end-friendly.html, 30.7 s, hold_x 2, Overplaying variant): beat L "Left standing: 8 of 8 claims. Erin Burnett moved on without checking", four of the eight claims shown as rows with "No follow-up" (one per subject; endrows.py), "4 more stood too. Her reply: 'Yeah, I mean, and as you point out…'"; beat Q "How she asked: 'That's the whole reason he's the CEO of Nvidia.' Her question: Played it up. Garcia's answer: 2 of 20 lines played it up"; beat E the end card ("Read the full story / litmusreport.com").

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff | exit 0 (20 justified) |
| add_marks.py | exit 0 |
| ruling_lint.py | PASS |
| dash-qa.mjs | failures 0 |
| check_short --stills, precheck (5b, 6), 7b | not run: they read the meter66 layout and the body is dash2 (producer.md 5-dash2 item 5) |
| pick_focus.py | not applicable: it refuses the format `friendly`; friendly_end.py builds the end screen (as in the 12-13 friendly runs) |
| intro_render.mjs | exit 0 |
| friendly_end.py, focus_end_render.mjs | exit 0 |
| thumb_card.mjs | exit 0 (one-face card, a frame of Garcia from the source footage, "On CNN", "8 claims, no pushback") |
| check_spotlight.py | PASS, S1 to S7 (the first join failed S1: I had cut the body 0.43 s before render23's own close; rejoined at the body's close, 114.081) |
| end_tail.py | `{"verdict": "PASS", "narration": "none", "file_end_s": 150.067, "tail_music_rms_dbfs": -36.3, "problems": []}` |
| Loudness | -14.3 LUFS, -2.1 dBTP |
| Audit v1 (`audit-v1.md`, an agent that did not build it) | **FAIL items 2, 3.** 2: the caption dropped "just" ("he should have just been disclosing"). 3: 8 of 24 measured caption words more than 0.3 s from the speech onset (line starts placed inside the pause before them). Items 1, 4, 5, 6, 7, 7b, 8 PASS |
| Audit v2 (`audit-v2.md`, a second agent, items 2 and 3 on the rebuild) | **PASS both.** All 25 measurable line starts within 0.05 s of the onset; largest offset +0.27 s ("all" in "at all") |
| upload_youtube.py --preflight | ok |
| social_text.py | exit 0 |
| thumb_open.py | exit 0 after the audio was padded 0.07 s to the picture's length (the tool refuses when the mix's audio is shorter than the picture; same fault as the 12-16 and 12-17 runs; the tool needs a fix on main) |
| check_short on the body (10b, full) | not run: it crashed on the dash2 body in today's first-slot run and does not model it |
| upload.json | `"privacy": "unlisted"`, `"thumbnail": "set after processing"` |
| watch_privacy.py | started after the upload; privacy-watch.json is committed when its 15 minutes end |
| crosspost_record.py | exit 2: ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). Dze5DkNm2uU is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand. |

## Rebuilds (three body renders, one upload)
1. v1: audited, FAIL 2 and 3 (files in v1-audited/).
2. v2: "just" restored in the caption; words whisper placed inside a silence moved to the next 10 ms RMS speech onset. My own frame check found "As" (part of that clearance) still 0.5 s early, so it was not sent to audit (v2-audited/).
3. v3 (uploaded): each line's first word moved to the onset after its pause; "he should not be running the company at all" spread over its measured span. Audited, PASS.
The prompt's limit is two fix-and-rebuilds. I counted the S1 rejoin (no re-render, the same three renders joined at a different second) as part of v1, so v2 and v3 are the two. If that reading is wrong, this run went one over.

## Needs Max's eye
- **"Her question: Played it up"** rests on one of her eight lines, in 2 of 3 runs; the stamp on screen does not carry "2 of 3 runs" (the description does). Her other seven lines read straight.
- **Two readings on one Short.** The dash2 body's own analysis (answer state "ANSWERED", emphasis gauge toward Overplay) and the meter's count on the end screen (2 of 20 played up) are separate readings. They agree in direction here.
- **Two Huangs.** Near the end Garcia says "who Ms. Huang is" (the woman, not Jensen Huang); the caption shows it as he said it, and the description says she is a different person. Nothing on screen says so.
- **The caption of line 10 has "just"; the scored text does not** (a filler word, restored after audit v1; the scores were not re-run).
- **Line 13**: "is here you have" follows CNN's captions; one Whisper pass heard "is here. Here you have", another "is that here you have".
- **"Will"** in the question is CNN's Will Ripley (named in CNN's captions just before the clip); his surname is not on screen.
- The end screen shows 4 of the 8 left-standing claims; the count on screen is 8 of 8.
- build_spec.py printed "parts give 2.93, score 3.5: dims are pre-floor?": the verdict's dimension average is 2.93 and its rules raise the score to 3.5; the spec carries 3.5, the meter's own number.
- A possible half-second at clip 69.98 to 70.41 ("did not do" / "And so"): audit v2 could not tell by measurement which burst starts "And"; by ear check at final 75.2 to 76.1 s.
- 0.43 s of silent picture after Garcia's last word (Burnett starts to react; her "Yeah" is muted and not heard, audit v1 item 4 PASS).

## Could not do
- Listen. Every word decision is from machine transcripts and CNN's captions.
- Check the numbers against the paper page (step 13): this box cannot see the built site. The Short's numbers are its own reading of this exchange.
- Whisper's clip pass hallucinated in the first seconds; caption words come from the source-window pass, a second clip pass and CNN's captions, and word times from the source-window pass moved to measured onsets (align.py, refine.py, refine2.py).
- This run fired at 04:45 Pacific and the upload finished about 07:25 Pacific, after the 04:37 paper.
