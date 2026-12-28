# Deep Dive videos 2026-12-28: Has Trump shown Cuba had weapons?

Scheduled task, LITMUS_SCHEDULED_HELD=1. No site entry, no cross-post. Held for Max's OK.

## Page
- page.html is the page both scripts were checked against; page.sha256 is the data file on litmus-private main, read again right before upload and unchanged.
- check-deepdive-cards ok; deepDiveSkill.gate 53/53. 45 reports, 20 outlets, heat 1.0 to 4.6, 24 of 45 played something down, 2 of 45 quote "We don't know".
- The page landed at 5:03 AM PT.

## Full video (86.8 s)
- Opens on Trump, March 16: "Whether I free it, take it, I think I can do anything I want with it." Every run.py step passed on the final build. grade.py A+ (60/60) on that exact file, scored by the run itself from stills, transcript and timeline. Nobody listened to it.
- Changed after the first full render: the photos Trump posted were cropped so tight the drones were off screen (rebuilt as whole photos); the chip under "2 of 45" read "quote that line" right after a different line (now "We don't know"); a March podium shot under "So what has Trump shown?" scored 1 on rubric row 28 and was replaced with Dec. 24 video.
- The F-35 video is US Marine Corps footage from Puerto Rico, April 2026, labelled with that date. It is not the strike.
- "We don't know if they are making weapons" is the page's quote, read by the anchor and shown as a card. Trump's own voice says a different Dec. 24 line in the video.
- whisper dropped whole stretches when it heard the file in one pass; final-transcript.txt is from five shorter pieces, which cover every line.

## 30-second cut (29.8 s), cut30/
- dd30_gate PASS on paper and --rendered. Opens with Trump, March 27: "And Cuba's next, by the way, but pretend I didn't say that." Not on YouTube.
- First opener ("Thank you very much. Cuba's next.") was dropped: whisper wrote "Cuba is next", so the gate could not hear the line.
- The opener joins two cameras: ABC News (Australia) wide shot for the first 1.4 s, then Fox News close-up, with ABC's sound throughout. An earlier version used Fox's picture from the start. Fox's clip fades between two moments there, so the picture did not match the words for about a second. Found by looking at the opener at 10 frames a second; av_sync cannot see it on a joined file. Where Fox's picture is used now, its own sound matches ABC's within 0.5 ms (correlation 0.79 to 0.91).
- av_sync on the 2.0 s Dec. 24 clip returns FAIL because the tool starts its probe 2.0 s into the clip and finds nothing. Longer cuts from the same start (2.6 s, 3.2 s) PASS. Noted in plan.json.

## Covers
- The number and quote layouts were refused by the 14-day variety gate (too close to 12-24, 12-26, 12-27). Shipped: house (full) and split (cut).
- The split layout let two long full names print over each other and still passed; last names used instead.
- pipeline/ledger/videos.json here also carries the 12-24 to 12-27 entries from those days' branches, added so the variety gate could compare against them.

## Upload
- Full video, unlisted and held: https://youtube.com/shorts/mCum68-sWXM (5:42 AM PT, thumbnail set after processing).
- ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). mCum68-sWXM is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.
- Videos page: https://claude.ai/artifact/N3QgY9doxvUgWHPUcNek7X (playback and downloads there not tested from the cloud).
