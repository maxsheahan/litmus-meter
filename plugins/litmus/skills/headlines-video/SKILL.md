---
name: headlines-video
description: Build the LITMUS headlines video (opens on the story's spine hook, then Just the facts) from an approved Deep Dive. Claude writes one production.json and reviews the stills; scripts do everything else. Use after Max approves the day's Deep Dive and asks for its video.
---

# Headlines video (spine hook, then Just the facts)

**This is one of TWO videos per Deep Dive (Max 2026-12-21).** After it, build the 30-second cut from real on-camera
footage by `pipeline/prompts/deep-dive-30s.md`; `pipeline/tools/dd30_gate.py` must pass on paper and `--rendered`.
A Deep Dive with only this video is not done.

Deterministic by design (Max, 2026-12-16): Claude writes ONE file, `production.json`, runs ONE command, and looks at
the stills. Every other step is a script in `litmus-meter/pipeline/headlines/`, and each step stops the run when it
fails. Do not hand-edit the stage, timings or captures: change the production file and re-run.

## Before you start
- The day's Deep Dive is built AND Max has approved it (videos never build before that). If outlets were added after
  you started, re-read the final reporting package.
- Every word on screen comes from the page. Read the page's sections (`?only=what|belief|iyor|how|verbs|missed|build|heat`)
  before writing beats.

## 0. The "Just the facts" beat (Max 2026-12-17: "any video from here on out gets it")
The page's `justFacts` (who-is lines, then 3-5 sourced facts; written in the Deep Dive skill) is the first beat after the
title card: `id: "facts"`, one `quote` show item per line, word for word and in that order, each with an `out` cue so it
stays up (words/4 + 0.7 s). No headline, card or graphic before it. `check_production.py` fails the run when the beat is
missing or not first, when its cards are not the page's lines, or when the page has no valid block; `plan.py`/`rubric.py`
fail a plan whose first beat is not `facts`. Only the 12-17 veto video is exempt (`pipeline/tools/facts_block.py`).

## 1. Write production.json
Copy `pipeline/headlines/examples/g20-2026-12-16.json` (the shipped G20 v4 episode) and change it. Fields:
- `title`: `lines`, the spine hook in 2 or 3 short lines (3 to 16 characters each, the last drawn in orange) that name the person the Deep Dive's `spine` is about, e.g. `["Massie lost.", "His bill", "beat Trump."]` (Max 2026-12-18: "We want to start with the hook... force the Massie hook"). The title is per story and follows the spine; the fixed "One <noun>. <count> headlines." form (`noun`, `count`) is retired and only pieces dated before 2026-12-18 still use it. `check_production` fails a hook that names none of the page's people. Hook, then Just the facts, then everything else.
- `cold_open` (required, Max 2026-12-18): `{"clip": url, "start": s, "secs": 3-5, "label": text, "source": host}` from public footage (house.gov, senate.gov, whitehouse.gov, DVIDS; never YouTube or C-SPAN), `"whole": true` for a whole spoken announcement (up to 15 s), `still` + `quote` when no clip exists, or `{"skip": "<why>"}`. Leaving it out fails `run.py` at step 8.5; the theme then starts once, right after the clip.
- `loop` (required from 2026-12-24, Max 2026-12-23: "hooks and loops to keep people going"): `{"question": "b0", "answer": "b3", "holds": ["not discussed"], "held_fact": "<optional: the one page fact that is the answer, word for word>"}`. Asked by 12 s, answered after 55% of the video; the `holds` words appear nowhere before the answer beat. `held_fact` leaves the facts card and is quoted in the answer beat instead.
- `footage` (from 2026-12-24, Max: "we only have video at the beginning"): `{"<name>": {"clip": url or file, "url": "<https page it came from>", "start": s, "secs": s, "label": "Donald Trump, Dec. 22", "source": "White House", "caption": "<the speaker's whole line>", "focus": 0-1, "trim_bottom": 0-0.4}}` (`trim_bottom` cuts a network's burned-in banner off the picture, so it never fights our own name line; `crop: [w, h, x, y]` picks one person out of a wide shot; a tall crop fills the frame; a .jpg or .png `clip` is a photo that moves in slowly, a new picture for a line but not counted as footage). Used two ways, 3 or more times after the cold open:
  - a sound clip is a beat of its own: `{"id": "v1", "bite": "<name>", "line": "<the caption, word for word>"}` (1.5 to 12 s, no `show`); its own sound plays and is heard to the last word;
  - silent footage is a show item while the anchor talks: `{"v": "<name>", "in": cue, "out": cue, "from": 0}`; it covers the cards under it, so give the card its reading time before or after. `"band": true` makes it a moving strip across the top, above the facts card or a count, which stay readable.
  - none to be found: `footage_short: {"why", "tried": [3+ https pages]}`; the video ships with a FALLBACK line.
- `event` (required from 2026-12-19, Max 2026-12-18 on the Massie video: "too opaque ... It just said his bill"): `{"terms": ["veto override", "Epstein files"], "why": "takes two thirds of both the House and the Senate"}`. Every term is spoken in the hook or the facts beat, the why is spoken in the facts beat word for word, and the voice says "the bill" / "his bill" (law, measure) at most twice: name the thing. `check_production.plain_event_problems`.
- `page`: `{"date": "YYYY-MM-DD"}` builds the LIVE Deep Dive (needs a litmus-private checkout with `npm ci` done in
  litmus-client), or `{"html": "/path/page.html"}` for a page you already built.
- `rulings`: the episode's rulings.json, if it has one (standing rulings load automatically).
- `graphics`: each one is a page element, by `section` plus one of:
  `select` (+`index`), `card` (a headline card: outlet, heat = the report's score, headline verbatim with `*phrase*`
  marked), `clip` (`from`/`to` selectors; `chips` for a chip list), `factrow` (`label`, `rows` = fact labels that must
  ALL be true), or `of` + `rows` (a crop of another graphic by its child rows). `width`: 340 (big type) or 420.
- `beats`: `b0` is the hook: its line is the `title.lines` joined with spaces and nothing else; it shows the thumbnail design. The beat right after it is `facts` (section 0); from 12-18 it carries `who` (how many of its lines are who-is lines, = the page's justFacts.who) and stage.html draws the whole block as one dark Just the facts card. `people`: `[{name, photo, name_card: true}]` for every person named on screen.
  Each later beat has a `line` (what the anchor reads) and a `show` list. Items stack from the top of the safe box,
  in order, and re-flow when one enters or leaves (`center: true` centres a lone item):
  - `{"g": name, "in": cue, "out": cue, "hl": [{"p": phrase | "chip": text, "on": cue, "kind": "u"|"box"|"ring"}]}`
  - `{"g": factrow, "in": cue, "fill": cue, "count": cue}` (the line must say the count, e.g. "eight of twenty-six")
  - `{"strip": "short orange band"}`, `{"quote": "the page's words, verbatim"}`
  - Cue = `word[#n][+/-secs]` in that beat's line (the n-th word starting with it), or `start`, `end`, `vs`.
- `closing` (fixed closing beat, on the LAST content beat): `pull_quote` (big quote, verbatim), `payoff` (1-4 lines in
  title type, the hard cut lands on `in`; `hot` = the orange line), `echo` (the answering quote under it).
- `played_down`: `{"n": 14, "of": 31}`, required, must equal the page's own count (`dd.playedDown` or "N of M ... played it down" in its body). A beat's line says "fourteen of thirty-one ... played it down" and shows a strip/quote "14 of 31 ...". The run stops if the page carries no count: fix the page (Max 2026-12-17, "why no played-down line"), never invent it in the video. `{"waived": reason}` is only for old pages and fails against a page that has a count.
- `tiktok_caption`: required `{text, hashtags[3-5]}`; text is the hook line Max pastes into TikTok and must carry litmusreport.com. check_production stops the run without it; review.py writes `caption.txt` and shows it with a copy button on the review page (Max 2026-12-17).
- `signoff.line`: required, and must say "litmus report dot com" (the narrator always ends on it, over the outro).
- `thumbnail.cards`: 1-3 headline cards (verbatim, heat = report score). Optional `thumbnail.hook`: one orange strip under
  the cards (at most 44 characters; Max 2026-12-17, e.g. "Not one of them mentions survivors"). It is a punchline (Max 2026-12-18, `punchline_gate.mjs`): a quoted line from a report or a flagged hook (`thumbnail.punch: {kind: hook, why}`), never a summary like "How outlets covered it". The opening frame IS this thumbnail.

Story rules that still need judgment (yours): the question-open / answer-close spine; "if you only read X you'd think
Y; read the others and you'd know Z"; narrate, never list; a number is voiced only if it moves the story; one reveal;
end on the most interesting line, never minutiae.

## 2. Run it
```
cd litmus-meter/pipeline/headlines
python3 run.py <production.json> --work <local dir> --review /mnt/project-files/<episode>/
```
Steps: 1 check file, 2 page + check against the page (count = outlets, headlines/heat/phrases/quotes word for word,
fact counts said), 3 capture graphics (video.css), 4 voice (cached by text: unchanged lines are never re-billed;
`voice.py ... --dry` shows what would bill), 5-6 beat grid + closing + sign-off, 7 render (thumbnail via
thumb_card, safe-box check at every settled moment), 8 mix + checks, 9 review page. Re-run from a step with `--from N`.

## 3. Grade against the rubric, review, then wait
- Grade the cut with `rubric.md` (30 rows; A+ = 60/60, A = 55+ with no zero) and put the table in the review reply. A Deep Dive video
  needs the A+: `grade.py new <final.mp4>`, score every row, `grade.py check <final.mp4>` exits 0. Fix the low rows in
  production.json and re-run before anything goes to Max.
- Look at every still in `<work>/stills/` (title, each graphic, payoff, sign-off, loop). Fix problems in
  production.json, never in the scripts' output.
- Hand the review folder (`index.html`, `cut-720.mp4`, `thumb.jpg`) to the coordinator to publish for Max.
- Upload only on Max's word. Upload the video from `<work>/final.mp4` and the thumbnail from `<work>/thumb.jpg`, a
  LOCAL path: the shared folder rewrites JPEG bytes and the thumbnail stamp then fails.

## What the scripts enforce (do not work around them)
- Title form and count; the voiced litmusreport.com sign-off; Max's wording rulings; the "Just the facts" beat first (step 0).
- Two beats (1.32 s) of the theme before the first word; every segment on the 91 BPM grid; the file ends 1.5-2.2 s
  after the last word, on a beat.
- Everything inside the LITMUS safe box x 60-860, y 270-1500 (measured TikTok overlays); graphics 800 wide; captions
  y 1330-1490; the stack ends by y 1310 (a beat that needs more is drawn up to 10% smaller, else it fails).
- Captions (Max 2026-12-19, "better subtitles"): the dash2 style for the narrator. Two lines in sentence case that fill
  (the page turns only when the next word will not fit), each word shows when the anchor says it, punctuation kept.
  `plan.captions` times every word; `stage.html` `capPages` pages them in the real box. Never the old 4-word all-caps chunks.
- Quotes, pull quotes, echoes and strips stay up words/4 + 0.7 s (floor 1.6 s); intro hold >= 1.3 s, payoff of 2+ lines,
  outro card >= 3 s; >= 3 headline cards with a heat spread of 1.5+; 90 s at most (plan.py, `rubric.py`).
- No screen under 18% of the safe box for over 1 s; the file is 1080x1920 (checks.py).
- Polish (productions from 2026-12-18, `polish.py`): captures at 2x+ their box, the dark Just the facts card, no more than 2 new elements per second, 0.5 s between hook and facts, one theme onset, every named person with a face and name card (`people` in production.json: name, photo, name_card), TikTok cover inside y 240-1680. Weak captures become our own chips.
- No blank frame, nothing frozen over 3 s (target 2.4), -14..-15 LUFS, opening frame = thumbnail.
- Lively format (Max 2026-12-23, productions from 12-24; `lively.py`, `footage.py`): the open question and late answer, footage 3+
  times (one with its own sound, one in the second half, gaps 20 s at most), no picture over 6 s (facts screen 7.5 s), sound clips
  heard to the last word, theme 8-16 dB under the voice and at most 6 dB under it in the gaps (`story_mix.py`), the last frames back on the opening shot
  (`cold_open.py`), nothing over the captions or the end-screen bars (`render.mjs`), and no voice take that starts or ends
  mid-word (`voice.py` re-records it).
- Massie lessons (Max 2026-12-18, productions from 2026-12-19; each fails the run, never edit the gate):
  - **Question early:** the first beat after the facts that ends in "?" is the spine question. Its first word lands by 40 s of the finished video (the cold open counts), before the headline cards, and the card beat is voiced in 16 s or less. Checked at plan.py, before render (`polish.spine_problems`).
  - **Balanced hot cards:** when 2+ hot cards (heat 3.5+) show, in the video or on the thumbnail, at least one is left or center-left and one is right or center-right. The only exception is a page with no hot report from that side. Leans come from litmus-private `curated/outlets.json`. Checked at run.py step 2 (`check_production.balance_problems`).
  - **Hot and calm cards that hold up (Max 2026-12-23, productions from 12-24):** a word marked on one card never sits unmarked in another card on screen, and a calm example (heat 2.0 or under) is not about weapons, war or killing while the page has a calm report that is not. The failure names calm reports that fit. Checked at run.py step 2 (`check_production.pair_problems`), for the full video, the 30-second cut and the thumbnail.
  - **Franchise thumbnail:** the spine hook on top (title.lines), with `thumbnail.hook` exactly "One story. N reports.", where N is the page's report count (`thumb_franchise_problems`).
  - **Tall captures:** a graphic taller than the safe box (1230 px) fails at plan.py. Show a count as strips plus one page quote, not a long fact-row capture.
  - **Counts match the page:** every "N of M" (M 10+) in a strip or a voice line is printed as "N of M" on the rendered page; anything else is a recount and fails step 2 (`count_problems`).
  - **Closing cues:** in the closing beat, every `in` cue (items and pull quote) names a word spoken before the payoff word (plan.py).
  - Already gated: quotes, highlights, stats, pull quotes and echoes word for word from the page (step 2); name the event plainly, "the bill" at most twice (`event`, PR 161); re-renders redraw only changed pieces (PR 159); the cold open always goes on the fresh cut (PR 160).

## Punctuation (Max 2026-12-17)
"For future videos, we need accurate punctuation. Periods, question marks, all that stuff." `rubric.lint_production` (run by plan.py before any render) fails a beat line or the sign-off that does not end in . ? or !, or that opens like a question and ends in a period (`pipeline/tools/punct.py`).


**Title, caption line 1 and description line 2 are punchlines too (Max 2026-12-18: "titles, thumbnails and descriptions should use the speaker's actual punchy language").** Same gate as the thumbnail (`pipeline/tools/punchline_gate.mjs --package`, via `punch_text.py`): a quoted span of 3+ words word for word from `package.json` `transcript`, or a flagged hook (`punch.<field>`), never a summary. `upload_youtube.py`, `caption_txt.py`, `social_text.py` and rubric rows 13 and 14 refuse without it. Tests: `pipeline/tools/test_punch_text.py`.
