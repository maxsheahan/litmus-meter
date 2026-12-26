# Deep Dive videos 2026-12-26: A warship off Cuba. What is Trump doing?

Scheduled task, LITMUS_SCHEDULED_HELD=1. No site entry. On YouTube unlisted and held. Max posted the full cut to TikTok himself.

## Page
- Built from litmus-private 8d93f59 and the snapshot in claude/daily-build-2026-12-26. page.html is the page both scripts were checked against; page.sha256 is the data file.
- check-deepdive-cards ok; deepDiveSkill.gate 51/51. 19 reports, 12 outlets, heat 1.0 to 4.2, 5 of 19 played something down.
- Missing outlets the page names: The New York Times, The Guardian, NBC News, BBC News, National Public Radio, CNN, Politico, Newsmax, Al Jazeera.

## Full video (89.5 s)
- Opens on Ernesto Soberon Guzman to CBS News. Every run.py step passed. Graded by the run itself, from stills, transcript and timeline. Nobody listened to it.
- Scott Sanfilippo's photo is the headshot on his public About page (cruises.scottsanfilippo.com/about); no license is stated. Max has a decision card. His ship video and photos are NOT used: his post says they need his permission. The ship on screen is US Navy footage from April 2025, labelled so.
- Update 9:11 AM PT: Max posted the full cut himself with no changes, after being told why it was held, so the card was withdrawn and the file went to YouTube unlisted and held: https://youtube.com/shorts/uFSZrqdJJ3I (thumbnail set after processing).
- ALERT: cross-post keys missing for facebook and x. uFSZrqdJJ3I is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.

## 30-second cut (29.9 s), cut30/
- dd30_gate PASS on paper and --rendered. Opens with Donald Trump, Dec. 24 (Fox News). Not on YouTube.
- "We don't want them to have weapons" was dropped as the opener: the last word is swallowed on the tape and the gate could not hear it.
- After Trump's last word the sound is room tone from a pause in the same shot, because the next voice starts 0.1 s later.
- av_sync PASS on both source segments, measured on uncropped cuts at the same start times. On the cropped cold open the tool's picture match reported FAIL (first opener); it compares against the uncropped source.
- run.py now writes work/timeline.json; dd30_gate asks for work/plan.json. plan.json here is a copy of timeline.json, as on 12-25.
