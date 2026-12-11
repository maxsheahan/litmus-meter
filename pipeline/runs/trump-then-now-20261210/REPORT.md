# trump-then-now-20261210 (thread "Build Short on Trump juvenile sentences", 2026-12-10)

Format: then-vs-now (Max picked it on the decision card, 21:13Z). Kind C, no narration (producer-compilation.md), no ElevenLabs spend. NOT uploaded.

Segments
- seg1: Trump, State of the Union, Feb. 4, 2020. PBS NewsHour's own player (pbs.org/video/2020-state-of-the-union-special-nhlpkd, partner player 3037988229), video 1233.9-1261.0. 3 claims, 3 played up, heat 2.4 Grounded.
- seg2: Trump, FBI National Academy graduation, Dec. 10, 2026. Fox News's own player (foxnews.com/video/6409519565112), video 74.9-99.0. 7 claims, 5 played up, 2 straight, heat 3.6 Running Hot.
- Scoring: local meter (claude -p, opus) on Max's Mac via Remote Control, 3 dial + 3 readings runs, combine3, verdict3, duck read (0 ducks). Commit dca7d0c. The cloud box's claude CLI is not signed in.
- YouTube and C-SPAN refused this box (bot check). The 2018 First Step Act remarks exist only on YouTube here, so the 2020 SOTU line was used.

Gates (v2 = out-v2/)
| Gate | Result |
|---|---|
| add_marks.py | seg1 17%, seg2 24%, exit 0 |
| compile_spec.py | exit 0 |
| check_short --stills | STILLS PASS (v1 FAIL item 9, fixed with a pick on quantico-c1) |
| mix-compilation.sh | end_card_music PASS, -35.3 dBFS |
| Loudness | -14.1 LUFS, -1.5 dBTP |
| social_text.py | exit 0 |
| Audit v1 (audit-v1.md) | FAIL: intro needle on DOWN for 2020; no context that the 2026 boy is charged in a fatal beating; slate label. All three fixed in v2. Not fixed: the live "Played up" badge stays under the straight line "I don't care if he's 12..." (template v66/v67 live-badge design, a run may not edit the template). |
| check_short full | run on out-v2/body-for-check.mp4 (final minus the 5.4 s intro, since the checker models a 2.5 s card); see out-v2/full-check |

Intro: intro/intro-tn-v2.html (from shorts-intro/intro-thennow-v1.html), 5.4 s, rendered with warsh v3 rec_intro.mjs. End: the template's end card (the new end-screen concept is built for one speaker answering a question, so it was not used for a two-segment then-vs-now).

## v3 to v6 (2026-12-10 23:05Z to 00:30Z)
- v3: segment numbers removed (Max: "We don't need to number the Trump then and now"). compile_spec.py now defaults then-vs-now to `numbering: none` (test added). Re-render audit v3: all v1 FAILs fixed; flagged the header as presuming guilt.
- v4: header "Who deserves a second chance?". Full check v4: FAIL 4 (underlines up to 1.2 s early: whisper -ml 1 word times were off; true peak -1.6 vs -2.0; a 1-frame slip from trimming the intro off the check copy).
- v5: seven underlines retimed to measured onsets (check_short + 10 ms RMS bursts), "sick, sick" -> "sick kid", limiter pass. Check copy = the body mixed alone (no trim). Full check v5: INCOMPLETE, 0 FAIL, 9 NOT-MEASURED (no stems/package passed; three underlines "not heard near"), the class earlier runs shipped with. Re-render audit v5: FAIL, "bad guy" underline timed on the second occurrence (the check had matched the second one).
- v6: "bad guy" timed to the first occurrence (RMS: "a bad" 11.99-12.23, "guy," 12.29-12.69 clip; the second "bad" starts 12.82). Stills PASS; whisper on the window hears "Bad guy."; -14.2 LUFS, -2.2 dBTP. Full check not re-run on v6 (one underline time moved; 25 min on this box).
- Accepted, not fixed: the live "Played up" badge sits under the straight line "I don't care if he's 12..." (template v66/v67 live-badge design).
- Uploaded UNLISTED on Max's "Upload and post public when ready for all" (23:05Z): 5dFjyaamd-I, read back unlisted with litmus-auto. The token cannot set public (403 scopes, per the popular-vote thread); Max makes it public in Studio, or publish_due.py at 6 PM PT if its token can.
