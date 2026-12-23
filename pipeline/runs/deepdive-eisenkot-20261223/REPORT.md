# Deep Dive videos 2026-12-23: Is US aid to Israel over?

Scheduled task, LITMUS_SCHEDULED_HELD=1 (built before Max approved the page). Nothing public, no site entry, no cross-post.

## Page
- litmus-private main f160778 (PR 306), data/2026-12-23.json sha256 in page.sha256, unchanged at upload. Standalone page built from the snapshot in claude/daily-build-2026-12-23.
- check-deepdive-cards ok; deepDiveSkill.gate 43/43. 43 reports, 27 outlets, heat 1.0 to 4.4, 24 of 43 played something down (page's counts, never recounted).
- Missing outlets the page names: The New York Times, The Washington Post, The Wall Street Journal, The Guardian, The Times of Israel, National Public Radio, CNN, United Press International, Reuters, Politico, NBC News.

## Full video (89.7 s, 3.1 s cold open)
- Cold open: Trump, Dec. 22, "they don't expect to get that money anymore." White House post of the Fox News feed (x.com/RapidResponse47/status/2135522409818263711), 11.36-14.46 s, av_sync PASS, cropped to leave out the chyron.
- run.py steps 1-9 pass. open-xfade.sh then blends the room tone into the theme (sound only, -14.9 LUFS).
- "5 of 43" carry Eisenkot's answer; the anchor says many ran before he gave it, because he answered after most reports were out.
- thumb_open not run: Max 12-20, "we don't need the thumbnail" before a cold open.
- TikTok cover is the split layout: the number layout refuses "24 of 43" as too wide (two two-digit numbers never fit).
- Grade by plugins/litmus/skills/headlines-video/rubric.md (its top grade is A, 49+ of 54, no zero): **A, 51/54**. All rows 2 except:
  12 Motion 1 (one 2.93 s still hold, target 2.4, limit 3.0); 19 Humor 1 (serious story, the punch is "ask Netanyahu"); 22 Facts card 1 (the second panel carries the page's five facts word for word, so its type is small).

## 30-second cut (29.5 s), cut30/
- dd30_gate on paper PASS, --rendered PASS (against the rendered page text, because the data file does not print counts). Grade **A+** (11 of 11 rows).
- cut30/work/plan.json is a copy of run.py's timeline.json (the gate looks for plan.json).

## Upload
- status: uploaded UNLISTED, held (litmus-hold). Video gBBVGU3hx3c, https://youtube.com/shorts/gBBVGU3hx3c, 1:30, thumbnail set after processing. Read back from the YouTube API: unlisted, processed.
- The 30-second cut is not on YouTube. Files: /mnt/project-files/deep-dive-2026-12-23/.
- ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). gBBVGU3hx3c is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.
