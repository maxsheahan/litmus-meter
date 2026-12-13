# Audit brief: weekly long-form, render v2 (the one independent audit)

Written by the lead (session df2e0780) 2026-12-07 ahead of the render, so the audit starts the minute the full check is green. The lead fills the two paths marked FILL before spawning; nothing else in this file changes after the render.

TIME BUDGET: 20 minutes for a ~9-minute video. Write build/AUDIT-weekly-long-v2.md by then even if a point is unsettled (say so in that row). A slow audit is a defect (Max waited 30 minutes on one today).

## Gate before starting
Run on render 2 by the lead's call while render 3 is built: the full check on this file is build/check-v2/check-weekly-long-v2.md, verdict FAIL on three KNOWN items being fixed in render 3 (item 1 Zandi source flash at 152.37-152.57 and the 2-frame sync reading, item 28 single held source frames, item 33 close fade at 572.4-572.8). Do not re-raise those three; judge everything else. Render 3's audit will be a frame-diff re-audit scoped from this one.

## The file
FILL: build/render-v2/weekly-long-v2.mp4 (16:9, 1920x1080). Frames: `ffmpeg -ss T -i FILE -frames:v 1 out.png`. Audio windows: `ffmpeg -ss A -to B -i FILE -ac 1 -ar 16000 out.wav`, then whisper-cli with ~/litmus-shorts-work/models-extra/ggml-large-v3-turbo.bin. Local tools only, $0. No uploads, never Max's Chrome.

## Required reads
1. ~/litmus-shorts-work/AUDIT-CHECKLIST-shorts.md, every item; "~/Second Brain V2/Skills/short-audit/SKILL.md" and its references/judgment-items.md, and "~/Second Brain V2/Skills/_agents/litmus-video/short-auditor.md" (the vault sources of the installed litmus-video plugin; never a versioned cache path, which changes on each install) (you are that auditor; the plugin agent type is not available here, so you run as a general agent under its instructions).
2. ~/litmus-shorts-work/funniest-week-2026-12-07/build/AUDIT-countdown-v17.md, section "New defects the checklist missed" (items 49 to 55): apply them here as checklist items.
3. ../RULINGS.md (every line), ../cut-list-and-script-v6c-DRAFT.html (approved in chat as shown, then shortened: ../vo-v3/lines.md is the spoken text), BRIEF-v1.md and every later BRIEF-vN.md and BRIEF-v4b.md with its two addenda in this folder, the spec the render used, ../vo-v3/lines.md (takes 01,03,05,07,09 from vo-v1; 02,04,06,08,10,11,12 from vo-v3; 13 from vo-v2), ../scoring/meter/meter-combined.json, ../scoring/duck/r1 and r2 out/ducked.json, ../src/*/EXCHANGE.md and FACTS.md (including ../src/6-mullin-bonus/), ../package/PACKAGE-long-v2.md (or the newest PACKAGE-long-v*.md) and the chosen thumbnail ../package/thumb-long-A-v1.png.
4. The full check report: read it, do not redo it; flag anything on screen that contradicts it.

## What is different about a long-form (judge these too)
- Item 3 (pairing) is N/A: five separate exchanges, no pairs. Item 22's "no chapters" Shorts rule is N/A: a long-form carries chapters; check that each chapter time in the package lands on its number card within 1 s.
- Full-screen footage with the dashboard band and text panel laid over it: at 1920 wide and at 640 wide, every line of the dashboard is readable, and no overlay covers a speaker's face for more than 1 s.
- The end card is a five-row ledger (No., thumbnail, Who, Asked, Call, The tell; ruled 2026-12-07, BRIEF-v4b item 5'). Every name, call and quote on it equals the readings and the video; only speakers' own words inside quotation marks; thumbnails carry no overlays.
- Render 1's footage ran 2 frames late (RGB/RGBA filter rebuild). Measure sync on v2 at five points across at least two slates (tape frame N expected).
- The Mullin BONUS: card only, no narration (Max's pick); card text matches ../src/6-mullin-bonus/FACTS.md (no party, no place); cut edges whole; meter on his lines from the local readings.
- An end slate of about 20 s after the BONUS for YouTube's end-screen elements; the report card is not under it.
- Narration: an AI voice. Each of the 13 takes against ../vo-v3/lines.md word for word, and each claim against the tape and a source line (item 12). "Renée Good, who was shot by an ice officer" is stated plainly on Max's ruling (widely reported); do not re-raise it as an allegation. "Litmus times dot com" runs together; it was kept.
- Standing rulings, do not re-raise as defects (RULINGS.md has the times): No. 2 shows Played it down although both duck reads mark Huang's first answer ducked (Max: "Keep Played it down"); No. 2 ends on Huang's aside "I don't think it's the way we describe it" (Max's ear); Johnson's header "No. 3 · Booed by protesters"; parties on Sanders, Banks and Johnson; Johnson's footage credited to The Hill; "Leaned on: Facts and process" replaces "Reasoning"; chips sit above the band beside the caption; the closing names Zandi and Trump. Do check each one is shown the way the ruling says.
- Every clip in and out point and the Johnson internal join: a whole thought, no clipped word (item 1 part, item 49).
- A viewer watching at 640 px wide, sound on, can tell what each graphic means without explanation (item 24).

## Output
build/AUDIT-weekly-long-v2.md. First line: "Audited file: <absolute path> (md5 <md5>)". One row per judgment item and per long-form point above (PASS / FAIL with the evidence: time, quote, source line). "Not checked" is a FAIL. Then "New defects the checklist missed" as proposed numbered items. Last line exactly "Overall: PASS" or "Overall: FAIL".
