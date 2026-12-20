# Deep Dive video 2026-12-20: Massie said maybe. Melania: lies.

status: built, held, not uploaded (this account has no YouTube client secret; Max uploads by hand). Scheduled task "LITMUS Deep Dive video (6:30 AM PT)", account B, LITMUS_SCHEDULED_HELD=1.

- Plan: pipeline/plans/2026-12-20.md (Max approved 12-19 4:44 PM PT). Followed: cold open in Massie's own voice from the podcast feed, question box before cards, hot/calm cards, counts from the page, locked sign-off words.
- Page: litmus-private main 9540091 (PR 289), data/2026-12-20.json sha256 0640ffe6... (re-read at hand-off: unchanged). Daily build daily-builds/2026-12-20.tgz (preview 04:44 PST).
- Alignment gates: check-deepdive-cards ok; deepDiveSkill.gate 40/40.
- Missing outlets the page names: New York Times, Washington Post, Wall Street Journal, NPR, CNN, AP, Reuters, NBC News, CBS News, Politico, The Guardian, CTV News, UPI.
- Morning checks (plan): Massie's answer: none. The page's Dec. 20 line: "His office did not immediately respond to Reuters, and WGY says he has not responded to her demand"; AFP via RTE (Dec. 20) carries no reply either. White House or Trump comment on her post: none found in the reports read.
- Counts dropped from the plan (the page does not print them): "N of 25 dropped his maybe" and "N of 25 left out her April 9 denial". Used instead, page counts: 15 of 25 quote his "maybe"; only 8 of 25 carry both the maybe and the no-evidence line; 24 of 25 quote "lies", none in its own voice; 0 of 25 played something down.
- All-calm rule: not all calm (heat 1.0 to 4.4; Daily Beast 4.1/4.4, RedState 4.4). Played down 0 of 25 (the page's own count); built because Max approved this plan's coverage angle the night before.
- Cold open: 5.6 s, Massie's portrait (congressional photo) with feed audio, This Past Weekend #702 at 1:01:09.7 to 1:01:15.1 (feed file 58:30-1:02:30, offset 159.6 s). Whisper on the finished cut: "Or like, what do you mean? Like, maybe she worked for some of these people." The plan's underline of "maybe" as spoken is not drawn (cold_open.py has no word underline).
- Length 89.5 s. Gates: check file, page check, plan, render (safe box), checks (no blank, no sparse, frozen 2.83 s warning on the hook hold, -14.7 LUFS / -2.3 dBTP), polish, cold open, thumb_open, punch_text, social_text, videos_page stage, upload_youtube --preflight: all ok.
- Rubric (judgment rows): 51/54, A. Below 2: row 2 spine (the close says "a maybe became a claim"; the 15 of 25 count is voiced in the beat before, not in the close), row 4 turn (strip lands on "fifteen", not on a highlighted word), row 12 motion (2.83 s hold on the hook, target 2.4).
- Deviations from the plan, for Max: YouTube title is 'Daily Deep Dive: Massie said "maybe she worked for some of these people." Melania said "lies."' (the punchline gate refuses the plan's title as a summary, and with the question it ran 122 characters, over YouTube's 100). Beats 6 (full exchange) and 8 (DOJ challenge) were cut for length (90 s cap); the DOJ line is not on the page.
- Tool fixes this run (litmus-meter PR, tests fail without them): played_down 0 of N is a real count (check_production refused 0); quotes with quotation marks inside never matched the page (JSON escaping); the approved sign-off's tagline slammed the URL on its first "Litmus" and froze the outro 4.8 s (URL now lands on "litmus report", "facts" after "follow", the tagline is captioned).
- Quotes on screen, with source: Massie "Like, maybe she worked for some of these people." (podcast audio); justFacts lines (Yahoo News, The Hill, TheWrap, Melania Trump on X, New York Post, Breitbart); "Your accusations and innuendo are lies, Massie." (her X post, page); "How many reports kept his \"maybe\"?" (page question); "No headline we read carries his word \"maybe.\"" (page); "A guess on a podcast became a stated claim in some headlines, and a demand in others." (page, What changed); "No report calls his words lies in its own voice." (page); "Quote a single passage that proves your point about me." (Melania Trump on X); "We don't know." (Theo Von, as quoted by Breitbart). Cards: The Daily Beast 4.1, Townhall 3.0, Fox News 1.0, headlines verbatim.
- Files for Max: /mnt/project-files/deep-dive-2026-12-20/ (index.html player, cut-1080.mp4, cut-720.mp4, thumb.jpg, thumb-tiktok-cover.jpg, caption.txt, stills/).

## v2 (Max 12-20 7:59 AM PT notes, rebuilt 8:20 AM PT)
- Audio cut: the cold open faded out on Massie's "people" (fade at 5.45 s on a word that ends 5.74 s). Clip now 5.89 s, fade after the word. Whisper on the cut: "Or like, what do you mean? Like, maybe she worked for some of these people."
- Fox card (reading chosen: it was the only card voiced about Melania's reply, not Massie's words): voice now "Fox News stayed calm: Massie suggests something embarrassing.", underline on "suggests 'there's something really embarrassing'" (card and thumbnail).
- Thumbnail: teal theme, Massie and Melania Trump faces with names under the hook (new thumb_card option, also the video's opening). Outro on teal sits on the dark card (sparse gate).
- b3 tightened to fit 90 s: "Only eight also say he offered no evidence." (page count 8 of 25).
- Length 89.8 s. All gates pass, preflight ok. Rubric 51/54, A (same three rows at 1).

## v3 (Max 8:22-8:24 AM PT)
- Opening garble: the clip started 0.1 s into "Or like" (speech begins at feed 159.5 s). Clip now starts at 159.45 s in silence, 6.05 s long. No thumbnail flash at the start (thumb_open not run, Max: "we don't need the thumbnail").
- Length 90.0 s; checks pass.

## v4 (Max 8:29 AM PT: don't repeat yesterday's interview Short)
- Cold open is now real episode footage (YouTube sRqkUKovHFA, clip 26.5-31.5 s): Massie, "I think there's something really embarrassing to Melania in there." (Max picked it on the card.)
- The show's edit sits on Theo Von for the first 0.45 s of the line, so Massie's first frame is held over it (audio unchanged).
- Final 88.95 s, checks PASS. Opening audio starts at -41 dB and falls to silence before "I".

## v5: spine A (Max OK'd 8:42 and 8:48 AM PT, script /mnt/project-files/deep-dive-2026-12-20/spine-A/SCRIPT.md v2)
- Question: "What do the files say about Melania Trump?" Answer close: every report carried her dare; 5 of 25 said what the released files hold.
- 88.45 s incl. the 4.5 s Massie footage cold open. check_production, plan rubric lint, render, checks.py, cold_open all pass.
- Played-down EXEMPTION: the page reads 0 of 25, which contradicts this spine. Max picked "fix the page's read first"; played_down is waived here, so check_page's "waived but the page carries 0 of 25" error is the one known failure (run from step 3). One voiced line + strip goes after "Five of twenty-five reports told you that." once the page has the new count (needs ~1.5 s cut elsewhere to stay under 90 s).
- Departures from the script, each forced by a gate: title lines "What do the / files say about / Melania Trump?" (3 lines max, must name her) and b0 voice matches; facts adds "Reports say he offered no evidence." and "...passage from the files." (the who/facts screens need 17.4 s of hold) and shows all 5 page fact lines (gate: word for word); b2 (dare) moved before the cards and ends "So what do the files say?" (gate: a spine question after facts, before cards); b3 opener "The Hill and ZeroHedge tell you what the files already hold." and b1 "Read only the Beast, and you'd think it was fact." (90 s cap); b4 merged into b5 with a "5 of 25 say what the files already released hold" stat chip; payoff 3 lines "Her dare: / every report. / The files: five." on a dark card with the full dare as echo (fill was 17%).
- No underline on "release" in the ZeroHedge quote (quote items carry no highlight); The Hill quote is the page's who-line, not the "...but has not been accused" snip (hold time).
- Code: check_production matches page quotes/stats against the rendered page too ({{count:x}} tokens); stage.html puts the payoff on the dark card on teal/orange/cream.

## v6 (Max 9:28 AM PT notes)
- Page updated (litmus-private PR 294): 16 of 25 played something down. Played-down voiced + shown in b4; no exemption, check_production PASS against /tmp/dd2/dd.html (live build).
- "Ghislaine" voiced "Jih-lane" via production.json `say` (voice.py; captions keep the spelling).
- Order: facts, dare + question, what the files hold, the count, heat cards, close ("Her dare: every report. The files: five.").
- Labels: strips "What the files hold", "How hot it ran". Payoff no longer on a dark plate; echo is a cream quote card on mid-tone grounds.
- 89.78 s incl. 4.5 s cold open; checks PASS.

## v7 (Max 9:49 AM PT): end screen without the dark box. checks.py exempts the sign-off from the fill floor and rescans everything before it (longest sparse 0.13 s). 89.78 s.
