# The Deep Dive's 30-second cut (Step C of deep-dive-video.md; required, every Deep Dive)

Every Deep Dive ships TWO videos: the full one (Steps A-B) and this 30-second TikTok/Shorts cut. Max 2026-12-20
9:45 PM PT: every Deep Dive gets "the full one plus a 30-second cut": hot quote at 0:00, one played-down count,
ends on a question, graded A+ on paper before render. Max 2026-12-21 7:44 AM PT, after the 6:30 AM task built only
the full video (the rule was a memory note, not a step) and after an ffmpeg trim of the card video: "Fuck then make
the A+. This is the tenth time you've flaked on something like this." Then: "two deep dives. The full one and a 30
second A++++ one."

Max 2026-12-21 7:54 AM PT on the first "A+" cut, which was graded only on paper and spliced narrator lines out of
the full video: "This is terrible. It just jumps in there. The narrator." / "how did this get to be an A+?" So the
RENDER is graded too: narration voiced fresh for the cut, music crossfaded at every cut point, no abrupt jump at any
cut point, and a render grade from stills plus a transcript of the render.

## Before anything else: the one-shot and the anti-patterns (Max 2026-12-21 8:23 AM PT)

Read `pipeline/examples/dd30-good.md` (the house-style Cuba cut, every beat timed, and why each works) and
`pipeline/examples/dd30-bad.md` (D1-D9: the trim, the spliced narrator, the default-font renderer, the dropped key
detail, the two counts, heat before framing, the silent title, the footage hunt, the redesign) before step 1. Max:
"One shot this ... and then use the others as anti-patterns." The plan's `anti_patterns` names every D id with one
line on how this cut avoids it; `dd30_gate.py` fails the plan if one is missing. Build the beats Max agreed; never
redesign the format mid-thread (D9).

The gate is `pipeline/tools/dd30_gate.py`. The run is not finished, and the final message may not say "ready",
until it exits 0 twice: on paper before render, and with `--rendered` after.

## The template: eight beats, in this order (Max 2026-12-21, gate `dd30_gate.BEATS`)

Max 7:59 AM PT: "The narrator needs to frame what he's doing before he just says who was running hot." 8:02 AM:
"Our version with the framing is better. That needs to be the new version." The 12-21 Cuba cut is the worked example:
`pipeline/examples/dd30-good.md` (every line, measured from the house render) and
`pipeline/examples/dd30/2026-12-21-cuba.plan.json` (its plan).
Copy the shape, never the words.

| # | Beat (`beats[].id`) | What it carries | 12-21 example |
|---|---|---|---|
| 0 | `setup` (posts only) | when the hot quotes are POSTS, not someone on camera (`cold_open.kind: "posts"`): ONE voiced line naming who, what, when, where, why, at most 25 words, before the posts (Max 12-21 9:57 AM: "we gotta film it before the Twitter things about what the hell's happening. Who, what, when, where, why.") | (Easter: what the Legislature did, when, and why people noticed) |
| 1 | `cold_open` (every quoted person NAMED ALOUD by the anchor, `speakers`; Max 12-21: "You gotta name these people too") | real on-camera hot quotes at 0:00 (`"footage": true`), lower third with name, date, source; the clip ends AFTER the speaker's last word (Max 12-22: "we cut off the cold open before she says stand"; `dd30_gate --rendered` hears the opening and fails a line not heard in full) | Trump "there are some that are going to topple", then Díaz-Canel "hell on earth for any invader" |
| 2 | `title` | the spine question, READ ALOUD by the anchor (`"voiced": true`), the music bed starts under it | TRUMP AND CUBA: WAR, OR A DEAL? (anchor: "Trump and Cuba: war, or a deal?") |
| 3 | `framing` | the narrator says what Litmus did, with the page's N, BEFORE any heat card | "Litmus read 30 reports on this story." |
| 4 | `heat_cards` | hot AND calm headline cards from the left AND the right, page heat scores; no word marked on one card sits unmarked in another, and the calm one sounds calm (`check_production.pair_problems`) | ZeroHedge 3.5 hot, Truthout 3.5 hot, The Hill 1.0 calm |
| 5 | `left_out` | the fact the coverage left out, attributed (`source`) | "The same week, Cuba pardoned 709 prisoners." |
| 6 | `reveal` | "X of N", the same count the page prints (`count.text`) | "Only three of thirty mention the release." |
| 7 | `payoff` | answers the question, in title type (`"style": "title"`), carrying the key detail attributed (`key_detail`, the one Max names if he named one) | MOST REPORTS: INVASION. NEWSWEEK: U.S. + VATICAN DEAL. (`key_detail`: "Vatican") |
| 8 | `close` | the question plus litmusreport.com | "So is this war, or a deal? litmusreport.com" |

