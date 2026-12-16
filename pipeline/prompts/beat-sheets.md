# Beat sheets for the "one story, many headlines" family (locked 2026-12-16, Max)

Max 2026-12-16: the Deep Dive is John Oliver in print; the video is that show told as a STORY, interesting and easy to
follow, with no jargon or minutiae unless the minutiae are what matter. Heat, played down, and framing appear only where
they move the story. Every sheet follows the John Oliver beats: I know this / I didn't know that / that's crazy.
Every episode fills the slots; it does not invent a shape. Words and numbers come from the final Deep Dive package.

Common rules (all sheets):
- **Music first (Max 2026-12-16 9:52 AM, standing, every video):** the theme bed plays alone for TWO beats
  (1.32 s on the Straight bed's grid; Max 2026-12-16 10:27 AM: one beat read as no lead, "a couple of beats of music and then he talks") before the first voice word, "that dun dun dun dun and then talking". The first
  word lands on a beat. Keep it in the first slot's timing (hook voice starts at 1.32 s or later, never at 0 s) and mix
  the bed from file 0 as always; never edit the music. story_vo.py FIRST_LEAD (2 beats) and story_mix.py enforce it; story_mix refuses a mix whose first word starts before 1.3 s.
- **Safe box (Max 2026-12-16, measured TikTok overlays, standing, every vertical format):** every word a viewer must read
  sits inside x 60-860, y 270-1500 (`pipeline/analysis/safe-areas/profiles.json` house_box). TikTok's search bar covers
  y 140-250, its like/comment/share column x 880+ from y 725 to 1690, its account name and caption y 1530-1690, and the
  phone crops ~47 px each side. Every layout gate reads the box from that file (`tools/safe_box.mjs`, `safe_box.py`):
  precheck.mjs, check_short.py item 17, intro_render.mjs, focus_end_render.mjs, story_video.mjs, seven_video.mjs,
  thumb_card.mjs (layout headlines, an opening frame), dash-qa.mjs. A frame outside it fails the run; never widen the box
  to pass, shorten the text or fix the card.
- Open on one question (or the collision of the two extreme headlines); the last voice line answers it and is the
  most interesting line in the video, never a detail or a hedge.
- "If you only read <A>, you'd know this. Read these others, you'd know this. That's the full story." is ONE combined
  beat, not one beat per outlet. A is the outlet whose own text carries the fewest of the story's facts.
- **Narrate, never list (Max 2026-12-16 8:56 AM).** Heat, reports, scored and telling need no explaining: viewers
  understand them. The failure to avoid is a list of details (numbers, readings, minutiae) in place of a story. We take
  all the numbers and readings and turn them into something understandable and interesting that gives the viewer a
  deeper perspective on the news and a better read on what the news is trying to do with them, to them. Every number
  must earn its place by moving the story; the rest stays on the page. Never voice build-internal labels (chip, mark,
  "iyor box", section ids, fact-map).
- A chip or label is voiced whole, exactly as on screen (see Voice and chips in seven-headlines.md).
- Title number counts outlets (one headline each) in the final package. Wording gate: ruling_lint PASS before voicing
  and before every render.
- Nothing builds until the Deep Dive is final and Max has approved it. Outline text goes to Max before any still.

## Sheet A: Headlines Short (TikTok/Shorts, 50-60 s, 1080x1920, anchor voice)

BUILT BY SCRIPT (Max approved 2026-12-16): write one production.json and run `pipeline/headlines/run.py`; the
skill is `plugins/litmus/skills/headlines-video/SKILL.md`. Do not hand-build a stage for this sheet.
| Slot | Time | Content |
|---|---|---|
| A1 Hook | 0-3 s | The two extreme headlines collide, voice: "One <noun>. <N> headlines." |
| A2 I know this | 3-12 s | "If you only read <A>..." what A alone leaves you thinking, A's own words |
| A3 I didn't know that | 12-38 s | One card fills in; each added fact lands with the outlets that carried it lit; at most 4 facts |
| A4 That's crazy | 38-52 s | The reveal: the full story in one line, then "only X of N told you both" |
| A5 Loop | 52-55 s | Back to the hook picture; URL in caption only |

## Sheet B: Deep Dive video (widescreen or vertical, 2-3 min, anchor voice)
Follows the Deep Dive page in order, each page section is one beat, same graphics (`?only=<section>`).
| Slot | Content |
|---|---|
| B1 Hook | The question the page opens with, the two headlines that collide |
| B2 I know this | What the day's biggest headline tells you (page "the hottest headlines") |
| B3 The two tellings | "If you only read A / the others" with the page's card graphic |
| B4 The night/day in order | Timeline, with the one reveal held back for B5 |
| B5 That's crazy | The reveal (photo, quote, or document), shown whole |
| B6 How far it went | Only if it moves the story: the verb ladder or the count of who carried what |
| B7 The answer | The full story in one line, the most interesting thing the comparison shows |
| B8 End | Question answered, litmusreport.com |

## Sheet C: Teaser cut (20-30 s, vertical, no heat or counts)
| Slot | Time | Content |
|---|---|---|
| C1 | 0-3 s | Hook collision, "One <noun>. <N> headlines." |
| C2 | 3-18 s | "If you only read A you'd know X. The others knew Y." One card, one reveal |
| C3 | 18-25 s | The one line that answers it, then loop |
Use when the day's package supports only one clean reveal or when the Deep Dive video is not yet approved.
