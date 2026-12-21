# The TikTok cover: one renderer, one layout (Max 2026-12-21)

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

## The layout (fixed; the renderer refuses anything it can't fit)
| part | where | size |
|---|---|---|
| face (footage frame or official portrait) | hair top y 120, centred x 540 | hair-top-to-chin 400 px, every cover |
| NAME · SOURCE | y 950, x 70-1010 | orange, Inter Bold 44 px, one line |
| the speaker's own words, in quote marks | y 1015-1290 | white, Inter ExtraBold, auto-fit 64-96 px, at most 3 lines |
| the question | 28 px under the quote, ends by y 1410 | cream, Inter SemiBold 42 px, at most 2 lines |

`cover.json`: `photo` (relative path), `face` {`cx`, `top`, `chin`} in the photo's own pixels (face centre x, hair top
y, chin y; leave it out and OpenCV finds the face, give it when the detector picks the wrong face), `name` (full name), `source` ("On X", "On Truth Social", "On Fox News",
"Senate hearing"), `quote` (word for word, no quote marks, … for a cut), `question` (the cut's closing question, names
the people). If the renderer says the photo is too narrow, pick a wider frame (more shoulders and background); never
crop tighter or drop the face.

## Deep Dive covers
Every Deep Dive cover, the full video's and the 30-second cut's, is the house cover plus `"tag": "Daily Deep Dive"`
(an orange pill at x 70, y 48). Face and words come from the cold open: the person who says the opening line, in their
own words (Max 12-21 12:16 PM PT picked option A: "All right, sounds good. Approved."). `tiktok_cover.py production`
sets the tag by itself; a 30-second cut's `cut30/cover.json` carries it by hand.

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
