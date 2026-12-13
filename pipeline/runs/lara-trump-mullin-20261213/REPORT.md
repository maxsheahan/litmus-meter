# lara-trump-mullin-20261213: sample Short, friendly-interview format ("Did anyone push back?")

Built in a project thread for Max's review (2026-12-13). NOT uploaded, NOT posted anywhere.

- **Source:** Fox News's own clip page, "Jeanine Pirro: We're just empowering juvenile offenders to continue committing crimes" (https://www.foxnews.com/video/6409638531112, posted Dec. 12, 2026, 582 s; HLS 1280x720 via yt-dlp from the cloud box). Network footage, Fox News owns it. Window: source 62.60 to 112.80 s (Lara Trump's question to Mullin and the first 4 sentences of his answer).
- **People:** Lara Trump, host of My View with Lara Trump (Fox News). Markwayne Mullin, Secretary of Homeland Security (sworn in Mar. 24, 2026, per whitehouse.gov).
- **Scoring:** the meter's own code, three runs, through the queue (claude -p not signed in in thread boxes): 3 batch subagents for the dial + readings (one per run, 12 calls each), 3 single-call subagents for verdict3, 1 for the duck reading, 3 for the new F1 left-standing reading. 46 calls, $0.
- **Mullin (guest):** 4 claims; 1 of 4 played it up ("because of President Trump's leadership", heat 2.6); 0 made smaller; heat 2.3 Grounded; duck reading 0 ducked (lines 2-3 answer, 1 and 4 aside).
- **Lara Trump (host), same meter on her question:** "...220 tons of meth, which is astronomical." overplaying in 3 of 3 runs (2.3 / 2.6 / 2.6; reason: the verdict word "astronomical"). "Explain the difference..." straight 3 of 3.
- **F1 left standing (new, reference/method-F1.md):** 3 claims (30% overdoses, 45% fentanyl / 47,000 deaths, because of Trump's leadership), 3 left standing, unanimous over 3 runs. Host's next words: a new question for Jeanine Pirro.
- **Gates:** spec_diff PASS (19 justified); add_marks 22% underlined; intro_render (friendly) safe box PASS; check_spotlight S1-S7 PASS (S3 friendly branch added); end_tail PASS; -14.3 LUFS, -3.1 dBTP. Rebuild 1: the played-up call on the last claim landed at its last word, after the close, so the footage never showed it; call_at moved to clip 43.6.
- **Not run:** check_short full body check, the independent audit subagent (step 11), thumbnail, package/titles beyond the suggestions in the thread. Whisper word times ran about 0.2 s early in this clip; captions and underlines use them unadjusted.
- **Files:** final.mp4 (1080x1920, 70.5 s), final-720.mp4 (faststart, for phone review), contact-sheet.png.
