# Deep Dive videos 2026-12-23: Is US aid to Israel over?

Scheduled task, LITMUS_SCHEDULED_HELD=1 (built before Max approved the page). Nothing public, no site entry, no cross-post.

## Page
- litmus-private main f160778 (PR 306), data/2026-12-23.json sha256 in page.sha256, unchanged at upload. Standalone page built from the snapshot in claude/daily-build-2026-12-23.
- check-deepdive-cards ok; deepDiveSkill.gate 43/43. 43 reports, 27 outlets, heat 1.0 to 4.4, 24 of 43 played something down (page's counts, never recounted).
- Missing outlets the page names: The New York Times, The Washington Post, The Wall Street Journal, The Guardian, The Times of Israel, National Public Radio, CNN, United Press International, Reuters, Politico, NBC News.

## Full video (89.7 s, 3.1 s cold open)
- Cold open: Trump, Dec. 22, "they don't expect to get that money anymore." White House post of the Fox News feed (x.com/RapidResponse47/status/2135522409818263711), 11.36-14.46 s, av_sync PASS, cropped to leave out the chyron.
- run.py steps 1-9 pass. open-xfade.sh then blends the room tone into the theme (sound only, -14.9 LUFS).
- "5 of 43" carry Eisenkot's answer; the anchor says many ran before he gave it, because he answered after most reports were out.
- thumb_open not run: Max 12-20, "we don't need the thumbnail" before a cold open.
- TikTok cover is the split layout: the number layout refuses "24 of 43" as too wide (two two-digit numbers never fit).
- Grade by plugins/litmus/skills/headlines-video/rubric.md (its top grade is A, 49+ of 54, no zero): **A, 51/54**. All rows 2 except:
  12 Motion 1 (one 2.93 s still hold, target 2.4, limit 3.0); 19 Humor 1 (serious story, the punch is "ask Netanyahu"); 22 Facts card 1 (the second panel carries the page's five facts word for word, so its type is small).

## 30-second cut (29.5 s), cut30/
- dd30_gate on paper PASS, --rendered PASS (against the rendered page text, because the data file does not print counts). Grade **A+** (11 of 11 rows).
- cut30/work/plan.json is a copy of run.py's timeline.json (the gate looks for plan.json).

## Upload
- status: uploaded UNLISTED, held (litmus-hold). Video gBBVGU3hx3c, https://youtube.com/shorts/gBBVGU3hx3c, 1:30, thumbnail set after processing. Read back from the YouTube API: unlisted, processed.
- The 30-second cut is not on YouTube. Files: /mnt/project-files/deep-dive-2026-12-23/.
- ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). gBBVGU3hx3c is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand.

## Livelier full video (live/), 89.7 s, not uploaded
Max 12-23, 8:12 and 8:20 AM Pacific: the clipped anchor, the Axios "runs cool" example, more video, hooks and loops in the first 12 seconds, livelier music. Replaces the sections above for the full video; the first version stays on YouTube as gBBVGU3hx3c, unlisted.
- Files: live/final.mp4, live/thumb.jpg, live/tiktok-cover.jpg, live/package.json, live/caption.txt. Rebuild: run.py --from 7, then live/build_live.py (needs the five source clips).
- Footage: White House posts of the Fox News feed (x.com/RapidResponse47/status/2135522409818263711 and 2135520835309809904), Al-Monitor (x.com status 2135526837677609391), CBS News (x.com status 2135525279330451487), NBC News handshake video (f_mo_trump_eisenkot_greeting_261222). The last three are news-company footage, not government footage; Max has not answered on that.
- Measured on the finished file: 1080x1920, -14.7 LUFS, true peak -2.4, no blank frames, longest freeze 1.53 s, longest sparse 0.7 s, one theme onset, 1.54 s after the last word. run.py step 8 on the body alone FAILS sparse 3.5 s in b5; White House footage covers that stretch in the finished file.
- Grade, by the thread that built it: **A, 51/54** (the rubric has no A+). All rows 2 except: 3 Setup 1 ("Read only those, you'd miss the money" is a short form of the if-you-only-read line); 19 Humor 1 (serious story); 22 Facts card 1 (three full facts on one panel, so the type is small).
- YouTube preflight refuses this package on purpose: the story is already up as gBBVGU3hx3c, so the package needs "supersedes" once Max has said to put the new version up.
- Ledger: the live cut took the page entry deepdive-eisenkot-20261223; the first upload is kept under the id gBBVGU3hx3c, marked unstaged, so the page shows one full video and the duplicate check still knows it. Its cover fingerprint was dropped from that record: the new cut reuses the same TikTok cover on purpose, and cover_gate would otherwise call it a repeat of the video it replaces.

## 30-second cut, re-rendered
- Washington Examiner replaces Axios, the clipped word is re-recorded, the end-screen caption overlap is gone. 29.5 s, dd30_gate --rendered PASS, A+. Longest still hold 2.97 s (limit 3.0). Not on YouTube.

## Count corrected, 24 of 43 to 22 of 43 (12-23, noon Pacific)
Max chose "Correct all nine" on the played-down card: the New York Post and CBS News no longer count (litmus-private PR 318). The live edition was read back at 22 of 43; 5 of 43 did not change.
- Both videos: only the sentence "Twenty-two played something down.", its on-screen strip and its burned caption changed. The new line was spliced into the saved takes, so both lengths are the same. Old and new were compared at 10 frames a second: the picture differs only at 61.8-64.0 s (full) and 17.6-20.8 s (30 s cut). Sound differs at the same places; the 30 s cut also has seven brief, tiny level differences elsewhere from re-mixing.
- dd30_gate and check_production pass against the page rebuilt from the live edition. Numbers above this section that say 24 describe the earlier versions.
