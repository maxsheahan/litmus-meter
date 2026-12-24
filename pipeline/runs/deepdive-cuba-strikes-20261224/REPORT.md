# Deep Dive videos 2026-12-24: Will Trump strike Cuba?

Scheduled task, LITMUS_SCHEDULED_HELD=1 (built before Max approved the page). Nothing public, no site entry, no cross-post.

## Page
- Built from litmus-private main 61c0076 (PR 325). PR 327 (c109745) then changed two texts on the page: one fact label and one Daily Beast card line. Neither is in the videos. Both production files pass check_production against the page with those two texts; sha256 of the current data file is in page.sha256.
- check-deepdive-cards ok; deepDiveSkill.gate 44/44. 29 reports, 17 outlets, heat 1.0 to 4.4, 3 of 29 played something down (page's counts, never recounted).
- Missing outlets the page names: The Guardian, The Washington Post, Newsmax, The Washington Times, Mediaite, United Press International, National Review, Associated Press, National Public Radio, CNN, Politico, Reuters.

## Footage
- Trump, Dec. 12, Miami: White House post of the LiveNOW from Fox feed, x.com/RapidResponse47/status/2131940825731129774, 5.12-9.72 s (av_sync PASS on the uncropped cut). Cold open of both videos.
- Rubio, Dec. 15, G20: White House post, x.com/RapidResponse47/status/2132972412845138317, 128.69-132.81 s (av_sync PASS).
- Trump and Rubio, Dec. 18: White House pool picture, x.com/MikeCarterTV/status/2134069284519498075 (Newsmax reporter's post).
- CBS News pages: Defense Department helicopter and troop footage, Havana, the Guantanamo base.
- Jerry Moran and Jack Reed: official congressional portraits (senators.jpg).
- open-xfade.sh blends the cold open's room tone into the theme (sound only).
- thumb_open not run: Max 12-20, "we don't need the thumbnail" before a cold open.

## 30-second cut (29.7 s), cut30/
- dd30_gate PASS on paper and --rendered. Opens with Donald Trump. Not on YouTube.

## Full video (89.2 s, 4.6 s cold open)
- run.py steps 1-9 pass; checks.json has no fails (longest freeze 2.4 s, longest sparse 0.43 s, no blank frames); -14.6 LUFS, peak -2.5 dBFS.
- Grade A+ 60/60 by grade.py on this exact file, scored by the thread that built it from stills every 3 s, a transcript and the timeline (nobody listened to it). Rows closest to a 1: 3 Setup (the "you'd also know" half comes 20 s after the "you'd think" half, because the answer is held) and 30 Alive (the facts run 24 s).
- An earlier cut was fixed before grading: the omitted fact had no highlight on its spoken word, and Jack Reed was named with no face.

## Upload
- status: uploaded UNLISTED, held (litmus-hold). Video l8PJtJMDF7U, https://youtube.com/shorts/l8PJtJMDF7U, thumbnail set after processing.
- Read back from the YouTube API: unlisted, processed, 1:30, tags litmus-auto and litmus-hold.
- The 30-second cut is not on YouTube. Files: /mnt/project-files/deep-dive-2026-12-24/ (full) and tiktok-30s/ (cut).
- Videos page: https://claude.ai/artifact/8gXCQshQFwxDHFvBqx6zrk
- ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). l8PJtJMDF7U is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.
