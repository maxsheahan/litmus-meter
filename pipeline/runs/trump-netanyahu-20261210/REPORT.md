# trump-netanyahu-20261210: REPORT

**Format:** `then-vs-now` (kind C). Trump on Israel's prime minister: on Netanyahu (Mar-a-Lago, Dec. 29, 2025) and on Eisenkot (Dec. 10, 2026, the day the Knesset voted 58-50 to make Eisenkot prime minister). Final: `out/final.mp4` (v3), 81.7 s, 1080x1920, -14.1 LUFS, -2.2 dBTP after the limiter pass. **Uploaded unlisted: https://youtube.com/shorts/ov16V8nT2qw** (thumbnail set). The token cannot set public (publish_due.py --ids: HTTP 403 insufficient scopes), so Max makes it public in Studio. Max's go (2026-12-10 23:05Z, project chat): "Upload and post public when ready for all".

| Half | Source | Call | Count |
|---|---|---|---|
| Then | MS NOW, Chris Jansing Reports (ms.now player), Dec. 29, 2025, kept 200.05-242.30 s | Played it up | 5 of 7 lines played up; heat 3 of 5, hottest 3.7; D1: 5 of 7 lines ducked the pardon question (not shown: one call per half) |
| Now | Fox News (foxnews.com/video/6409516760112), Dec. 10, 2026, whole 20.29 s clip | Straight | 6 of 6 straight; heat 1.3; no duck |

Balance: one speaker (Trump) in both halves, as the format needs; the two sources are MS NOW and Fox News. The two answers respond to different prompts (seg2's question is not in Fox's published clip).

**How it was made (all in the cloud).**
- Footage: yt-dlp on the publishers' own players (ms.now, foxnews.com). YouTube was not needed.
- Pipeline: the proven pipeline branch (yosemite tip 224903c), not the faster cloud-only gates branch (Max asked to be careful: "we don't break what we're doing").
- Scoring: three meter runs, verdict3 runs and the D1 duck reading per half, $0. `claude -p` is not signed in on this box, so `claude` on PATH was a queue shim (copied from the cloud-only branch's claude-queue.py, no pipeline code changed); each queued call was answered by a fresh Claude subagent (about 92 calls).
- New animated intro (from shorts-intro/intro-thennow-v2.html, 5.0 s, `intro/intro-thennow-trump.html`) and new end screen (tally + animated end card, 8.5 s, `end/endscreen-trump.html`) joined by ffmpeg in place of the 2.5 s card and the template end card. Music: mix-compilation.sh, Straight bed, -33, end_card_music PASS. Thumbnail `thumb.jpg` = the settled intro frame (`tools/thumb.mjs`).
- Tool changes (pipeline/tools/compile_spec.py, tests 11 pass): per-segment `key_line` (ported from the popular-vote branch), and `numbering: "none"`, the default for then-vs-now (Max 2026-12-10: "We don't need to number the Trump then and now"). The new test fails on the old code.

**Gates.**
| Gate | Result |
|---|---|
| spec_diff per half | PASS x2 |
| add_marks | PASS x2 (then 22%, now 5%) |
| compile_spec | exit 0 |
| Stills check | 1 FAIL, judged: item 9 "needle within 5.9 deg of center before his first marked words at 51.307": the all-straight Eisenkot half has its first underline on its third line, and the template's talk bounce starts before that; the same check/template mismatch popular-vote documented |
| Independent audit v1 (`audit-v1.md`) | 13 PASS, 2 FAIL (one defect), 1 CANNOT-VERIFY. Fixed in v2: now-c3 caption "it'll" -> "he'll", now-c5 "it's" -> "he's" (the scored words; Whisper medium on the final audio). The Knesset 58-50 line is now sourced in SOURCES.md. Also fixed: "Today" labels replaced by dates |
| Full check v2 | 4 FAIL: 3 underlines 0.13-0.27 s early, 'great job' 0.36 s late (fixed in v3 by moving each mark to the measured onset in the segment spec), plus items 9 and 20 |
| Full check v3 (`out/full-check/check-v3-voice.md`, with --package/--social) | 2 FAIL, judged: item 9 as above; item 20 true peak -1.8 is the body render before the limiter (final -2.2 dBTP). 4 NOT-MEASURED: no stems (1, 31), 'excellent' sits on the last frame of Fox's clip so Whisper misses it (5; the audit heard it whole), no RULINGS.md (39) |

**Left out, for a human listen:** "I think your new possible prime minister" (small and medium-on-stretch hear "your"; medium on the full file heard "he's a").
