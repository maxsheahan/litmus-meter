---
name: shorts-video
description: Grade a LITMUS interview Short against the 20-row rubric before Max sees it or it uploads; only an A ships. Use at producer.md step 11b.
---
# Shorts video: graded, A to publish
Read `rubric.md` (rows and flow), `one-shots.md`, `anti-patterns.md`. Run `pipeline/shorts/shorts_rubric.py` (scripted rows) and a blind subagent for rows 18-20. `upload_youtube.py` refuses anything below an A for the exact final.mp4. Tests: `pipeline/shorts/test_rubric.py`.
