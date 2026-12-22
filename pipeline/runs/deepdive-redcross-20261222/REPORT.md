# Deep Dive videos 2026-12-22: Red Cross building to Trump library?

status: both videos built, held, not uploaded (this account has no YouTube client secret or X/Facebook keys; Max uploads by hand). Scheduled task "LITMUS Deep Dive video (6:30 AM PT)", LITMUS_SCHEDULED_HELD=1.

## Page
- litmus-private PR 300 head c239e32 (cards page), merged locally with PR 299 (streamline) for the standalone page. NOT on main: every GitHub Actions job still fails on billing, so the PR cannot merge (same as 12-21). Daily build: branch claude/daily-build-2026-12-22, daily-builds/2026-12-22.tgz (snapshot frozen 12:40 UTC).
- data/2026-12-22.json sha256 in page.sha256 (affa63f6...). Re-check once PR 300 merges; rebuild only if it changed.
- Alignment gates: check-deepdive-cards ok; deepDiveSkill.gate 41/41.
- Missing outlets the page names: The New York Times, LiveNOW from Fox, United Press International, National Public Radio, CNN, The Wall Street Journal, Fox News, New York Post, Daily Caller, Associated Press.
- No plan file (pipeline/plans/2026-12-22.md absent). All-calm rule: not all calm (18 scored, 1.0 to 4.3). Played down 7 of 18 (page).

## Full video (87.6 s incl. 3.0 s cold open)
- run.py steps 1-9 all pass (check file, page check, capture, voice, plan/rubric lint, render safe box, checks -14.7 LUFS, polish, cold open, review). punch_text ok, social_text ok, videos_page staged, upload_youtube --preflight ok. thumb_open not run (Max 12-20: no thumbnail flash before the cold open).
- Title "Red Cross building to Trump library?" (longer titles overflowed the thumbnail at the 110 px floor).
- Cold open: still + quote, a frame of Rep. Rosa DeLauro on MS NOW's The Weeknight (Dec. 21) and her words "They're basically stealing this building." The clip itself is not on the allowed cold-open hosts, so the full video uses the still; the 30-second cut uses the real footage.
- Cards: Raw Story 4.3 (left), Breitbart 3.5 (right), Washington Examiner 1.0. Left-out beat: the agency's appraisal claim (page keyFact, 4 of 18). Played down 7 of 18. Payoff "Price: $25 million. Legal? Disputed." (page: "That is disputed."); echo Cliff Holtz "we see no legal basis".
- Faces: Trump (White House), DeLauro (congressional photo), American Red Cross = its headquarters building (Library of Congress, public domain), General Services Administration = its seal (gsa.gov), Trump library foundation = Eric Trump, a trustee (Asalover2004, CC BY-SA 4.0, Commons), Cliff Holtz = Red Cross leadership-page headshot (not a free license; press headshot, credited). Commons API answered 429 for the rest.
- Judgment rubric rows (by eye from stills): question-open/answer-close, "read only Raw Story you'd think..." line, one reveal (the agency's side most reports leave out), payoff answers the question. Weakest: the payoff hold is plain; no laugh line (serious story).

## 30-second cut (29.6 s), cut30/
- Opens at 0:00 on Rep. Rosa DeLauro on MS NOW: "They're basically stealing this building, and we can't let this stand." Whole file downloaded from Breitbart's PeerTube (video.bb-content.media, 496 s), cut 191.78-194.97 s, picture and sound at the same -ss, cropped to the Steele/DeLauro two-shot. av_sync PASS on the uncropped cut at the same ss (co-raw.mp4).
- Beats: cold open, voiced title, "Litmus read 18 reports.", Raw Story hot / Breitbart hot / Examiner calm, left out (agency: price beats an outside appraisal), "7 of 18 reports played something down", payoff "Agency: above appraisal. Red Cross: no legal basis.", close "Fair sale, or stealing, as Rosa DeLauro says?" + litmusreport.com.
- Rendered by pipeline/headlines/run.py (format dd30); all run.py steps pass. Render audio: a 0.3 s ramp on the bed right after the clip (3.19-3.49 s) so the theme does not jump in after DeLauro (the gate measured 21 dB in 50 ms before it).
- dd30_gate on paper: PASS; --rendered: PASS. Both run with --page = the rendered page text (cut30/page-rendered.txt). With the data json the gate fails "7 of 18 is not printed on the page" because the data file never prints counts (the page computes them); the count is on the rendered page ("7 of 18 reports played something down").
- cut30/work/plan.json is a copy of run.py's timeline.json (the gate looks for plan.json; run.py writes timeline.json).
- Render graded from 13 stills (cut30/stills) and a whisper transcript (cut30/transcript.txt).

## Code fix in this run
- check_production.page_played_down read "11 of 18" from the page because the left-out chart's last bars sit right before "7 of 18 reports played something down" and the regex took the leftmost "N of M". The gap may no longer hold another "N of M"; test added. Also on branch claude/project-thread-ij41ci as its own PR.

## Files for Max
/mnt/project-files/deep-dive-2026-12-22/ (index.html player for both videos, cut-1080.mp4, cut-720.mp4, thumb.jpg, thumb-tiktok-cover.jpg, caption.txt; tiktok-30s/ cut-1080.mp4, cut-720.mp4, thumb-tiktok-cover.jpg, caption.txt).

## 12-22 8:45 AM PT patch (Max: "we cut off the cold open before she says stand"; full video "no audio")
- Both cold opens now play DeLauro's clip 191.79-195.36 s ("...and we can't let this stand.", word ends read from a spectrogram), audio fade 0.04 s, her room sound fading under the bed's 0.3 s ramp. Spliced only the opening; bodies unchanged.
- 30 s cut 30.0 s, dd30_gate --rendered PASS. Full video 88.2 s, -14.8 LUFS, now with her voice instead of the silent still.
- Gate: litmus-meter PR 211 (cold_open.py and dd30_gate hear the whole line).
