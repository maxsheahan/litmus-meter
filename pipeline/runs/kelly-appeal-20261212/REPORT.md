# kelly-appeal-20261212: REPORT

**Mode: FULL. Result: NOT UPLOADED.** No video id. The Short was built twice (v1, then v2 with timing fixes), the independent audit failed v1 on four items, and the decisive one cannot be fixed inside the rules: neither single-exchange format honestly fits this exchange. Nothing was uploaded, nothing is public, no ElevenLabs call was made.

- **Slot:** paper (the Short for the paper's lead, 2026-12-12).
- **Paper story (lead):** "Federal appeals court rules the Pentagon cannot punish Sen. Mark Kelly for his video telling troops they can refuse illegal orders, and Hegseth vows a Supreme Court appeal".
- **Pitch:** issue #26, `pitch (paper): Mark Kelly on Hegseth's Supreme Court appeal (2026-12-11)`.
- **Exchange:** CNN, The Lead with Jake Tapper, Dec. 11, 2026. Tapper: "Secretary Hegseth just announced that they are going to appeal it. 'See you in the Supreme Court,' he said." Sen. Mark Kelly's (D-Ariz.) whole reply, about 112 s.
- **Source:** CNN's own video page and its own mp4 (1920x1080, 116.35 s), `https://edition.cnn.com/2026/12/11/us/video/dem-sen-kelly-on-trump-admin-they-dont-like-people-speaking-out-against-them-the-lead-jake-tapper`. Network footage, owned by CNN. source_check.py: `"ok": true`. `yt-dlp -F` lists formats; a 20 s pull and the whole clip downloaded.
- **Dashboard gate:** pass (template-meter66.html, render23.mjs, duck reading and check_short named in producer.md; intro_render.mjs, focus_end_render.mjs and mix_spotlight.py exist and are named).
- **Scoring:** the meter's own code through `claude -p` (signed in; no queue), three runs, $0.

## Why it was not uploaded

1. **The format does not fit, either way.** Tapper's line is a statement, not a question, and CNN's own rush transcript of the show (transcripts.cnn.com, The Lead, Dec. 11, 5 PM hour) shows he asks no question anywhere in the ruling part of the interview.
   - Built as `did-they-answer` (the pitch's format): `check_spotlight.py` **S3 FAIL**, because the intro's "asked" text must be a question ending in "?". Rewriting his statement as a question would not be word for word.
   - Built as `pivot` ("Asked Kelly about HEGSETH'S APPEAL / He talked about RIGHTS / Watch the turn."): check_spotlight passes, but the **independent audit fails it (item 5b)**: nothing was asked, the duck reading found 0 of 24 lines ducked (all "not asked"), the pitch itself says "Not pivot", and Kelly does answer the appeal ("whether it goes to the, you know, Supreme Court, that's, I am not going away on this issue"). "Watch the turn" would tell viewers he dodged, and no reading says so. I agree with the auditor.
2. **A second pitch is not allowed in one run**, and CNN published only this one clip of the interview, so there was no other window with a real question to narrow to.

The other audit FAILs on v1 (below) are fixable or are template behaviour; they did not decide it.

## Reading (three runs, whole reply)
- 24 lines, 23 claims. **6 played it up, 0 played it down, 17 straight** (calls-3run.json, strict rule).
- **Heat 2.7, Mixed Signals** (verdict runs 2.6, 2.7, 2.7). Style (median run): "Recounts grievances, then vows to persist". Hottest line 3.0: "I never thought for a second that I would have to defend the Constitution from the Secretary of Defense and the president."
- Made bigger (the meter's words, line 14): "the stakes of his own case, cast as millions of people's free-speech rights". Nothing made smaller.
- Moves: Us vs. them x4, Strength display x3, Raising the stakes x2, Repetition x1. Leaned on: 10 emotion, 8 trust, 5 reasoning.
- **Duck reading: 0 Ducked of 24** (every line "not asked"). The first duck run returned nothing because duck-read.mjs needs line ids and `said_before`, which video-plan.json does not carry; rerun with `duck-plan.json`.
- Attack-only lines counted as made smaller: none (nothing was counted as made smaller). Lines 7, 10, 17, 22 and 24 are counted as played up and describe the other side's motive or threat.
- Spotlight end screen: format pivot, lead "Played it up" (6 of 23), no second beat, then the end card. Beats A and E, 8.5 s.

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff (spec-v1.json, then spec-v2.json) | exit 0, 19 justified |
| add_marks.py | exit 0, 57 of 328 answer words underlined (17%) |
| check_short --stills (spec-v1) | **STILLS FAIL**, 5 FAIL: items 5 and 6 (seven underlines 0.18 to 0.69 s ahead of their words), 9 (needle), 25 (last call readable 0.03 s) and 17 (the old report card overflows with 23 claims; that card is not in the final file). Items 5, 6, 9 and 25 were fixed in spec-v2 (timing only). The check ran on Whisper base.en, not small.en: on this 116 s clip small.en had done 130 of about 350 word windows in 30 minutes |
| precheck.mjs | exit 1 with CARD TOO DENSE and OUTSIDE SAFE BOX only at 116.0 to 116.75 s, while the card builds in (both accepted by producer.md) |
| precheck-worst.mjs | crashed on the v63+ card, as in earlier runs. Not a pass |
| open_card.mjs | exit 0, all text inside the safe box |
| intro_render.mjs | exit 0 (did-they-answer and pivot) |
| focus_end_render.mjs | exit 0 |
| check_spotlight.py, did-they-answer build | **FAIL S3** (the intro's question does not end in "?"); S1, S2, S4 to S7 pass |
| check_spotlight.py, pivot build (v1) | PASS, S1 to S7 |
| end_tail.py (v1 and v2) | `{"verdict": "PASS", "narration": "none", "file_end_s": 129.133, "tail_music_rms_dbfs": -37.8, "problems": []}` |
| Loudness (v1 and v2) | -14.6 LUFS, -2.1 dBTP |
| check_short on the body (7b and 10b) | not completed: started on body-v2.mp4 and stopped once the audit result made the upload impossible |
| social_text.py | exit 0 |
| **Audit v1 (`audit-v1.md`, final-v1-audited.mp4 aa1b4add...)** | **GATE: FAIL items 1, 4, 5, 7** |

## Audit v1 findings
- **1a** The sixth played-up call never lands: the last line's call lands after the join at the body's close. Fixed in v2 (call_at 114.65).
- **1b** Every call sits under the next sentence (the v66 one-live-badge rule; template behaviour, a non-gating note in earlier audits).
- **4** The out-point cuts the end of "Defense.": the template closes 0.4 s before voice.end and CNN's clip ends 0.15 s after the word. Not fixed in v2; it needs a held last frame after the clip.
- **5a** From about 119 s the heat readout shows the whole answer's 2.7 beside line readings (template v65 behaviour).
- **5b** The pivot intro has no source. Decisive, see above.
- **7** The intro's arrowhead touches the last letter of "RIGHTS" (the card's arrow is fixed and clears only words of about five letters); the end screen's "THE STORY" badge sits outside the text safe box (the card's own layout).
- Passed: caption words and speakers, caption lock, loudness, music tail, names (kelly.senate.gov, senate.gov, CNN's profile of Tapper).
- package.json notes: "whole clip with no cut" is untrue of the joined file; "ran warm" should say Mixed Signals; one title option says "at the Supreme Court" where Tapper says "in".

## Transcript decisions (machine passes only; nobody listened)
- Tapper: Whisper hears "appeal at CU in the Supreme Court"; isolated passes hear "appeal. Let's see you in the Supreme Court"; CNN's captions print "appeal it. See you in the Supreme Court". Captioned as CNN's captions have it.
- Kelly, line 8: captioned "I said something, the president, and then, like, he said I should be hanged." Whisper small.en and large-v3-turbo give this at four speeds and three windows. CNN's closed captions print "I said something the president didn't like. He said I should be hanged."; CNN's rush transcript prints "I said something the President and then, like you said, I should be hanged." A human listen at clip 36.6 to 38.3 would settle it.
- "Then they tried to indict us" (both models in isolation, and CNN); "They try to take away" (both models, and CNN).
- Tapper says "Sure, it scares people" under Kelly at clip 83.8 to 84.6; not captioned. The meter tagged Kelly's "Scares people, scares them away" as Repetition without knowing he was echoing Tapper.

## What changed from the pitch
- The pitch first gave the in-point as 6.25 s, read off CNN's captions, which run about 6 s behind the audio. The question opens the clip at 0.1 s. Corrected on the issue.
- The picture is cropped to CNN's interview box (crop 722x406 at 1146,247, scaled to 1280x720): CNN aired the interview beside live pictures and a banner about the Milwaukee Islamic center attack. The crop also removes CNN's lower third naming Kelly.
- CNN's camera shows Kelly during the first 1.77 s of Tapper's line and Tapper from 1.77 to 6.43 s, over Kelly's first words, so each man's face sits over the other's name label for a moment.

## Files
- `final-v1-audited.mp4` (pivot intro, the file the audit read) and `v2/final.mp4` (same, with the timing fixes; md5 d498cde0...), both 1080x1920, 129.1 s, 26 MB. Neither was uploaded.
- `spec-v1.json`, `spec-v2.json`, `fix-v2.py`, `video-plan.json`, `duck-plan.json`, `runs/`, `calls-3run.json`, `transcripts/`, `audit-v1.md`, `contact-sheet.png`, `package.json`, `gates/`, `stills-check/`, `dta-attempt/`.

## Billed
ElevenLabs characters: 0 (narration off). No paid model call.

## What I could not do
- Find a format that fits a statement put to a guest who then answers it. If this shape should be allowed (many TV interviews are prompts, not questions), check_spotlight S3 and the did-they-answer intro need a ruling from Max, for example an intro that reads "They told him:" for a statement.
- Listen to the audio.
- Finish the machine check on the body, or re-audit v2.
- Hosts that refused: thehill.com (its own bot check, HTTP 403) and www.newsnationnow.com (HTTP 403). Neither was needed for the source and neither was worked around.
