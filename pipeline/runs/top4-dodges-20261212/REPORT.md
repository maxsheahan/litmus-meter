# Top 4 dodges countdown (kind C, countdown), 2026-12-11 PT

Built in a project thread for Max's phone-upload test (Shorts since 12-10 get 1-8 views; test: does a hand upload from the YouTube app get served). NOT uploaded by Claude.

- Format: countdown, 4 segments, weakest first. Intro: intro-countdown.html on the beat (4.4 s). No narration, no segment numbers outside the countdown, music only (Straight bed bd9a4700 from file 0).
- Segments (re-cut fresh from each publisher's own player in this box, cloud only):
  4. Trump on limits of his support for Huang. NBC News, Meet the Press NOW (Dec 10). Window 0.50-23.86. Ducked (6 claims: 3 down, 4 ducked).
  3. Rubio on China having the chips. NBC News, Meet the Press NOW (Dec 9). Window 0.83-30.55. Played it down (3 of 3).
  2. Warsh on Trump's email to governors. Federal Reserve FOMC press conference (Dec 9). Window 41.80-54.90 (a different part of the answer from the Dec 10 Warsh Short). Ducked (4 of 4 down, 4 ducked).
  1. Lt. Gen. Frank, Wicker's fourth ask. Senate Armed Services (Dec 10). Window 0.56-28.60. Ducked (3 claims: 2 down, 3 ducked).
- Scoring: reused, not re-run. Each segment's calls come from that run's own three-run scoring and duck reading (branches claude/producer-trump-huang-limits-20261211 spec-v2, rubio-chips-20261210 spec-v2, warsh-email-v3-20261210 spec-v3, frank-colonel-20261211 spec-v2). Clips re-cut with the cut notes' commands; alignment checked with whisper word times (Trump exact, Warsh "I have" onset 42.24 = spec 42.24).
- Template: all four set to template-meter66.html (Warsh was built on 67, Rubio on 65); compile_spec refuses mixed templates.
- Gates: compile_spec exit 0 (tape 106.2 s); intro_render exit 0, stills looked at; render23 exit 0; mix-compilation end_card_music PASS (-35.8 dBFS); final -14.1 LUFS, true peak -1.5 dBTP; 1080x1920, 114.7 s, 24 MB.
- NOT run (speed, Max waiting): check_short.py stills and full check, the independent audit subagent. Contact sheet out/contact.jpg looked at by eye.
- Balance: Republican administration officials and an Army general; askers NBC, AP, Sen. Wicker (R). One-sided by party of the speakers.
- Thumbnail: thumb.jpg, lineup layout (thumb_card.mjs from PR #25 branch), gate passed.
