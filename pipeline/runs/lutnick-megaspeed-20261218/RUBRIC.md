# Shorts rubric: run

**Grade C  31/40**   (under an A: back to production, not to Max)

| # | Row | Kind | Score | Evidence |
|---|---|---|---|---|
| 1 | Two beats of theme, then the story | S | 2 | intro 14.57 s on the Straight bed from file 0 (S1, S2, S4 PASS) |
| 2 | Opening frame is the thumbnail design | S | 2 | frame 0 equals thumb.jpg (mean difference 1.4) |
| 3 | Thumbnail is the exact file that uploads | S | 2 | thumb.jpg matches its thumb_card.mjs stamp (sha256) and a current layout |
| 4 | TikTok cover is that thumbnail inside the 3:4 TikTok keeps | S | 2 | cover centre 810x1440 equals the uploaded thumbnail (difference 1.1): face, name and words sit inside the 3:4 TikTok keeps |
| 5 | Everything read sits inside the TikTok box | S | 2 | 61 body frames scanned once a second: nothing drawn outside the TikTok box (intro and end are gated by their renderers) |
| 6 | Captions fill two lines, then page; none clipped | S | 2 | 17 caption pages measured in the real template: each fills two lines before it pages, none needs a third; every turn ends in . ? or ! and questions carry their question mark |
| 7 | No blank band under the captions | S | 2 | no blank band under host or guest captions |
| 8 | Underlines are solid and land on the played words | S | 2 | 1 of 1 sampled underlines are solid |
| 9 | Speaker turns match the audio | S | 2 | every speaker change has a pitch jump of 30+ Hz and no page contradicts the footage (0 boundaries too quiet to read) |
| 10 | The whole question is shown, with its context | S | 2 | the whole 133-word question plays from 0.0 s under the host, its closing line is on the intro, and the background is carried |
| 11 | Cover, body, end and caption give the same count | S | 1 | meter, body and caption agree (0 up, 0 down); the cover's words were not in the folder (thumb.json) so it was not compared |
| 12 | Just the facts card leads (who is who, sourced) | S | 2 | the Just the facts card is drawn for its whole dwell and equals the spec's block (S8 PASS) |
| 13 | caption.txt: litmusreport link, at most 5 hashtags, clean words, a punchline first line | S | 2 | 5 TikTok hashtags (max 5), litmusreport.com present, no dashes or banned words |
| 14 | Title names the people (and the outlet on a friendly) and carries their own line | S | 2 | title names Elizabeth Warren and Howard Lutnick (84 characters) and carries the speaker's own line |
| 15 | Loudness, music tail, length | S | 2 | -14.5 LUFS, true peak -2.2 dBTP; music runs under the end card to the end; 86.2 s long |
| 16 | End screen readable, on the beat, litmusreport.com | S | 2 | end screen on the beat (S5), card says litmusreport.com |
| 17 | Every gate ran and is recorded | S | 0 | REPORT.md does not record: upload preflight, social_text |
| 18 | The cut ends on a whole sentence that lands the point | J | 0 | NOT MEASURED: judged.json is missing: the blind judge has not scored row 18 |
| 19 | Names, quotes and framing are accurate and fair | J | 0 | NOT MEASURED: judged.json is missing: the blind judge has not scored row 19 |
| 20 | A cold viewer gets it: question, dodge, payoff | J | 0 | NOT MEASURED: judged.json is missing: the blind judge has not scored row 20 |

Not measured (scored 0): rows 18, 19, 20.

Judge packet written: /root/run/judge-packet.md. Give ONLY it (plus thumb.jpg and the stills sheet) to a subagent that did not build the Short; it writes judged.json; re-run with --judged.

What lifts it:
- row 11 (Cover, body, end and caption give the same count): meter, body and caption agree (0 up, 0 down); the cover's words were not in the folder (thumb.json) so it was not compared
- row 17 (Every gate ran and is recorded): REPORT.md does not record: upload preflight, social_text
- row 18 (The cut ends on a whole sentence that lands the point): NOT MEASURED: judged.json is missing: the blind judge has not scored row 18
- row 19 (Names, quotes and framing are accurate and fair): NOT MEASURED: judged.json is missing: the blind judge has not scored row 19
- row 20 (A cold viewer gets it: question, dodge, payoff): NOT MEASURED: judged.json is missing: the blind judge has not scored row 20
