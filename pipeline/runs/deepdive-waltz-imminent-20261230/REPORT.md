# Deep Dive videos, 2026-12-30: Mike Waltz, Cuba and "imminent"

- Full video: `final.mp4`, 89.6 s, A+ 60/60 (`grade.json`, self-scored from stills, transcripts and measured checks, not by ear).
- 30-second cut: `cut30/cut-1080.mp4`, 29.8 s, opened by Kristen Welker asking Mike Waltz "So yes or no, was the threat imminent?", dd30_gate PASS on paper and rendered.
- Page: a footnote on publish times changed on main during the build (litmus-private #361). No line, count or quote in the videos comes from it; both productions passed check_production again on the new page before `page.sha256` was updated.

What went wrong and was fixed
- First render: the name label and caption covered Mike Waltz's face in the two NBC clips. No check caught it; found by looking at the frames. Both clips were recut so the faces sit above the label.
- Palmer Luckey was named on screen with no face. His photo (CC BY-SA 4.0) was added.
- 30-second cut: a two-line title word ran past the safe box, so the title is "Did Cuba pose an imminent threat, Waltz?".
- 30-second cut: 0.9 s of NBC room tone, faded in slowly, across the join at 4.0 s clears the abrupt-jump check. A fast fade-in is itself an abrupt jump.
- 30-second cut: the split cover was too close to yesterday's; the teal quote cover passed.

Published
- YouTube: ISgoHRUpZ3g, https://youtube.com/shorts/ISgoHRUpZ3g, public, uploaded once, 5:26 AM Pacific, no alarm bells. Title and thumbnail read back from YouTube.
- Videos page: https://claude.ai/artifact/56iruHVp1FnXNLpYwFWjrz
- X and Facebook: not posted, no keys in this environment:
  ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). ISgoHRUpZ3g is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.
- Site entry: litmus-private PR 362, live about 9:10 AM Pacific, read back on the story page, Today and Watch, phone and desktop.
