ALERT: held, not uploaded. Shorts rubric grade C (25/40): row 9 (speaker turns vs footage: Manu Raju, the asker, is never on screen in CNN's hallway clip), row 11 (the dash2 analysis and the meter66 reading give different counts), row 6 (caption punctuation, fixable), row 17 (REPORT gates, fixable) and the blind judge rows were not run. No override exists, so no upload.

# Johnson on the Epstein veto (pivot, slot 2), run johnson-epstein-veto-20261218

- Pitch: issue #140. Source: CNN's own page (cnn.com/2026/12/17/politics/video/speaker-mike-johnson-epstein-files-trump-veto-digvid), hls-8203 plus hls-128 audio. Network footage owned by CNN.
- Cut: 0.00 to 31.28 s. In point: the source opens on the first word of Raju's question (no silence exists before it). Out point: ends sentence "...all the way through." / next words "Mr. Speaker, though, you said last night..." (second reporter, unnamed). Out in a -50 dB dip (31.25 to 31.31); hallway noise, never below -50 dB.
- Transcript: Whisper small.en machine transcript, checked against CNN's own captions (fixes: "spend" to "spin"; "sending here"; "And we're going to continue"; "on and on and on").
- Meter (3 runs, $0): 3 of 5 lines made smaller, heat 3.5 Running Hot (pair floor: loaded framing plus alarm before facts; build_spec's parts check does not model that floor and printed a PROBLEMS line), style "Answers a different question". Duck reading: 5 of 5 Ducked. Blame gate PASS.
- Gates passed: spec_diff, stills check (after trimming three fallacy quotes to verbatim fragments and the hottest-line quote), precheck (card too dense accepted; precheck-worst crashed in its panel check because template-meter66 has no lean2 element, tool defect, scenario A had no PANEL-TIME finding), intro and end renders, thumb_card, check_spotlight S1-S8 PASS on the final bytes, end_tail PASS, -14.7 LUFS, -2.3 dBTP, 65.7 s, thumb_open ok (audio padded 58 ms to keep the duration).
- dash2: yes (direct, 1 exchange call, dash-qa failures 0). End card says litmusreport.com.
- Not run: the independent audit subagent, the blind judge, upload_youtube, videos_page stage, the full check_short footage section (killed to free CPU), paper page match (the paper runs later).
- Not uploaded. Intro 16.7 s (4.8 s intro plus the facts card), body 31.28 s, end 17.7 s.
- To finish: fix rows 6 and 17, decide row 9 (asker never on camera) and row 11 (use one scoring for body and end), run the audit and judge, then upload unlisted. Package, thumbnail and caption are ready in this folder.
