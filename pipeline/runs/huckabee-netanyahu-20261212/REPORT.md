# huckabee-netanyahu-20261212: REPORT

**Mode: FULL. Result: UPLOADED, UNLISTED.** Video id `0caR31PBv7c` (https://youtube.com/shorts/0caR31PBv7c), 118.9 s, 1080x1920, 21 MB. Nothing is public; the 6 PM Pacific task (publish_due.py) makes it public. No ElevenLabs call (narration off).

- **Slot:** slot 2 (the second daily Short, format rotation). **Format:** `pivot`.
- **Pitch:** issue #27, `pitch (slot 2): Mike Huckabee on Netanyahu's vow to bring down Eisenkot (2026-12-11)`.
- **Exchange:** CBS News extended interview, published Dec. 11, 2026. Trevor Phillips (CBS News): "The outgoing prime minister has promised to do all he can to bring down Mr. Eisenkot. Said yesterday, in terms, sooner than you think. If you had a message for him, what would it be?" Mike Huckabee, U.S. ambassador to Israel: his whole reply, about 88 s.
- **Source:** CBS News's own video page and HLS stream (1920x1080), `https://www.cbsnews.com/video/extended-interview-mike-huckabee-on-gadi-eisenkots-call-with-trump-whats-next-for-netanyahu/`, source seconds 295.0 to 400.2 (only 275 to 420 was downloaded). Network footage, owned by CBS News. source_check.py: `"ok": true`.
- **Dashboard gate:** pass (template-meter66.html, render23.mjs, duck reading and check_short named in producer.md; intro_render.mjs, focus_end_render.mjs, mix_spotlight.py exist and are named).
- **Scoring:** the meter's own code through `claude -p` (signed in; no queue), three runs, $0.

## Reading (three runs, whole reply)
- 13 lines, 13 claims. **5 played it up, 0 played it down, 8 straight** (calls-3run.json, strict rule).
- **Heat 3.0, Mixed Signals** (verdict runs 2.9, 3, 3). Style (median run): "Declines, then pivots to grievance". Hottest lines 3.6: "what we call in America Trump derangement syndrome..." and the Washington Post joke.
- Made bigger (the meter's words, line 9): "critics as irrationally hostile to Trump". Nothing made smaller.
- Fallacies in the verdict: Red herring, Straw man, Poisoning the well. Leaned on: 11 emotion, 2 reasoning, 0 trust.
- **Duck reading: 0 Ducked of 13** (line 1 "answers": he says he has no message; the rest "aside"). duck-read.mjs needs line ids and `said_before`, so it ran on `duck-plan.json`.
- Attack-only lines counted as made smaller: none. Lines 9 and 10 (Trump's critics, the Washington Post) are counted as played up and are about the other side.

## Intro and end
- Intro (pivot, 4.8 s, on the Straight bed's beat): "Asked Huckabee about NETANYAHU'S PROMISE / He talked about TRUMP / Watch the turn."
- Spotlight end (9.2 s, Overplaying variant): pick_focus lead "What he leaned on" (emotion 85%), no second beat; beats D (style "Declines, then pivots to grievance", 8 stated plainly / 5 made it bigger / 0 made it smaller, leaned on 2 reasoning / 0 trust / 11 emotion) then E (the end card, "Read the full story / litmustimes.com").

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff | exit 0, 18 justified |
| add_marks.py | exit 0, 20 of 205 answer words underlined (10%) |
| check_short --stills | STILLS FAIL on item 17 only: the old report card's layout (105.5 s on), which is not in final.mp4. Earlier passes failed items 5 (three underlines early), 9 (needle) and 19 (header over the footage); all fixed. Ran on Whisper base.en |
| precheck.mjs | exit 1: findings only at 105.25 s and later (the old card) plus CARD TOO DENSE |
| precheck-worst.mjs | crashed on the v63+ card, as in earlier runs. Not a pass |
| open_card.mjs | exit 0 |
| intro_render.mjs | exit 0 ("a message for Netanyahu" was outside the safe box; "Netanyahu's promise" fits) |
| focus_end_render.mjs | exit 0 |
| check_spotlight.py | PASS, S1 to S7 |
| end_tail.py | `{"verdict": "PASS", "narration": "none", "file_end_s": 118.9, "tail_music_rms_dbfs": -35.3, "problems": []}` |
| Loudness | -14.7 LUFS, -2.2 dBTP |
| check_short on the body (10b) | exit 1 with two FAILs, neither in final.mp4: item 17 (old card layout) and item 20 (the raw body's true peak, -1.0 dBTP; the mixed file is -2.2). No FAIL on a footage item. An earlier pass failed items 1 and 28 (29.97 fps source against the 30 fps render) and 5 (one underline 1.29 s early); fixed |
| producer.md 7b (`--video body.mp4 --gates`) | not run: check_short refuses `--gates` with `--video` |
| social_text.py | exit 0 |
| Audit v1 (`audit-v1.md`, on the earlier file) | GATE: FAIL items 4, 5 |
| **Audit v2 (`audit-v2.md`, final.mp4 d49fcc87...)** | **GATE: PASS** |

## Rebuilds (five body renders in all; said plainly because the prompt allows two per failed gate)
1. First render.
2. After the stills check: three underline starts, the needle calls, a shorter header, and voice.end moved so his last word is inside the close.
3. Header cut to one line (it sat 5 px above the footage, minimum 6): "If you had a message for him [Netanyahu], what would it be?"
4. The last claim's call lands a second before the close, so the count reads 5 of 13 (it read 5 of 12).
5. After the body check and audit v1: constant 30 fps picture, one more underline start, and Huckabee's last frame held.

## Audit findings
- v1 item 4 (fixed): CBS cuts the camera to Phillips 0.02 s after Huckabee's last word, so three frames showed Phillips under Huckabee's name. The last frame of Huckabee is now held from clip 105.167 and the close is at clip 105.20. Sound untouched.
- **v1 and v2 item 5, not fixed, needs a ruling:** the dashboard HEAT number shows each line's heat, then switches to the whole answer's 3.0 when the last call lands (final 108.17) and holds it to the close. The last line's own 2.0 is never shown. This is template-meter66 behaviour (producer.md step 5: "the live HEAT readout lands on the card heat") and a run may not edit the template. Audit v2 lists it apart from the gate.
- Not failed, noted: Phillips's name line stays under Huckabee's face for 6 silent frames at the answer start; the intro arrowhead ends close to the "P" of TRUMP; a grey bar sits left of the last caption; the intro's blurred background is Phillips's frame; the end screen says "made it bigger" and "inflated" where the dashboard says "played it up".

## Transcript decisions (machine passes only; nobody listened)
- "Mr. Eisenkot": Whisper hears "Eisenhower" / "Eisenkart"; CBS's captions give Eisenkot.
- "court cases filed": Whisper's whole-file passes print "A court case is filed"; small.en on short windows and CBS's captions print "court cases filed". Captioned as CBS has it.
- "out of hand as ridiculous": some short Whisper windows print "is ridiculous"; CBS prints "as". A listen at clip 56.4 to 57.0 would close it.
- "Look, it's something": one Whisper pass hears "it's it's"; captioned once, as CBS has it.

## What changed from the pitch
- The pitch's out-point (source 398.6) was wrong: the answer runs to source 400.2 ("...of Israel as a nation and as a people"). The first cut dropped those words; caught and recut before scoring.
- The header shows only the question's last sentence, with [Netanyahu] in brackets; the full question is captioned as spoken.

## Billed
ElevenLabs characters: 0. No paid model call.

## What I could not do
- Listen to the audio.
- Check Huckabee's title on the embassy's own page: il.usembassy.gov answered 403. Not worked around; the title is from CBS's page.
- WebFetch of edition.cnn.com articles returned HTTP 451 during the Scout; www.pbs.org returned 403. Neither was needed.
