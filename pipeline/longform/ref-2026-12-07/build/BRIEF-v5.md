# BRIEF v5: RENDER GO for render 2 (Max, 2026-12-07 18:08 PST: "Render when ready.")

When the gates on the final spec (v3 takes, Mullin bonus filled, ledger end card) read GATES PASS and you have looked at every still and put the contact sheet path in STATUS, START THE RENDER without waiting for the lead. Do not wait for a second word.
- Renderer: tools/render23w4.mjs (RGBA fix, edit 8), 4 workers (measured 2.7x; pick more only if you measured it faster). Nothing else heavy runs while it renders.
- Output: render-v2/weekly-long-v2.mp4 (new folder; never overwrite). Mix muxed as before.
- Before starting: STATUS line with the expected render time, summed from the measured per-second cost.
- After: the full check on the mp4 (checker-wide), STATUS with verdict and md5, then a 720p preview (h264_videotoolbox, under 30 MB) at render-v2/weekly-long-v2-preview720.mp4. Do NOT run the audit; the lead spawns it.
- If a gate cannot pass without changing words, a ruling or the story: stop and say so in STATUS; do not render.
