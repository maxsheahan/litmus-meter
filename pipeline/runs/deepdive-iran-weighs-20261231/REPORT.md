# Deep Dive videos, 2026-12-31: Trump weighs new strikes on Iran

- Full video: `final.mp4`, 89.9 s, A+ 60/60 (`grade.json`, self-scored from stills, transcripts and measured checks, not by ear).
- 30-second cut: `cut30/cut-1080.mp4`, 29.2 s, opened by Donald Trump on Dec. 28, "And Iran is in its final period.", dd30_gate PASS on paper and rendered.
- Page sha256 checked against litmus-private main right before the upload: unchanged.

What went wrong and was fixed
- The page fills "0 of 13" with JavaScript inside a folded section, so check_production could not see it. `fill_counts.py` writes the number the rendered page shows into the copy the checker reads. The voice says "not one of the reports we read" instead of the count.
- Facts screens need words/4 + 0.7 s each and one picture may hold 7.5 s: full-screen clips split the longer ones.
- "There's no immediate plan." cut alone is heard by whisper as "player", so the bite keeps the next sentence too.
- NBC's clip flashes white right after "immediate." The 30-second cut showed it for 0.6 s; found by looking at the frames, fixed by holding the last clean frame (`cut30/noplan-clean.mp4`) and rendering again.
- 30-second cut: two abrupt sound stops. `cut30/pad.py` puts back each recording's own next 0.3 s, which passed.
- Covers: the first two were refused by the 14-day variety gate at staging. `cover_gate.py check --stamp` had said ok because staging also reads the look of thumb.jpg beside the cover. Used: house with a wider photo (full), quote on ink (cut).
- Two `videos_page.py stage` commands at once lost one ledger entry. Stage one at a time.

Published
- YouTube: MNDLkvvl5ak, https://youtube.com/shorts/MNDLkvvl5ak, public, uploaded once, 5:28 AM Pacific, no alarm bells. Title and thumbnail read back from YouTube.
- Videos page: https://claude.ai/artifact/7nN151omfmuFSvQCvJ93vv
- X: not posted. X is not set up: litmus-private needs the secrets X_CLIENT_ID, X_CLIENT_SECRET, X_REFRESH_TOKEN
- Facebook: ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token). MNDLkvvl5ak is recorded and will NOT reach Facebook until Max adds it; TikTok is by hand.
- Site entry: litmus-private PR 370, live about 9:09 AM Pacific, read back on the story page, Today and Watch, phone and desktop.
