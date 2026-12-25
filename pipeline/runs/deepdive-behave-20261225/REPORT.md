# Deep Dive videos 2026-12-25: Did Trump threaten Cuba, or Iran?

Scheduled task, LITMUS_SCHEDULED_HELD=1. Nothing public, nothing uploaded, no site entry, no cross-post.

## Page
- Built from litmus-private 787628c plus PR 332 ("behave" line corrected to Iran). page.html is the page both scripts were checked against; page.sha256 is the data file.
- check-deepdive-cards ok; deepDiveSkill.gate 45/45. 26 reports, 14 outlets, heat 1.0 to 4.4, 5 of 26 played something down.
- Missing outlets the page names: New York Times, The Guardian, National Review, NPR, CNN, Politico, Reuters, ABC News, BBC News, PBS NewsHour, Newsmax, Al Jazeera.

## 30-second cut (29.4 s), cut30/
- dd30_gate PASS on paper and --rendered. Opens with Donald Trump. Not on YouTube.
- Footage: Fox News video of Trump, Dec. 24, 127.78-130.78 s (cold open) and 124.15-127.90 s (the tape). av_sync PASS on both.
- The cold open picture is cropped to Trump. After his last word the sound is room tone from a pause in the same shot, because the next word starts 0.02 s later.
- Graded by the thread that built it, from stills, a transcript and the timeline. Nobody listened to it.

## Full video: NOT RENDERED
- production.json is written. check_production --page fails on one row: "Lino Ruiz is named on screen with no face photo". He is in the page's who-lines, which the facts screen must show in full. No free or official photo of him was found (NBC, Yahoo, News4Jax, TribLive, Local10, Chron, Commons).
- The check was not changed or skipped. Max has a decision card: name only for today, or 30-second cut only.
- Not yet tested: length, voice, plan and render steps. Clips are in /mnt/project-files/deep-dive-2026-12-25/footage/.
