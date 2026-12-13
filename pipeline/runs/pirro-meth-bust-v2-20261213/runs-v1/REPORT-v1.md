# pirro-meth-bust-20261213: slot 2 Short, friendly-interview format ("Did anyone push back?")

- **Mode:** FULL. Pitch: issue #35. Slot: slot 2 (scheduled). Narration: none (no ElevenLabs call, 0 characters billed).
- **Dashboard gate:** pass (template-meter66.html and render23.mjs exist and are named in producer.md; duck reading and check_short gates in producer.md; intro_render.mjs, focus_end_render.mjs, mix_spotlight.py exist and are named).
- **Source:** Fox News's own clip page, "Cartels are 'relentless' in their efforts to get drugs into US, Jeanine Pirro says" (https://www.foxnews.com/video/6409620324112, published 2026-12-12; HLS 1280x720 via yt-dlp from the cloud box). Network footage, Fox News owns it. source_check.py: ok. Only source 45 to 200 s was downloaded. Window: about source 73.9 to 175.6 s (clip t = src.mp4 28.58 + t, and src.mp4 starts at about source 45; see spec voice.cut_note); footage clip 0.30 to 102.00, one take, no internal cut; last frame held from clip 101.98.
- **People:** Kayleigh McEnany, host of Saturday in America, Fox News (foxnews.com/person/m/kayleigh-mcenany). Jeanine Pirro, U.S. Attorney for the District of Columbia (Fox's page and chyron; justice.gov answered this box with a browser challenge, not worked around).
- **Scoring ($0, claude -p signed in, no queue):** the meter's own code, three runs. Pirro: 19 lines, 18 claims; **7 of 18 played it up, 0 played it down, 11 straight**; heat **2.9 Mixed Signals** (verdict runs 2.9, 2.9, 3.0); style "Record bust as policy vindication"; fallacies Unsupported superlative, Appeal to fear. Duck reading: 0 Ducked of 19. McEnany's question: straight in 3 of 3 runs (heat 1.3 to 1.5).
- **F1 left standing:** 13 claims, **13 left standing**, 0 checked (majority of 3 runs). Host's next words: "It is, and that FTO designation of a terrorist organization enabled this to happen. It's an incredible accomplishment."
- **Attack-only lines counted as made smaller:** none (no line reads as made smaller).
- **Intro:** friendly on-beat intro, 5.3 s ("Kayleigh McEnany asked Pirro:" + the question word for word + "Did anyone push back?"). **End screen:** friendly, 16.1 s, two beats: "Left standing 13 of 13 claims" then "How she asked: Straight", then the litmustimes.com end card with a music tail.

## What a reader should know
- **The end screen shows 3 of the 13 left-standing claims.** The card draws one row per claim and 13 rows run off the screen (trial render: the 9th row sits below y 1900). The count stays 13 of 13; the rows are the left-standing claims on lines the meter read as played up and tagged Unsupported superlative ("President Trump was the first person to recognize", "fentanyl deaths are lower than ever", "meth deaths are lower than ever"); the next line says "10 more stood too" (endrows.py). The card needs a row cap or paging for long answers: a tool change, not made in this run.
- **The 13 include claims the host herself had reported** (468,000 kilograms, in her own introduction before the window) and two charges against the cartels. The reading only says her next words did not test them.
- **The footage ends on Pirro's last word.** A first build kept McEnany's reply ("It is ... an incredible accomplishment") in the footage as a second question clip; check_short cannot read the live heat when the last clip is a question clip (item 11), so the reply is quoted on the end screen instead, as in the ruled sample.
- **pick_focus.py does not know the friendly format** (exit: not one of its formats); the friendly end screen does not use it. producer.md step 7c still tells the run to call it.
- **Scoring was run twice.** The first plan had one sentence per line (12 lines, captions up to 38 words); it was replaced by a clause-level plan (19 lines) before any count was read. A leftover dial-2.json from the stopped first pass was resumed by mistake and failed combine3 ("text differs from the plan"); run 2 was redone clean.
- **Transcript:** machine transcript (Whisper small.en), checked against Fox's own captions. Fixes: "Janine" to Jeanine, "Kaylee" to Kayleigh. Readings that differed between passes: "largest precursor of methamphetamine bust" (one pass: "precursor methamphetamines bust"), "forced them into a port" (one pass: "force them"), "amount to" (one pass: "amounts to"); captioned as two of three readings have it.
- **check_short needed setup the prompt does not give:** scipy, SHORT_CHECK_FONTS / NODE_PATH / WHISPER_MODEL, --template, and whisper-cli on PATH. Four parallel whisper-cli at 4 threads each stalled on this 4-core box (minutes per 2 s window); a one-thread wrapper brought the stills check to 140 s. The stills and body checks ran on Whisper base.en.
- **Page match (step 13):** not applicable; this Short is independent of the paper's stories and was built after the 04:37 paper run (this task fired at 04:45 Pacific, not 03:13).

## Gates
| gate | result |
|---|---|
| source_check.py | ok |
| combine3 / verdict3 | exit 0 / exit 0 |
| duck-read (duck-plan.json) | exit 0, 0 Ducked of 19 |
| standing.py | exit 0: 13 claims, 13 left standing |
| spec_diff.py | exit 0, 19 justified |
| add_marks.py | exit 0, 22% underlined |
| check_short --stills | STILLS FAIL on item 17 only (the old report card's layout, from 102.0 s, not in final.mp4). Earlier passes failed items 5, 6 (eight underlines early or late), 9 (needle), 11 (first build only) and 19 (header); fixed in fix.py |
| precheck.mjs | exit 1: every finding is at or after 108.5 s of the first build, on the old report card (not in final.mp4); none on the footage |
| precheck-worst.mjs | crashed in the tool (TypeError: Cannot read properties of null (reading 'closest'), precheck-worst.mjs:71) after printing card-only findings |
| render23.mjs | exit 0, close 101.7 |
| intro_render.mjs friendly | exit 0, 5.3 s; stills looked at |
| focus_end_render.mjs | exit 0, 16.1 s; stills looked at |
| thumb_card.mjs | exit 0 (stack: McEnany / Pirro, stamp Left standing) |
| mix_spotlight.py | exit 0: -14.3 LUFS, -1.6 dBTP, Overplaying variant |
| end_tail.py final.mp4 none "" | PASS (tail music -35.6 dBFS) |
| check_spotlight.py | PASS, S1 to S7 |
| check_short on body (10b) | exit 1 with three FAILs, none in final.mp4: 17 (old card layout), 20 (raw body true peak -1.2; the mixed file is -1.6), 33 (footage-to-card switch after the close). No FAIL on a footage item |
| producer.md 7b (--video --gates) | not run: check_short refuses --gates with --video (same as the Dec. 12 run) |
| social_text.py | exit 0 |
| audit v1 (independent subagent) | FAIL on four fixable items: line 10 caption "forced" against 13 of 17 short Whisper windows hearing "force"; the end screen calling both the 13 and the 18 "claims"; the description saying the host's reply is in the footage; and the end-screen tab at y 176 |
| audit v2 (independent subagent, rebuild 2) | no FAIL. Caption now "force them into a port"; end screen "7 of 18 lines played it up"; description corrected. The tab is classed as template design: top:176px is fixed in both end-friendly.html and focus-end.html (the end screen on every Short uploaded since Dec. 11), readable and unclipped; a run may not edit the card |
| upload_youtube.py (LITMUS_UPLOAD_PRIVACY=unlisted) | exit 0, thumbnail set |

## Result
- **Video:** https://youtube.com/shorts/48_ey-DSFEg, **unlisted**, 123 s (final.mp4, 1080x1920, 23 MB, under 50 MB). Goes public with the 6 PM Pacific publish task.
- **Rebuilds:** 2 (rebuild 1 after the stills check: timing, header, footage ends on Pirro's last word; rebuild 2 after audit v1). v1's spec is kept as v1/spec-v1-audited.json.
- **Count:** 7 of 18 lines played it up, 0 played down. **Heat:** 2.9 of 5, Mixed Signals. **Left standing:** 13 of 13 claims.
- **Recommended title:** “Fentanyl deaths are lower than ever”: Jeanine Pirro to Kayleigh McEnany. Did anyone push back?

## For Max to decide (noted by the audits, not failures)
- The chip under a caption shows the previous line's call until the current one lands: "Played up" sits for about 11 s (final 42.4 to 53.8) under a line called Straight. Template behaviour.
- The description says captions were checked against Fox's own captions; for line 10 the caption follows the Whisper tally ("force") where Fox reads "forced".
- The friendly end card needs a row cap for long answers, and its tab sits at y 176, above the 230 line the intro gate uses.
- Sides: this is the first friendly pitch in the issue list and it is a right-leaning host; the unposted sample was too. The next friendly pitch should be a left-leaning host.
- Could not do: verify Pirro's title on justice.gov (browser challenge, not worked around); a human listen on "force/forced" and on the first 0.3 s of the footage (two of eight Whisper passes hear a stray syllable before "You have been").
