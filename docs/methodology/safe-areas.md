# Safe areas

Profiles in `pipeline/analysis/safe-areas/profiles.json`. Neither platform publishes an organic safe area; figures are
third-party (sources in the file, retrieved 2026-12-15).

- Required: youtube-organic (top 120, bottom 360, right 150 below y 980), tiktok-organic (top 130, bottom 380, right 140 below y 900).
- Advisory: youtube-ads (288/672/48/192), tiktok-ads (240/660/120/120).

`node scripts/shorts/dash-qa.mjs <spec> <fonts> <outdir>` checks every visible text element at every state change: off-canvas,
required zones, overflow without ellipsis, overlaps, minimum font. Writes `layout-qa.json` and overlay previews
(`overlay-*.png`, labelled QA only; overlays are never in an export). Landry: 0 failures, smallest text 22 px
(6.5 CSS px on a 320 px phone, 7.9 on 390). The ad profiles cannot fit a full dashboard; that is expected.
