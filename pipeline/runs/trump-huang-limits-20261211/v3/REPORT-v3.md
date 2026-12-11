# trump-huang-limits-20261211 v3: on-beat intro + spotlight end screen (rebuild, 2026-12-11)

Not uploaded. Built in thread "Fix old intro on today's Short" after Max saw the 03:13 run used the old opening card and old report card.

- Body: render23 + template-meter66 on spec-v2.json (unchanged from v2), clip re-pulled from NBC's player exactly as spec.voice.cut_note says; cut at the close (35.05 s).
- Intro: pipeline/cards/intro-pivot.html (take B, hits on the Straight bed's 91 BPM grid), 4.8 s: "Asked Trump about / limits on Huang", "He talked about / chips", "Watch the turn." Bed starts at file 0.
- End: focus_end.py pivot (lead "What got smaller", also "Ducked the question", calm 1.8 pairing), Downplaying variant grid t0 -0.004 h 0.3335, hold +1.334 s. 14.7 s.
- Two cuts: final-narrated.mp4 (one line per spotlight beat + sign-off; 53 billed ElevenLabs characters, sign-off reused from vo-v1/06) and final-music.mp4 (no narration).
- Mix: mix_spotlight.py. Narrated -14.0 LUFS, -2.3 dBTP; music-only -14.2 LUFS, -2.2 dBTP. end_tail.py (narrated): PASS, tail 1.753 s, -33.5 dBFS.
- Close 39.867; narration starts 40.167 45.867 49.967; file 54.567 s.
- Not run on v3: check_short full, independent audit (the body and readings are v2's, which passed audit v2 11/11).
