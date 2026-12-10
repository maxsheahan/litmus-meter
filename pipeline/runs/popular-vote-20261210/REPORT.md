# popular-vote-20261210: REPORT

**Format:** `same-question` (kind C), the first build of this ruled format. **Result: built, checked, audited; NOT UPLOADED** (waiting on Max's word). Final: `out/final.mp4`, 112.4 s, 1080x1920, -14.9 LUFS, -2.3 dBTP.

**The set.** Senate Homeland Security and Governmental Affairs Committee, nominations hearing of Nov. 19, 2026 (senate.gov ISVP `comm=govtaff filename=govtaff111926`, the committee's own video). Sen. Richard Blumenthal (D-Conn.) asks four Trump nominees, back to back, "who won the popular vote in 2020?":

| # | Nominee (post) | Source seconds | Call | Count |
|---|---|---|---|---|
| 1 | Michael LoSapio (CISA director) | 2847.50-2874.15 | Ducked | 2 of 2 claims played down; D1: 4 of 4 lines Ducked (2 direct, 2 carried) |
| 2 | Michael Chamberlain (Office of Government Ethics director) | 2897.50-2927.10 | Ducked | 2 of 2 played down; D1: 2 of 2 Ducked |
| 3 | Mark Priebe (Education Dept. inspector general) | 2941.95-2959.15 | Answered | 2 of 2 straight; D1: no duck |
| 4 | Dennis Kirk (Interior Dept. inspector general) | 2962.50-2975.94 | Answered | 2 of 2 straight; D1: no duck |

Order: the order asked (LoSapio first is also the most surprising answer). Balance: one-sided by design (a Democratic senator, four Republican-administration nominees); one source, the committee's webcast. Not every segment is from a different event: the scout rule "different events" is broken on purpose, because the same senator asking the same words of four people is the cleanest form of Max's definition. Freshness: three weeks old; Max kept it (2026-12-10: "Keep the 2020 if it's less stale") and asked that it own its age: an "Oldie but goodie · Senate hearing · Nov. 19" stamp on the intro and a dated line on the closing tally.

**How it was made.**
- Footage found with whisper base.en over the full 95 min hearing; each answer cut in measured silence (rms.py), cut notes in each `seg*/base-spec.json`.
- Scoring: three meter runs and the D1 duck reading per segment, $0. This box's Claude CLI is not signed in, so `claude -p` was replaced on PATH by `tools/claude-queue-shim.py`, which queues the meter's exact system prompt, user message and schema; a Claude subagent answered the 76 meter calls fresh, and the session answered the 4 D1 calls. No paid model call.
- `verdict3.py` returned no verdict: the meter gives a whole-excerpt verdict only from 3 scored claims (server/synopsis.ts MIN_CLAIM_LINES) and each segment has 2. `seg*/verdict.json` is a marked stand-in (mean claim heat) only to satisfy `build_spec.py`; a kind C Short shows no report card, so none of it reaches the screen.
- duck-read.mjs needs plan lines as `{id, text}` (`video-plan-ids.json`); the first pass with plain strings sent "undefined" lines and was discarded.
- New animated intro (from shorts-intro/intro-many-v1.html, 5.4 s) and a new end screen (tally + the animated end card from shorts-endscreen/endscreen-v1.html scene E, 8.5 s) are prepended/appended by ffmpeg in place of the 2.5 s card and the template end card. Music: mix-compilation.sh, Straight bed, -33; end_card_music PASS.
- Tool change: `compile_spec.py` takes an optional per-segment `key_line` (the line that carries the call); "answered" otherwise lands on the first head, which put Kirk's chip on "I liked what he said." Test added (test_compile_spec, 10 pass).

**Gates.**
| Gate | Result |
|---|---|
| spec_diff per segment | PASS x4 |
| add_marks (underlines) | PASS x4 (Chamberlain re-picked to stay under 25%) |
| Stills, compiled spec | 2 FAIL, both explained below |
| compile_spec | exit 0 |
| Full check, body render v3 (`out/full-check-v3`) | 3 FAIL, 7 NOT-MEASURED. Item 20 (true peak -1.1) is the body before the limiter; the final file measures -2.3 dBTP. Items 9 and 25 are below |
| Independent audit (`audit-v1.md`) | 3 FAIL, all fixed in v3: Priebe caption "and" removed (4 of 6 Whisper passes and the waveform), LoSapio first caption moved to 1.10 s, Kirk's "Answered" chip moved to "Joe Biden won the popular vote in 2020." Calls and counts all PASS |

Open check findings (not fixed, judged): item 9 "Chamberlain: needle not at center before his first marked words at 57.757": the checker treats each answer clip as a fresh start, but this segment has the senator's follow-up between two answer clips, so the needle correctly keeps Chamberlain's first reading. Item 25: LoSapio's live duck chip shows 0.4 s at 11.77 s before the senator's interjection clip hides it; it returns with his next line. Both come from cutting the senator's interjections into their own clips so no caption sits under the wrong name line.

**Left out, for a human listen:** after LoSapio's cut, Blumenthal: "You're ducking the question?" LoSapio: "No, I'm not." After Kirk's cut, a voice that is probably Kirk adds "Joe Biden was the President for--" (an echo of Chamberlain); it does not change his answer.

**Not done:** no upload (Max's word needed; the 6 PM PT task would make an unlisted upload public). No RULINGS.md. Not merged anywhere; branch `claude/producer-popular-vote-20261210`.

## v4: five faces (2026-12-10, after Max's review)

Max on v3: Kirk's ending felt unanswered (the cut landed 0.2 s after his answer); the played-down/up gauges did not suit a duck intro; he likes five and asked about countdowns. He picked "Five faces, no numbers" on a card. Kirk is out because his "I liked what he said" refers to Priebe and would read as backing Chamberlain once reordered; two nominees from panel 2 of the same hearing are in:

| # | Nominee | Source seconds | Call |
|---|---|---|---|
| 4 | Maria D'Avanzo (GSA inspector general) | 4155.10-4168.34 + 4187.20-4201.62 (one internal cut, 18.9 s of repeated questions and "I don't know what the numbers were" left out, disclosed in the description) | Played it down, 4 of 4 claims; D1: no duck ("I don't know" about a matter outside her office counts as an answer under D1) |
| 5 | Robert Steinau (NASA inspector general) | 4211.20-4227.00 | Answered, 2 of 2 straight |

- Scoring: three runs + D1 per new segment through the queue shim. The subagent that answered the 44 calls reports it settled one reading per line and applied it to all three runs (small variations only), so the three runs are not independent for seg5/seg6.
- New: intro/intro-faces.html (five faces with question marks, 5.6 s), end/endscreen-faces.html (five stamped faces, "Three didn't say it. Two said Biden won."), scripts/shorts/template-meter66f.html (v66 + spec.faces scoreboard on each slate; no number box when num is empty), tools/post5.py (template, faces, numbers off on the compiled spec).
- Full check (out-v4/full-check-v4.md): 3 FAIL, the same checker limits as v3 (item 9 multi-turn needle, item 20 body before the limiter: final -2.3 dBTP, item 25 LoSapio chip). With --package: item 30 wants the body file named (the package names the final, by design).
- Audit v4 (audit-v4.md): pass; fixed after it: the senator caption trimmed to "...the most votes. Absolutely correct." (the words before it could not be confirmed), Steinau's left-out "Joe Biden was president, elected president." disclosed in the description, end line and title say "Biden won".
- Upload: GT1HrEnoluk, unlisted, thumbnail set. publish_due.py --ids GT1HrEnoluk returned HTTP 403 insufficient scopes (token has youtube.upload + readonly), so the video is still unlisted.
