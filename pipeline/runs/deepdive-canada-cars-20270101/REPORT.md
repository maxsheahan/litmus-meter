# Deep Dive videos, 2027-01-01: Trump's Canada car tariff, a cut or a raise?

- Full video: `final.mp4`, 88.3 s, A+ 60/60 (`grade.json`, self-scored from stills, transcripts and measured checks, not by ear).
- 30-second cut: `cut30/cut-1080.mp4`, 29.4 s, opened by Mark Carney on Dec. 15, "Look, we're not going to sign a bad deal.", dd30_gate PASS on paper and rendered. Never uploaded. That quote is not on the page, so the full video does not use it.
- Page sha256 checked against litmus-private main right before the upload: unchanged.

What went wrong and was fixed
- A cue word matches by prefix: "threat" landed on "threatened". Cue on a word that starts nothing else in the line, or use `word#1`.
- Found only by looking at the frames, every check had passed: CBC's file opens on a split screen with another man until 9.4 s, and a clip whose beat outlasts its own shot ran on into the next one under the wrong name. Look at the first, middle and last frame of each folder in `work/assets/footage`.
- A factory worker's face was clear in one plant shot (a private person is an alarm bell). Swapped for Trump, file video.
- Two renders of one work folder at once broke each other. Stop the first before starting the second.
- The echo on the end card must come in with the payoff when it is long: earlier, the caption covers it; shorter, the card is too sparse.
- Cover: number, quote and four splits were refused by the 14-day variety gate. Used: split, "Tariff going up?" (`cover-used.json`), house (cut).
- The page builds its counts itself; the production check reads the rendered page, so nothing needs filling. Filling {{PLAYED_DOWN}} breaks the page.
- whisper skipped Trump's line on the whole 30-second file and the opener on the full one; both are heard when that piece is transcribed alone.

Published
- YouTube: lmckuUWl0KM, https://youtube.com/shorts/lmckuUWl0KM, public, uploaded once, about 5:28 AM Pacific, no alarm bells. Title and thumbnail read back from YouTube.
- Videos page: https://claude.ai/artifact/KQPRC5G3Z4MyKmRt6R21NM
- X: not posted. ALERT: x keys missing; 1 public video(s) waiting: lmckuUWl0KM (litmus-private needs the secrets X_CLIENT_ID, X_CLIENT_SECRET, X_REFRESH_TOKEN)
- Facebook: ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token). lmckuUWl0KM is recorded and will NOT reach Facebook until Max adds it; TikTok is by hand.
- Site entry: litmus-private PR 375, live about 9:10 AM Pacific, read back on the front page (today's story) and Watch, phone and desktop.
