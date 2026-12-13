# Audit brief: weekly long-form, render v1 (the one independent audit)

Written by the lead (session df2e0780) 2026-12-07 ahead of the render, so the audit starts the minute the full check is green. The lead fills the two paths marked FILL before spawning; nothing else in this file changes after the render.

TIME BUDGET: 25 minutes for a ~9-minute video. Write build/AUDIT-weekly-long-v1.md by then even if a point is unsettled (say so in that row). A slow audit is a defect (Max waited 30 minutes on one today).

## Gate before starting
A full check report on this exact file (its video_md5 equals the file's md5) with the verdict plain PASS: FILL (build/check-full-v1/...). Red or missing: stop and say so.

## The file
FILL: build/render-v1/weekly-long-v1.mp4 (16:9, 1920x1080). Frames: `ffmpeg -ss T -i FILE -frames:v 1 out.png`. Audio windows: `ffmpeg -ss A -to B -i FILE -ac 1 -ar 16000 out.wav`, then whisper-cli with ~/litmus-shorts-work/models-extra/ggml-large-v3-turbo.bin. Local tools only, $0. No uploads, never Max's Chrome.

## Required reads
1. ~/litmus-shorts-work/AUDIT-CHECKLIST-shorts.md, every item; "~/Second Brain V2/Skills/short-audit/SKILL.md" and its references/judgment-items.md, and "~/Second Brain V2/Skills/_agents/litmus-video/short-auditor.md" (the vault sources of the installed litmus-video plugin; never a versioned cache path, which changes on each install) (you are that auditor; the plugin agent type is not available here, so you run as a general agent under its instructions).
2. ~/litmus-shorts-work/funniest-week-2026-12-07/build/AUDIT-countdown-v17.md, section "New defects the checklist missed" (items 49 to 55): apply them here as checklist items.
3. ../RULINGS.md (every line), ../cut-list-and-script-v5-APPROVED.html, BRIEF-v1.md and any later BRIEF-vN.md in this folder, the spec the render used, ../vo-v1/lines.md, ../scoring/meter/meter-combined.json, ../scoring/duck/r1 and r2 out/ducked.json, ../src/*/EXCHANGE.md and FACTS.md, ../package/PACKAGE-long-v2.md (or the newest PACKAGE-long-v*.md) and the chosen thumbnail ../package/thumb-long-A-v1.png.
4. The full check report: read it, do not redo it; flag anything on screen that contradicts it.

## What is different about a long-form (judge these too)
- Item 3 (pairing) is N/A: five separate exchanges, no pairs. Item 22's "no chapters" Shorts rule is N/A: a long-form carries chapters; check that each chapter time in the package lands on its number card within 1 s.
- Full-screen footage with the dashboard band and text panel laid over it: at 1920 wide and at 640 wide, every line of the dashboard is readable, and no overlay covers a speaker's face for more than 1 s.
- One overall report card at the end, by grading point, never per chapter (Max 2026-12-03). Every name, quote and number on it equals the readings and the video; nothing on it comes from a line the video does not show.
- An end slate of about 20 s after the report card for YouTube's end-screen elements; the report card is not under it.
- Narration: an AI voice. Each of the 12 takes against lines.md word for word, and each claim against the tape and a source line (item 12). "Two played it up, one played it down" in take 12 is heard by the models as "plated"; Max listened and kept it. Do not re-raise it.
- Standing rulings, do not re-raise as defects (RULINGS.md has the times): No. 2 shows Played it down although both duck reads mark Huang's first answer ducked (Max: "Keep Played it down"); No. 2 ends on Huang's aside "I don't think it's the way we describe it" (Max's ear); Johnson's header "No. 3 · Booed by protesters"; parties on Sanders, Banks and Johnson; Johnson's footage credited to The Hill. Do check each one is shown the way the ruling says.
- Every clip in and out point and the Johnson internal join: a whole thought, no clipped word (item 1 part, item 49).
- A viewer watching at 640 px wide, sound on, can tell what each graphic means without explanation (item 24).

## Output
build/AUDIT-weekly-long-v1.md. First line: "Audited file: <absolute path> (md5 <md5>)". One row per judgment item and per long-form point above (PASS / FAIL with the evidence: time, quote, source line). "Not checked" is a FAIL. Then "New defects the checklist missed" as proposed numbered items. Last line exactly "Overall: PASS" or "Overall: FAIL".
