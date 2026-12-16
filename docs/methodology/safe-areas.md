# Safe areas

Profiles in `pipeline/analysis/safe-areas/profiles.json`. Neither platform publishes an organic safe area. YouTube figures
are third-party (retrieved 2026-12-15); TikTok was measured on 2026-12-16 from Max's iPhone screenshot of the G20 video.

**The house box (every vertical format, every gate):** x 60-860, y 270-1500, `house_box` in profiles.json. Read it with
`pipeline/tools/safe_box.mjs` (`SAFE`, `outside`, `textOutside`) or `safe_box.py` (`SAFE_BOX`); never hard-code numbers.
It replaced x 60-888, y 230-1500 after the measured TikTok UI covered the LITMUS mark (search bar, y 140-250), the heat
pill and card edges (action column, x 880+ from y 725 to 1690) and the burned-in caption (account name + caption, y 1530-1690).
The phone also crops about 47 px from each side of the 1080 frame.

- Required: youtube-organic (top 120, bottom 360, right 150 below y 980), tiktok-organic (measured: top 250, bottom 390, left 48, right 200 below y 725; was 130/380/40/140 below 900, third-party).
- Advisory: youtube-ads (288/672/48/192), tiktok-ads (240/660/120/120).

`node scripts/shorts/dash-qa.mjs <spec> <fonts> <outdir>` checks every visible text element at every state change: off-canvas,
required zones, overflow without ellipsis, overlaps, minimum font. Writes `layout-qa.json` and overlay previews
(`overlay-*.png`, labelled QA only; overlays are never in an export). Landry: 0 failures, smallest text 22 px
(6.5 CSS px on a 320 px phone, 7.9 on 390). The ad profiles cannot fit a full dashboard; that is expected.
2026-12-16 after the safe-fit move: Landry 0 failures against the house box and both required profiles, smallest text 22 px.
