# Deep Dive video 2026-12-19: Blanche vowed to fight it. He got sued.

status: built, not uploaded (this account has no YouTube client secret; Max uploads by hand). Scheduled task "LITMUS Deep Dive video (6:30 AM PT)", account B.

- Page: litmus-private main aad84f7 (PR 271), data/2026-12-19.json sha256 866d7ced... (re-read before hand-off: unchanged). Daily build daily-builds/2026-12-19.tgz.
- Alignment gates: check-deepdive-cards ok; deepDiveSkill.gate 38/38.
- check_production against the page: PASS except one line, "the Deep Dive has no recorded approval from Max". The scheduled task builds without it (Max 2026-12-18 automation, deep-dive-video.md); nothing was uploaded, so Max's upload is the approval. run.py was started at --from 3 after step 1 passed and step 2's only failure was that line. Follow-up: page_approval should exempt the scheduled build (it only blocks hand-built threads).
- Missing outlets the page names: NPR, New York Times, Wall Street Journal, Fox News, Daily Caller, The Federalist, The Blaze, Free Beacon, Daily Signal.
- Length 89.1 s (4.5 s cold open: Blanche still with his "nobody's sued us yet" quote; no public clip of his remarks on house.gov/senate.gov/whitehouse.gov/DVIDS).
- Gates: plan, render (safe box), checks (blank, sparse, frozen 2.63 s warning, -14.4 LUFS), polish, cold open, thumb_open, punch_text, social_text, upload_youtube --preflight: all ok.
- Rubric (judgment rows): 51/54, A. Below 2: row 3 setup (no explicit "read the others and you'd know"), row 4 turn (defendant fact shown but not highlighted on the word), row 12 motion (2.63 s still on the payoff, target 2.4).
- Hot cards: all three hot reports on the page lean left (TNR 4.4/3.5, MS NOW 4.2); the video shows one hot card (TNR 3.5), so the balance gate does not apply.
- Files for Max: /mnt/project-files/deep-dive-2026-12-19/ (index.html player, cut-1080.mp4, cut-720.mp4, thumb.jpg, TikTok cover, caption.txt).

## v2 (Max 12-19 8:41 AM PT: "I don't know if he vowed not to get sued. They vowed to fight it." / "we kind of fucked up the deep dive")
- The page's spine was fixed first (litmus-private PR 273, merged 8:50 AM PT). New title: "Blanche said nobody had sued yet. That afternoon, Epstein survivors sued." The question count is 15 of 35, the reports that carry both the vow and the suits.
- The video was rebuilt on that spine. Hook: "Blanche: nobody sued us yet. Then they did." Count beat: 25 / 20 / 15 of 35. Payoff: "Nobody had sued yet. Then they did." Echo: "By Friday it was not." (CBS News, on the page)
- The cold open is now real footage: the House floor announcement of the 415-5 override (house.gov, 8.2 s), replacing the still of Blanche.
- 95.5 s total: an 8.2 s cold open plus an 87.3 s body. All gates pass, plus preflight. v1 files are kept in project files deep-dive-2026-12-19/v1.
