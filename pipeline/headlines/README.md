# Headlines video (ONE <NOUN>. <COUNT> HEADLINES.)

Scripted pipeline behind the `headlines-video` skill (`plugins/litmus/skills/headlines-video/SKILL.md`).
Claude writes `production.json`; `run.py` does the rest: check_production.py, capture.mjs (+ video.css),
voice.py, plan.py, render.mjs (+ stage.html), checks.py, review.py. Tests: `python3 -B -m unittest test_headlines`.
Proof: `examples/g20-2026-12-16.json` regenerates the G20 v4 cut (same 106-beat grid, same voice placement,
mix identical to v4) inside the TikTok safe box.
