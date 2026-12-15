# Rendering sync

Analysis (source time) -> `python3 -m litmus_analysis dashboard` -> spec with clip-time `timeline`, `pages`, `highlights`,
`modes` -> `render23.mjs` calls `setup(spec)` then `frame(t)` per frame at 30 fps -> ffmpeg overlays footage at (60,300).
`render23 --stills` now resets footage timestamps (before this fix stills showed an empty footage box).
