---
name: shorts-video
description: Grade a LITMUS interview Short against the 20-row rubric before Max sees it or it uploads; only an A ships. Use at producer.md step 11b.
---
# Shorts video: graded, A to publish
Read `rubric.md` (rows and flow), `one-shots.md`, `anti-patterns.md`. Run `pipeline/shorts/shorts_rubric.py` (scripted rows) and a blind subagent for rows 18-20. `upload_youtube.py` refuses anything below an A for the exact final.mp4. Tests: `pipeline/shorts/test_rubric.py`.

**Thumbnail and TikTok cover text is a punchline, never a summary (Max 2026-12-18).** `thumb_card.mjs` runs `pipeline/tools/punchline_gate.mjs`: the card's one line is the speaker's own words, word for word (`thumb.json` `transcript`), or a flagged hook (`punch: {kind: hook, why}`) that does not read as a summary ("X tells Y", "making the...", "how...", "...look bad"). The stamp records the proof; `thumb_gate.py` refuses a stamp without it, so rubric row 3 (thumbnail is the exact file that uploads) fails and no A is possible. "Biden ate your homework" is a punchline; "Making the President look bad" is a summary. Tests: `pipeline/tools/test_punchline_gate.py`.


**Title, caption line 1 and description line 2 are punchlines too (Max 2026-12-18: "titles, thumbnails and descriptions should use the speaker's actual punchy language").** Same gate as the thumbnail (`pipeline/tools/punchline_gate.mjs --package`, via `punch_text.py`): a quoted span of 3+ words word for word from `package.json` `transcript`, or a flagged hook (`punch.<field>`), never a summary. `upload_youtube.py`, `caption_txt.py`, `social_text.py` and rubric rows 13 and 14 refuse without it. Tests: `pipeline/tools/test_punch_text.py`.
