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
