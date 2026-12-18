# Shorts rubric (interview Shorts: did-they-answer, friendly, pivot)

Max, 2026-12-17: "The deep dive has a rubric and a grade. It has to reach an A to get published. Do we have anything like this for these shorts?" Now yes.
Grader: `python3 pipeline/shorts/shorts_rubric.py <run-dir> --fonts $F [--judged judged.json]` writes `rubric.json` and `RUBRIC.md`. 20 rows x 2 = 40.
**A = 36+, no zero, no row unmeasured.** A zero caps the grade at C. Only an A reaches Max, and `upload_youtube.py` refuses a video whose `rubric.json` is not an A graded on those exact bytes. A row whose evidence is missing is NOT MEASURED and scores 0.

| # | Row | How | An A looks like |
|---|---|---|---|
| 1 | Two beats of theme | S | Intro >= 1.32 s on the Straight bed from file 0 (check_spotlight S1, S2, S4). |
| 2 | Opening frame | S | Frame 0 of final.mp4 is thumb.jpg (thumb_open). |
| 3 | Thumbnail is the upload file | S | thumb.jpg.stamp.json sha256 matches, current layout (thumb_gate). |
| 4 | TikTok cover | S | thumb-tiktok.jpg centre 810x1440 equals the uploaded thumbnail: face, name, words inside the 3:4 TikTok keeps. |
| 5 | Safe box | S | Body frames scanned each second: nothing drawn outside x 60-860, y 270-1500. |
| 6 | Captions fill, page and punctuate | S | `punct.py`: every speaker turn ends in . ? or !, a question carries its ?, no 40-word run without a sentence end (Max 2026-12-17); caption-qa.mjs on the real template: a page that is not the turn's last holds two full lines; none needs three. |
| 7 | No blank band | S | No gap over 80 px (host) / 130 px (guest) under the caption box. |
| 8 | Solid underlines | S | Every underline solid; played lines carry underlines. |
| 9 | Speaker turns | S | Pitch of every caption page matches its labelled speaker (host/guest references from each side's first turn). Voices within 50 Hz cannot be proven: row 1, needs a blind listen. |
| 10 | Whole question | S | Cut opens on the question at 0 s, no hole, starts at a sentence start, closing line on the intro (S3), background carried. |
| 11 | Same count everywhere | S | Meter (spec-v1), body tally (dash-spec), caption.txt and cover words give the same up/down counts. |
| 12 | Just the facts | S | S8 PASS (exempt only by name, for pieces made before 12-17). |
| 13 | caption.txt | S | litmusreport.com, TikTok caption <= 5 hashtags, no dashes, no accurate/calibrated/unproven; caption line 1 and description line 2 are the speaker's quoted line or a flagged hook, never a summary (`punch_text.py`, Max 2026-12-18). `pipeline/shorts/caption_txt.py` writes it. |
| 14 | Title | S | Names the guest and the asker; a friendly names the outlet; <= 100 chars, no dash; carries a quoted line word for word from the transcript or a flagged hook, never a summary (Max 2026-12-18). |
| 15 | Audio and length | S | S6/S7 PASS (-14..-15 LUFS, music tail); <= 105 s is 2, <= 120 s is 1, over is 0 (`LEN_A`, `LEN_B`: my ceiling, not Max's; change the constant if he rules). |
| 16 | End screen | S | Hits on the music (S5), litmusreport.com, friendly beats held x2. |
| 17 | Gates recorded | S | S1-S7 PASS and REPORT.md records preflight, social_text, thumbnail and layout gates and the `dash2:` line. |
| 18 | Cut ends well | J | Last word ends a sentence (scripted cap) and the sentence is the funniest or most damning line. |
| 19 | Accurate and fair | J | Names, titles, quotes word for word; title and caption claim no more than the exchange shows. |
| 20 | Cold viewer | J | Someone who follows no politics can say who asked what and what the dodge was. |

Judged rows: `shorts_rubric.py <dir> --packet` writes `judge-packet.md` (transcript, title, caption; no REPORT.md). A subagent that did not build the Short, given only the packet, the thumbnail and stills.jpg, writes `judged.json` with `"blind": true` and an evidence line per row.

## Grading flow (producer.md step 11b)
1. Copy dash-spec.json, check-spotlight.json, end-data.json, thumb.json into the run dir; `caption_txt.py package.json caption.txt`.
2. `--packet`, blind judge, `--judged`. Under an A: fix what RUBRIC.md lists, rebuild, re-grade, at most twice, then stop with an ALERT and no upload.
3. Paste RUBRIC.md into REPORT.md and the review page. Only an A goes to Max.
