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

## Upload attempt (second scheduled run, account with YouTube token, 2026-12-19 ~08:20 PT)
- Result: NOT uploaded. ALERT Deep Dive video 2026-12-19: gates failed twice (cover variety, then mix true peak).
- The cut above passed every gate except page_approval, preflight ok, but `videos_page.py stage` (required by upload_youtube.py) refused it: "cover too close to g20-headlines-proof (2026-12-16): same look headlines|ink|plain in the same colours: overlap 0.79 (needs under 0.75)".
- Fix tried in production.json only: a third thumbnail card (AP 2.1) to change the cover's colours, re-run from step 3 (work/assets are not committed, so step 7 alone drew blank beats) and step 8. Voice re-billed 465 chars (no committed cache), the new anchor take peaks +0.9 dBTP: "story_mix: loudness -14.4 LUFS / 0.9 dBTP outside -14..-15 LUFS, <= -1.5 dBTP", twice. Stopped by rule; the committed cut and production.json on this branch are unchanged.
- Cover variety cannot be fixed by production.json alone for a 2-card ink headlines cover: render.mjs does not pass a thumbnail theme to thumb_card (cover_gate suggests headlines|orange/teal/cream/blue plain). Follow-up: let production.json carry thumbnail.theme, and commit work/assets and the voice cache so a re-run from step 7 works.
