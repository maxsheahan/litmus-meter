# frank-colonel-20261211: REPORT

**Mode: FULL. Result: UPLOADED UNLISTED.** Video id `VKVSoJ0MbOE` (https://youtube.com/shorts/VKVSoJ0MbOE), privacy unlisted (upload.json). It goes public only through the separate 6 PM Pacific task (publish_due.py).

- **Slot:** second daily Short (format rotation). **Format:** `did-they-answer` (no pivot qualified).
- **Pitch:** issue #20, `pitch (slot 2): Patrick Frank on why a colonel ran the Kuwait strike investigation (2026-12-10)`.
- **Exchange:** Chairman Roger Wicker (R-Miss.) presses Lt. Gen. Patrick Frank on whether it was unusual to have a colonel investigate the March 1 strike in Kuwait: "you've dodged it now three times". Senate Armed Services Committee confirmation hearing, Dec. 10, 2026.
- **Source:** the Senate's own archive, `https://www.senate.gov/isvp/?comm=armed&type=arch&filename=armedA121026`, U.S. government footage. One 165 s pull (`*5445-5610`, format 712, 1280x720, 30 fps). Window shown: hearing 5564.56 to 5592.6 (clip2.mp4 = hearing 5564.0 to 5593.0; footage clip2 0.56 to 28.60). source_check.py: `"ok": true`.
- **Dashboard gate:** pass (template-meter66.html, render23.mjs, duck reading and check_short named in producer.md).
- **File:** final.mp4, 1080x1920, 60.4 s, 6.0 MB, -14.9 LUFS, -2.2 dBTP, md5 6ba1bf85747ebac6c36c0455d37e1efe.
- **Scoring:** the meter's own code through `claude -p` (signed in; no queue), three runs, $0.

## What changed from the pitch (rebuild 1)
The pitch planned the whole 61 s exchange (three asks, five answer lines). Build 1 did that (5 claims, 4 played down, heat 1.3, Ducked 5 of 5; kept in `v1-audited/`) and the independent audit failed it on two items: the general's call chips sat under the chairman's follow-up captions for about 14 s, and a close-up of Sen. Kaine sat under other speakers' name labels. Splitting the answer into three clips clears the chips but fails the machine check (needle, item 9), and the template may not be edited in a run. So the Short was narrowed to the chairman's third ask ("I just, I think you should answer the question because you've dodged it now three times. It's unusual.") and the general's whole answer to it, and that window was rescored from scratch (new plan, three new runs, new verdict, new duck reading, narration re-voiced). The chairman's broken-off "How typical is it for it to be someone of..." just before the in point is not shown; the brief and the description say what came before.

## Reading (three runs on the shown window)
- 3 claims. **2 played it down, 1 straight, 0 played up** (calls-3run.json, strict rule; both played-down calls unanimous).
- **Heat 1.3, Proportionate** (verdict runs 1.3, 1.3, 1.3). Style (median run): "Gives a reason, not the answer".
- Made smaller: "the charge that appointing a colonel to investigate was unusual" (readings, word for word on line 1).
- Move: Selective answer x2. Leaned on: 1 reasoning, 2 trust (3-run majority).
- **Duck reading: 3 of 3 Ducked** (line 1 direct, "answers a different question"; lines 2 and 3 carried; none voided). The reader judged line 1 against the chairman's broken-off "How typical is it" clause, which the cut drops; the same question in substance.
- Attack-only lines counted as made smaller: none.
- B5 flag: a three-line answer is a thin count.

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff (spec-v2.json) | exit 0, 19 justified |
| add_marks.py | exit 0, 6 of 37 answer words underlined (16%). The two marks' `at0` were moved +0.64 / +0.55 s by hand after the stills check measured the underline that far ahead of its words (noted in deviations) |
| check_short --stills | build 1 first layout: FAIL items 5, 9, 14, 25, 33; fixed in the spec. v2: STILLS PASS, 0 FAIL |
| precheck.mjs | exit 1 with only CARD TOO DENSE (accepted by producer.md) |
| precheck-worst.mjs | crashed on the v63+ card (the tool predates it), as in earlier runs. Not a pass |
| open_card.mjs | exit 0, all text inside the safe box |
| Gates check 7b (`check_short --gates`) | not run as a separate step; the full check on the final file covers the same items |
| Narration before render | voiced before the render so the card hold could be timed once |
| end_tail.py | **PASS**, tail 1.542 s, music -19.7 dBFS in the tail |
| Loudness | -14.9 LUFS, -2.2 dBTP (GAIN 0.5, limiter 0.76) |
| check_short full (`gates/check-final.md`) | **0 FAIL, 9 NOT-MEASURED: INCOMPLETE, exit 3, not exit 0.** The unmeasured items need a PACKAGE.md, SOCIAL.md, RULINGS.md and mix stems the cloud run does not have (items 1 partly, 20 partly, 22, 23, 30, 31, 34, 37, 39). Uploaded on zero FAIL plus the audit, as the earlier cloud Shorts were; say if this should hold an upload |
| social_text.py | exit 0 |
| Audit v1 (`v1-audited/audit-v1.md`, build 1) | FAIL items 2, 8. Rebuild 1 |
| **Audit v2 (`audit-v2.md`, final.mp4 6ba1bf85...)** | **GATE: PASS, all nine items** |

## Auditor's notes on v2 (none gating; for Max)
- The line called Straight ("and I directed this officer...") sits over the previous claim's "Played down" chip for 4.1 s before its own call lands (the v66 one-live-badge rule); "Straight" then stands 1.87 s before the fade.
- The PATRICK FRANK label sits over the chairman's face for 0.94 s because the Senate camera cuts late.
- "Ducked: 3 of 3" on the card is one direct duck and two carried; the description says so, the screen does not.
- One clean Whisper pass hears a stray "you" ("I just you I think"); the caption drops it. No one listened to the audio; every word reading is a machine pass.
- `report.use.numbers` = 1 matches no line; it is drawn nowhere.
- A 9 px call bar left of the caption is 19 to 28 px outside the safe box (not text).

## Narration
Six lines, ElevenLabs, one take each. **Billed characters: 293** (149 for build 1's six lines in `v1-audited/vo-v1`, 144 for the six v2 lines in `vo-v2`). Starts in final.mp4: 30.54 33.9 39.32 44.77 48.69 56.01.

## What I could not do
- Reach exit 0 on the full machine check (see Gates).
- Listen to the audio.
- Verify "six killed", "March 1" and "Kuwait" on an official page; they come from the hearing (Sen. Kaine's words) and AP's report.
- No host was refused by the proxy in this run. www.npr.org returned its own 503 to one fetch.
