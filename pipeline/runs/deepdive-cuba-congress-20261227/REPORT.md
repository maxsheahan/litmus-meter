# Deep Dive videos 2026-12-27: Has Trump made the case for a Cuba strike?

Scheduled task, LITMUS_SCHEDULED_HELD=1. No site entry, no cross-post. Held for Max's OK.

## Page
- page.html is the page both scripts were checked against; page.sha256 is the data file on litmus-private main, read again right before upload and unchanged.
- check-deepdive-cards ok; deepDiveSkill.gate 52/52. 39 reports, 25 outlets, heat 1.0 to 4.4, 10 of 39 played something down.
- Missing outlets the page names: The New York Times, The Wall Street Journal, The Guardian, ABC News, National Public Radio, CNN, Politico, CNBC.

## Full video (89.9 s)
- Opens on Mike Waltz (US Mission to the UN on X, Dec. 26). Every run.py step passed on the final build. Graded by the run itself, from stills, transcript and timeline. Nobody listened to it.
- Rebuilt before grading: a thin screen in the closing beat (checks.py), a sign-off that sat still 2.9 s, and three clips moved so each shows what the voice is saying.
- voice.py put the caption times of the last three facts sentences up to 2.5 s ahead of the voice: it matches phrases to the pauses in the take, and the anchor paused inside a sentence. Found by comparing a word-timed transcript with the captions. Corrected by hand in work/vo/voice.json (facts), then re-rendered from step 5. No gate catches this today.
- The first TikTok cover (Trump and Diaz-Canel, split) was refused at staging as too close to the 12-23 cover. Replaced with Waltz from the opening clip. The video file did not change.
- The ship on screen is US Navy footage of USS Hershel "Woody" Williams from April 2025, labelled so. The helicopter is file video from DVIDS, via NBC News, labelled so.
- Trump's Christmas Eve words are NBC News's quote as the page carries it, read by the anchor and shown as a card; his voice is not in the video.

## 30-second cut (28.8 s), cut30/
- dd30_gate PASS on paper and --rendered. Opens with Ruben Gallego, "Please do not go to war in Cuba." Not on YouTube.
- The first --rendered run failed on three level jumps (3.05, 7.68, 17.59 s). Fixed by laying 0.4 s of quiet room tone, from a pause in Gallego's own video, across those three joins. The theme and the voices were not touched. Tone levels: -39, -36.5 and -31 dB. work/pad.wav is that layer.
- In 'Making weapons? Trump: we don't know' the captions run up to about 0.7 s ahead of the voice, from the same cause. Left as is.
- plan.json in cut30/work is a copy of timeline.json, as on 12-25 and 12-26.
- av_sync PASS on every source segment, measured on uncropped cuts at the same start times. On the cropped Waltz opener the tool's picture match reported FAIL; an uncropped cut at 111.6 s gives sound 111.60, picture 111.60, PASS.

## Notes for the next run
- The shared folder adds a content-credentials stamp to every jpg and mp4 written there, so `videos_page.py verify` on that folder says the cover changed. The pictures are identical. Build and verify on local disk, then copy.

## Upload
- Full video, unlisted and held: https://youtube.com/shorts/YUvU-vsDrfc (5:30 AM PT, thumbnail set after processing). grade.py: A+ (60/60) on that exact file.
- ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). YUvU-vsDrfc is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.
- Videos page: https://claude.ai/artifact/DrmSjWnGQ6dWv3ZBoWhYBt (playback there not tested from the cloud).