**Rendered by the Deep Dive's own renderer** (Max 12-21 8:03 AM PT on the PIL/ffmpeg cut: "This looks different than
most of our videos. The captions look different."): write `cut30/production.json` in the headlines format and run
`python3 pipeline/headlines/run.py $R/cut30/production.json --work $R/cut30/work --review $R/cut30/review --fonts $F`
(stage.html, Archivo/Newsreader/Instrument Sans, capPages captions). `production.renderer` is
`"pipeline/headlines/run.py"`; `--rendered` fails without `cut30/work/plan.json` and `cut30/work/final.mp4`. Never draw
frames with PIL or a one-off ffmpeg script. The 12-21 example's beats and words are the template; its look is not.

Production (`production` in the plan): fresh narration voiced for the cut, ONE music bed from the title on
(`music_beds: 1`), the Deep Dive's 2-line word-by-word captions (`captions: true`), the lower half filled during
the cards (`lower_half: "filled"`). The gate fails a framing line whose "N reports" differs from the reveal's "of N"
(12-21 first draft said 29 while the reveal said 3 of 30). Footage that worked from the cloud box: Fox article pages
carry a `vod.foxnews.com` main.mp4; an X video comes through `api.fxtwitter.com/status/<id>` (cdn.syndication is
Forbidden); Spanish needs whisper `ggml-base.bin` (small.en is English only). Try these before reporting a block.

## What A+ means (every row, `dd30_gate.RUBRIC`)
1. **Hot quote at 0:00, on camera.** The hottest line a named person said on camera about the story, a whole sentence,
   cut on silence, first frame of the video. Real footage of that person saying it, never our narrator, never a still
   with a quote, never a trim of our own card video (Max 12-20 on the first trim: "short but not interesting").
2. **Real footage** carries the cut: one clash or moment on camera (senator vs. secretary, heckler, press gaggle).
   Whole question and whole answer, punchline last, hard cut.
