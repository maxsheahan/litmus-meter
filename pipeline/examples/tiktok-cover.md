# The TikTok cover: one renderer, four rotating layouts (Max 2026-12-21)

Max, 12-21 11:54 AM PT: "Do we have a rule or workflow for TikTok cover images? Because they're coming out wildly
inconsistently sized." His profile grid showed faces, name lines and quote type changing from cut to cut, and his
screenshot of TikTok's "add cover from photo" editor showed a 1080x1920 cover letterboxed in grey with its top cut:
the editor's frame is 3:4.

**Rule.** Every TikTok cover (Deep Dive 30-second cuts, trend cuts, interview Shorts, any cut posted to TikTok) is
`tiktok-cover.jpg`, 1080x1440, drawn by `pipeline/tools/tiktok_cover.py render cover.json tiktok-cover.jpg`, and
`tiktok_cover.py check tiktok-cover.jpg` exits 0. Never a hand-made card, never a 9:16 file, never thumb_card.mjs's
`thumb-tiktok-cover.jpg` for TikTok. Gates that run it: `dd30_gate.py --rendered` (30-second cuts and trend cuts),
`shorts_rubric.py` row 4 (Producer Shorts), `headlines/polish.py` (the full Deep Dive video: `render.mjs` draws
`work/tiktok-cover.jpg` with `tiktok_cover.py production production.json`, from its `"tiktok_cover"` block or else
the cold open's still, quote, label and source and a title that ends in "?").

## The house layout (fixed sizes; the renderer refuses anything it can't fit)
| part | where | size |
|---|---|---|
| face (footage frame or official portrait) | hair top y 120, centred x 540 | hair-top-to-chin 400 px, every cover |
| NAME · SOURCE | y 950, x 70-1010 | orange, Inter Bold 44 px, one line |
| the speaker's own words, in quote marks | y 1015-1290 | white, Inter ExtraBold, auto-fit 64-96 px, at most 3 lines |
| the question | 28 px under the quote, ends by y 1410 | cream, Inter SemiBold 42 px, at most 2 lines |

`cover.json`: `photo` (relative path), `face` {`cx`, `top`, `chin`} in the photo's own pixels (face centre x, hair top
y, chin y; leave it out and OpenCV finds the face, give it when the detector picks the wrong face), `name` (full name), `source` ("On X", "On Truth Social", "On Fox News",
"Senate hearing"), `quote` (word for word, no quote marks, … for a cut), `question` (the cut's closing question, names
the people), `said` (the speaker's full sentence from the transcript or post; the gate refuses a `quote` that is
not word for word from it). If the renderer says the photo is too narrow, pick a wider frame (more shoulders and background); never
crop tighter or drop the face.

## Four layouts, rotated (Max 12-21 1:19 PM PT)
Max on the grid: "It's the picture and then the orange and then the quote. They all look identical." and "if we put too
many that have the same cover, they're going to think we're a bot." Same 3:4 size, same fonts and orange; the layout
changes by story. Set `"layout"` in cover.json:
| layout | use it when | cover.json |
|---|---|---|
| `house` (default) | one speaker, one line | as above |
| `split` | two people clash (Max picked it for the 12-21 Cuba cut) | `left`/`right` {`photo`, `face`, `name`, `quote`, `said`}, `question` |
| `quote` | the words are the story | `photo`, `face`, `name`, `role`, `quote`, `said` |
| `number` | the played-down count is the story | `n`, `of`, `line`, `count_text` (contains "n of M"), `people` [{`photo`, `face`, `name`}] |
Split: both faces at the same head size and eye line, each filling its half edge to edge, grayscale, the question on an
orange band. Examples: `tiktok-cover/layout-{split,quote,number}-cuba.jpg`.

**No repeats.** `pipeline/ledger/tiktok-covers.json` lists the covers posted. `tiktok_cover.py check cover.jpg --ledger`
(and every gate, via `check_for_cut`) fails a cover whose layout matches either of the last two. After a cover is
delivered for posting: `tiktok_cover.py record tiktok-cover.jpg --id <cut id> --day <ISO time>` and commit the ledger.
Daily Deep Dive covers (tagged) are exempt: Max fixed them as house + tag.

## "What TikTok left out" covers (Max 12-23: "The cover doesn't say what TikTok left out. Is that okay?" No.)
`"tag": "What TikTok left out"`, layout `quote`, and `"missing": {"lead", "fact", "note"}`: who says so, the left-out fact,
its condition ("White House math:" / "$5,800 by 18" / "if your family adds nothing"). The tag alone, or on another layout, is
refused. `"ground"` is `ink` (default), `orange` or `teal`, never cream (Max 12-22); `check --ledger` refuses the ground of the series' last two covers. The whole recipe: `plugins/litmus/skills/tiktok-left-out/SKILL.md`.

## Deep Dive covers
Both Deep Dive covers carry `"tag": "Daily Deep Dive"` (an orange pill; on the alt layouts it sits top right). The two
covers of one Deep Dive must look nothing alike (Max 12-22: "I need markedly different covers for my short deep dive
and my long deep dive on TikTok."):
- **30-second cut**: the house cover, face and words from the cold open speaker (Max 12-21 option A), in
  `cut30/cover.json`.
- **Full video**: the number layout, led by the page's played-down count, the title as the question, Trump-style small
  portraits from `thumbnail.faces`. `tiktok_cover.py production` draws it by itself from production.json `played_down`;
  a `"tiktok_cover"` block with a `"layout"` key overrides it.
- Gate: `tiktok_cover.py pair work/tiktok-cover.jpg cut30/tiktok-cover.jpg`, run by `dd30_gate.py --rendered`, fails a
  pair with the same layout or the same quote. Example: 12-22 Red Cross (`deep-dive-2026-12-22/covers-full-vs-short.jpg`
  in project files).

## One-shot
`tiktok-cover/one-shot-kennedy-homework-style.jpg` (12-20, Kennedy "Biden ate your homework"): a real face on top at a
modest size, the orange name line, the speaker's own words big in white. The 3:4 house cover keeps exactly that and
fixes the sizes. Rendered with it: `tiktok-cover/good-hegseth-easter.jpg` and `tiktok-cover/good-trump-graveyard.jpg`
(sources and cover.json in `pipeline/runs/trend-*-20261221/cover/`).

## Anti-patterns (each one fails the gate)
- **C1 Face fills the frame** (12-21 Easter `cover-face.jpg`): the head ran ~600 px tall where Kennedy's ran ~330; next
  to the other covers the grid looked random. The face is always 400 px.
- **C2 No face** (12-21 graveyard headline card, `cover.html`): a picture of tombstones and a headline. Faces draw the
  views; a cover with no face is off-spec even when no clip exists: use the official portrait.
- **C3 A card shrunk into 9:16** (12-21 Cuba 30 s cover, 12-19 Melania quote-card cover): a full-frame card scaled to
  fit the centre, so the type is a different size on every cover.
- **C4 Any 1080x1920 file**: TikTok's cover editor is 3:4; it letterboxes and cuts the top.
- **C5 Hand-drawn or edited after rendering**: no stamp, or pixels that don't match the stamp.
- **C6 Same layout three times running**: the grid reads as a bot (Max 12-21). The ledger check fails it.
- **C7 Paraphrased quote** (12-21 split mock-up: "some are going to topple" for "there are some that are going to topple"): `quote` must be word for word from `said`.
- **C8 Full video and 30-second cut with the same cover** (12-22 Red Cross: both DeLauro, both "They're basically stealing this building."): two posts, one look. `pair` fails it.
