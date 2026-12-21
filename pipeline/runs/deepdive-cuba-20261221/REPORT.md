# Deep Dive video 2026-12-21: Trump and Cuba: war, or a deal?

status: built, held, not uploaded (account B has no YouTube client secret; Max uploads by hand). Scheduled task "LITMUS Deep Dive video (6:30 AM PT)", LITMUS_SCHEDULED_HELD=1.

- Page: litmus-private PR 298 head c4ff257 (cards page, Max's pick from PR 297). NOT yet on main: every GitHub Actions job fails on billing since ~12:08 AM PT, so the PR cannot merge. Built early from the PR head; data/2026-12-21.json sha256 in page.sha256. Re-check the sha once PR 298 merges; rebuild only if it changed.
- Daily build: /mnt/project-files/paper-2026-12-21/2026-12-21.tgz (5:36 AM PT, same commit). No claude/daily-build-2026-12-21 branch yet.
- Alignment gates on PR 298: check-deepdive-cards ok; deepDiveSkill.gate 41/41.
- Missing outlets the page names: The New York Times, NPR, CNN, Reuters, Associated Press (Yahoo copy only), Politico, The Miami Herald, BBC.
- No plan file (pipeline/plans/2026-12-21.md absent). Angle from the pick file: war or a deal; count = reports that mention the release (page: 3 of 30).
- All-calm rule: not all calm (29 scored, 1.0 to 3.5; Truthout, Common Dreams, ZeroHedge 3.5). Played down 4 of 30 (page).
- Cold open: still + quote (Trump portrait, "there are some that are going to topple." as quoted by ABC News). No public-domain footage of the Dec. 18 Mar-a-Lago remarks found on the allowed hosts; not searched further.
- Length 89.5 s incl. 3.5 s cold open. run.py steps 1-9 all pass (check file, page check, capture, voice, plan/rubric lint, render safe box, checks -14.7 LUFS, polish, cold open), punch_text ok, social_text ok, videos_page staged, upload_youtube --preflight ok. thumb_open not run (Max 12-20: no thumbnail flash before the cold open).
- Rubric judgment rows: 52/54, A. Row 4 (turn) 1: the pardon quote is on screen from the beat start, no highlight on the spoken word. Row 19 (punch) 1: serious story, no laugh line.
- Portraits: Trump (White House), Rubio (bioguide), Waltz (Commons PD), Diaz-Canel (Ricardo Stuckert, CC BY-SA 4.0, Commons), Pope Leo XIV (Edgar Beltrán, The Pillar, CC BY-SA 4.0, Commons; PNG converted to JPEG by hand because portraits.py refuses non-JPEG).
- Voice: "Diaz-Canel" sent as "Díaz-Canel" (say map). Not checked by ear.
- Quotes on screen: justFacts lines (ABC News, The Guardian, New York Post, CBS News, Wall Street Journal, Al Jazeera, Newsweek via Yahoo); "So is this war, or a deal?" (page question); "Cuba pardoned 709 prisoners, and Pope Leo welcomed it Dec. 20. Newsweek says the U.S. and the Vatican brokered the process" (page fact line); "we are ready for a dialogue with the U.S. government" (Cuba's UN ambassador, Fox News Sunday, as quoted by Breitbart, on the page). Cards: ZeroHedge 3.5, Truthout 3.5, The Hill 1.0, headlines verbatim.
- Files for Max: /mnt/project-files/deep-dive-2026-12-21/ (index.html player with download buttons, cut-1080.mp4, cut-720.mp4, thumb.jpg, thumb-tiktok-cover.jpg, caption.txt).
