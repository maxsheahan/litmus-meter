# pipeline/: the always-on LITMUS Shorts pipeline

Two Claude Code cloud routines run from this folder (Max, 2026-12-03/04; rulings in the LITMUS hub, "Always-on Shorts pipeline"):

- **Scout** (`prompts/scout.md`): finds one filmed exchange from today's or yesterday's news (hearings, briefings, TV news interviews) on the source's own player, writes one pitch as a GitHub issue with the label `pitch`.
- **Producer** (`prompts/producer.md`): turns a pitch into a Short with the written Shorts workflow (kind A), gates it, and uploads it PRIVATE.

- **Compilation Scout and Producer** (`prompts/scout-compilation.md`, `prompts/producer-compilation.md`; Max, 2026-12-10: "let's build the compilation producer"): the four ruled formats that are not a single exchange (same question many answers, talking-point echo, then vs now, the weekly countdown). Each segment is built and gated as a kind A spec; `tools/compile_spec.py` joins them into one kind C spec and tape without scoring anything; `tools/mix-compilation.sh` mixes it with no narrator.

Here, not in a separate repo, because `tools/local-meter.mjs` runs this repo's `server/router.ts` and the render uses `scripts/shorts/render23.mjs` and `template-meter63.html`: one checkout per routine.

| Path | What |
|---|---|
| `setup.sh` | installs Playwright 1.49.1 + Chromium, the two fonts, whisper.cpp small.en, yt-dlp; writes a per-run random meter passcode into the gitignored `.dev.vars` |
| `tools/local-meter.mjs` | the meter's own request handler on 127.0.0.1 with the model call sent to `claude -p` (subscription, $0) |
| `tools/combine3.py` | three runs into one, strict counting rule (the Huang long-form's method) |
| `tools/verdict3.py` | three whole-answer verdicts, median kept |
| `tools/build_spec.py`, `cut_spec.py`, `spec_diff.py` | spec from the scores; the reference-diff gate (exit 0 or no render) |
| `scripts/shorts/template-meter66.html` | The Shorts template from 2026-12-10 (v65 stays for older specs): live call badge in a single answer clip, card page 2 headline equal to page 1's count, CALM / HOT unclipped; `check_short.py` item 7 lets a live badge return |
| `tools/add_marks.py`, `test_add_marks.py` | The underlines: writes `lines[].marks` (the meter's quoted words or the Producer's picks) timed from whisper word times; refuses a played down or played up line with none, words not in the caption, a sentence over half, over 25% in all (producer.md step 5a; Max, 2026-12-10: "Nothing looks underlined in those videos") |
| `tools/compile_spec.py`, `test_compile_spec.py` | N kind A specs and a manifest into one kind C spec (`clips[].seg`, `slates`, one `key` call per segment, `count_segs`, `env`) and `tape.mp4`; refuses a call the segment's readings do not carry |
| `tools/pick_focus.py`, `test_pick_focus.py` | Which meter reading the intro and end screens spotlight (lead plus up to two more, and the "Sounded calm" heat pairing on a cool duck or played-down lead) from built specs and the format; writes `spec.focus` with `--write`. The full dashboard is drawn either way (Max 2026-12-10). Never scores |
| `tools/focus_end.py`, `tools/focus_end_render.mjs`, `cards/focus-end.html`, `test_focus_end.py` | The spotlight end screen (Max 2026-12-10/11): only the beats `pick_focus.py` chose, lead first, with the "Sounded calm" pairing; every hit on the music's half-beat grid, fitted from the variant that plays under the end (the music is never edited). `focus_end.py` writes the data (`--bg` last footage frame); the renderer writes a silent mp4 and its hit times. Producer step 7c (2026-12-11) |
| `tools/intro_render.mjs`, `cards/intro-dta.html`, `cards/intro-pivot.html`, `cards/intro-many.html`, `intro-countdown.html`, `intro-thennow.html`, `intro-echo.html`, `intro-headtohead.html` | The animated on-beat intro that opens every kind A Short (Max 2026-12-10, take B: hits on the Straight bed's 91 BPM grid; the bed starts at file 0; the music is never edited). did-they-answer shows the question word for word; pivot shows what was asked and what the answer turned to; the compilation cards (same-question, countdown, then-vs-now, echo; head-to-head ready, no Producer yet) take their names, quotes and counts from data. Gate: page error or a box outside the Shorts safe box (60..888, 230..1500). producer.md step 7b, producer-compilation.md step 7 |
| `prompts/deep-dive-video.md`, `cards/story-deepdive.html`, `tools/story_data.py`, `story_video.mjs`, `story_vo.py`, `story_mix.py`, `portraits.py`, `test_story_data.py` | The deep-dive video (Max 2026-12-12: "Every deep dive needs a video that covers it. Not just gotcha formats."; Cronkite and John Oliver; "Our anchor voice reads it", this format only). Built by the paper task (its step 7b) from the paper's own reading of the lead: what happened, how every outlet told it (heat), two headlines, the played-down pair, what comes next. No footage. Gates: numbers and names only from the story's own text, verbatim headlines and lines, safe box, loudness, sign-off tail |
| `tools/standing-read.mjs`, `tools/standing.py`, `test_standing.py`, `reference/method-F1.md` | The left-standing reading for the friendly-interview format (2026-12-13, Max: "the stuff where they agree is good too"): which checkable claims (number, cause, charge) the host lets stand before moving on. Three runs; code voids words not in the line or host words not in the host's next turn. Never says a claim is false. Producer step 4c |
| `tools/friendly_end.py`, `cards/end-friendly.html`, `cards/intro-friendly.html`, `test_friendly_end.py` | The friendly format's intro ("<host> asked <guest>:" + "Did anyone push back?") and end screen (Left standing N of M, then How she asked: the meter's majority call on the host's line), every hit on the half-beat grid; `focus_end_render.mjs` renders whichever card `end-data.json` names. Producer steps 7b, 7c |
| `tools/check_spotlight.py` | The machine check for what check_short.py does not model yet: intro, join and spotlight end (S1 to S7: length, order, the question on screen, the bed unshifted under the intro, end hits on music onsets, loudness, end_tail). Producer step 10b gate |
| `tools/mix_spotlight.py` | The mix for intro + body + spotlight end: Straight bed from file 0, the variant steady under the end screen, music only by default (Max 2026-12-11, narration off; `vo-dir` turns it on per format). From the Huang run's mix2.py, which passed check_short 31/37 where mix-throughout.sh's card section did not. Producer step 9 |
| `tools/end_tail.py` | End-card music gate; `none` mode for a Short with no narration (music still audible under the end card to the end) |
| `tools/mix-compilation.sh` | one bed under a compilation, no narration; gate: music on the end card |
| `tools/precheck.mjs`, `precheck-worst.mjs`, `stills.mjs` | layout gates and contact sheets |
| `tools/open_card.mjs` | opening card from `cards/open-template.html` with the safe-box check |
| `tools/rms.py`, `levels.py` | measured cut points |
| `tools/gen_vo.py` | six narration lines, Anchorman voice, key from `ELEVENLABS_API_KEY` |
| `tools/mix-throughout.sh` | music bed throughout, rating variant at the card |
| `tools/upload_youtube.py` | YouTube Data API upload, hard-coded PRIVATE |
| `reference/` | the public Huang spec (`spec-reference-v1.json`) and its narration lines |
| `music/` | Straight bed (bd9a4700), Downplaying (ff94f64e), Overplaying (d91b119f) |
| `examples/` | good one-shots and bad examples for picks and narration |

Secrets live in the claude.ai cloud environment "LITMUS Shorts", never in git, and the two that can spend or authenticate never enter the run's box:

- ElevenLabs key: a **network secret** on `api.elevenlabs.io` (header `xi-api-key`); the proxy adds it. Text to Speech only, 50,000 credits a month. Leave `ELEVENLABS_API_KEY` unset in the cloud.
- YouTube client secret: a **network secret** on `oauth2.googleapis.com` (HTTP Basic, client ID + secret); the proxy adds it to the token refresh. Leave `YT_CLIENT_SECRET` unset in the cloud.
- Environment variables: `YT_CLIENT_ID` and `YT_REFRESH_TOKEN` (LITMUS channel; scopes youtube.upload + youtube.readonly; useless without the client secret).

Outside the cloud, set all four as plain environment variables.