3. **30 seconds at most**, a hard cap (gate: 20-30 s; Max 12-21 9:57 AM: "We gotta keep the 30-second cap too").
4. **One played-down count**, copied from the cards page word for word as the page counts it ("3 of 30 reports
   told you about the 709 prisoners"), never recounted. The gate checks the "n of N" is printed on the page.
5. **Ends on a question** that names the people and splits the room both ways ("Biden's fault, or Lutnick's?").
6. Searchable names on screen and in the caption; concrete words (no "it", "his bill"); no insider acronyms
   (Max 12-19, washington-glossary).
7. `av_sync.py` PASS on every segment against the whole source (lesson 2026-12-20).
8. Fair: the other side is heard or named.
9. Safe box (x 60-860, y 270-1500), captions in the dash2 style, source credit on screen, source audio only, no
   music edits. TikTok cover `cut30/tiktok-cover.jpg`: 1080x1440 (3:4), drawn ONLY by
   `python3 pipeline/tools/tiktok_cover.py render cut30/cover.json cut30/tiktok-cover.jpg` (face at the fixed size,
   NAME · SOURCE line, the speaker's words, the question; a Deep Dive cut adds `"tag": "Daily Deep Dive"`, Max 12-21). cover.json carries `said` (the full sentence; quote must be word for word). It must look nothing like the full video's cover (number layout, drawn by render.mjs): `dd30_gate.py --rendered` runs `tiktok_cover.py pair` (Max 12-22). One-shot, layouts and anti-patterns: `pipeline/examples/tiktok-cover.md`.
   `dd30_gate.py --rendered` runs `tiktok_cover.py check` and fails a 9:16, hand-made or off-spec cover.

## Steps (in the same scheduled run, after Step B; built HELD like the full video, nothing posts)
1. **Find the footage first.** From the cards page's people and the story, find the on-camera moment (official
   sites first: house.gov, senate.gov, whitehouse.gov, DVIDS; then the outlets' own players). Download the WHOLE
   source (picture and sound from 0), never `--download-sections`.
2. **If a key clip cannot be downloaded, stop and say so before rendering.** Write `"blocked": {"clip", "why"}` in
   the plan; the gate exits 2 and the final message's first line is
   `ALERT Deep Dive 30-second cut <date>: <clip> could not be downloaded (<why>)`. Never swap in a weaker version
   silently. A trim of the full video is allowed ONLY as a labeled fallback (`"fallback": "trim"`, gate exits 2) and
   only when the message says up front: `FALLBACK, not A+: 30-second cut is a trim of the full video because <why>`.
3. **Write `$R/cut30/plan.json`** and grade it A+ on paper:
   ```json
   {"hot_quote": {"text": "<verbatim>", "speaker": "<full name>"},
    "segments": [{"source": "<whole downloaded file>", "url": "<page it came from>", "start": 12.0, "end": 15.0,
                  "hot_quote": true}, {"source": "...", "url": "...", "start": 40.0, "end": 62.0}],
    "beats": [{"id": "cold_open", "footage": true}, {"id": "title", "text": "...?", "voiced": true},
              {"id": "framing", "line": "Litmus read <N> reports on this story."},
              {"id": "heat_cards", "cards": [{"outlet", "lean", "heat", "headline"}, ...]},
              {"id": "left_out", "text", "source"}, {"id": "reveal", "text": "<X of N>"},
              {"id": "payoff", "text", "style": "title", "key_detail": "<words in text>"},
              {"id": "close", "text": "<question>? litmusreport.com"}],
    "anti_patterns": {"D1": "<how this cut avoids it>", "...": "...", "D9": "..."},
    "production": {"music_beds": 1, "captions": true, "lower_half": "filled"},
    "count": {"text": "<the page's n of N line, verbatim>"},
    "question": "<the closing question>?",
    "seconds": 29.0,
    "music": {"crossfade_s": 0.3},
    "caption": "<quote>. <who, what>. <count>. <question> litmusreport.com #Names",
    "grade": {"letter": "A+", "items": {"hot_quote_at_0": true, "real_footage": true, "length": true,
              "one_clash": true, "whole_lines": true, "count_from_page": true, "question_end": true,
              "names": true, "concrete": true, "av_sync": true, "fair": true}}}
   ```
   `python3 pipeline/tools/dd30_gate.py $R --page <litmus-private>/litmus-client/src/components/deepdive/data/<date>.json`
   must exit 0 before any render. A row you cannot honestly mark true is a FAIL: fix the plan, never the gate.
4. **Narration, if any, is voiced FRESH for the cut** in the anchor voice (ElevenLabs), written to lead in from the
   clip before it, and saved under `$R/cut30/` (segment `{"kind": "narration", "text", "vo": "cut30/vo-N.mp3",
   "secs", "voiced_for_cut": true}`). Never splice narrator lines out of the full video's mix: they start and stop
   mid-thought and the bed under them jumps. **Music:** set `"music": {"crossfade_s": 0.3}` (>= 0.25) and crossfade
   the bed at every cut point, or `"bed": false` for source audio only. Cut footage on silence.
   **Render once**: cut each segment from the whole file (picture and sound at the same `-ss`), `av_sync.py` on
   each (write `"av_sync": "PASS"` into its segment), vertical layout, captions, end text (count, then question,
   then litmusreport.com), one encode. Save `$R/cut30/cut-1080.mp4`, `cut-720.mp4` (faststart),
   `tiktok-cover.jpg` (from `cut30/cover.json` via `tiktok_cover.py render`, see rule 9), `caption.txt` (carries the count and the question). Look at stills at 0, 3, mid, end.
5. **Grade the render, not the plan.** Watch it: stills at 0 s, at every cut point and at the end; transcribe the
   render (whisper) to `cut30/transcript.txt`; listen at every cut point for a voice or bed that jumps in. Write
   `"render_grade": {"letter": "A+", "stills": [...], "transcript": "cut30/transcript.txt", "abrupt_starts": []}`.
   Any abrupt start is a re-cut, never an A+.
   `python3 pipeline/tools/dd30_gate.py $R --page <same> --rendered` must exit 0 (it also measures the render: a level
   step over 15 dB within 50 ms at any cut point fails). Copy the four files to
   `/mnt/project-files/deep-dive-<date>/tiktok-30s/` when that folder exists, commit `cut30/` (no mp4 over 50 MB)
   with the run folder.
6. The final message names BOTH videos: the full one and "30-second cut: <s> s, opens on <speaker> '<quote>'".
