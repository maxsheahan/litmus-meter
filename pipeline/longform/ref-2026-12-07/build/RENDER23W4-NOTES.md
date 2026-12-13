# render23w4: full-render mode shows the footage 2 frames late (UNPINNED, 2026-12-07)

The lead said to note this and not chase it now.

## What was measured

All positions below come from sequential frame index. There was no seeking.

- The Zandi broadcast flash (a 6-frame cut-away) sits at:
  - source file frames 2922-2927;
  - tape `seg-lf4/joined-lf4L.mov` frames 4403-4408, exactly where lf4_plan maps it;
  - `render-v2/weekly-long-v2.mp4` (render23w4 full mode) body frames 4405-4410, which is **2 frames late**;
  - render23w5 segment `render-w5/segments/s06-f04205.mp4` (render23w4 **window mode**, `--from/--to`) body frame 4403, which is exact.
- Throughout s06, render-v2 at body frame b matches the window segment at b-2. Mean luma difference: 2.1 at b-2, against 2.2-2.5 at other offsets and 28 across the flash.
- The checker agrees. Render 1 (check-v1) and render 2 (check-v2) both read item 1 as "picture -2 frame(s); apart by 1.97 frames".
- Ruled out:
  - The tape: format and stream start_time are 0, and the first decoded pts is 0. The first video DTS is -1024 ticks (B-frame delay).
  - The renderer's input path: `-ss 0 -to END -i tape` with fps=30 gives tape frame n as graph frame n, matched by checksum at 8999-9001.
  - The opening: the cut from opening to body is at output frame 166, as it should be.

## Not pinned

The candidates are what full mode has and window mode does not:
- the audio input mapped in (`-map 1:a`, AAC);
- `-shortest -t`;
- the opening concat re-encode, which reads body.mp4, a B-frame x264 file with an edit list.

Nothing has been tested against these.

## What renders use instead

render23w5 renders each segment in window mode and joins the segments with concat -c copy. Render 3 goes through it, approved by the lead on 2026-12-07. render23w4.mjs is unchanged.
