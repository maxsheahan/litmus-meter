# pipeline/: the always-on LITMUS Shorts pipeline

Two Claude Code cloud routines run from this folder (Max, 2026-12-03/04; rulings in the LITMUS hub, "Always-on Shorts pipeline"):

- **Scout** (`prompts/scout.md`): finds one filmed exchange from today's or yesterday's news on an official player, writes one pitch as a GitHub issue with the label `pitch`.
- **Producer** (`prompts/producer.md`): turns a pitch into a Short with the written Shorts workflow (kind A), gates it, and uploads it PRIVATE.

Here, not in a separate repo, because `tools/local-meter.mjs` runs this repo's `server/router.ts` and the render uses `scripts/shorts/render19.mjs` and `template-meter19.html`: one checkout per routine.

| Path | What |
|---|---|
| `setup.sh` | installs Playwright 1.49.1 + Chromium, the two fonts, whisper.cpp small.en, yt-dlp; writes a per-run random meter passcode into the gitignored `.dev.vars` |
| `tools/local-meter.mjs` | the meter's own request handler on 127.0.0.1 with the model call sent to `claude -p` (subscription, $0) |
| `tools/combine3.py` | three runs into one, strict counting rule (the Huang long-form's method) |
| `tools/verdict3.py` | three whole-answer verdicts, median kept |
| `tools/build_spec.py`, `cut_spec.py`, `spec_diff.py` | spec from the scores; the reference-diff gate (exit 0 or no render) |
| `tools/precheck.mjs`, `precheck-worst.mjs`, `stills.mjs` | layout gates and contact sheets |
| `tools/open_card.mjs` | opening card from `cards/open-template.html` with the safe-box check |
| `tools/rms.py`, `levels.py` | measured cut points |
| `tools/gen_vo.py` | six narration lines, Anchorman voice, key from `ELEVENLABS_API_KEY` |
| `tools/mix-throughout.sh` | music bed throughout, rating variant at the card |
| `tools/upload_youtube.py` | YouTube Data API upload, hard-coded PRIVATE |
| `reference/` | the public Huang spec (`spec-reference-v1.json`) and its narration lines |
| `music/` | Straight bed (bd9a4700), Downplaying (ff94f64e), Overplaying (d91b119f) |
| `examples/` | good one-shots and bad examples for picks and narration |

Secrets live in the routine environment, never in git: `ELEVENLABS_API_KEY` (monthly cap set on the key), `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
