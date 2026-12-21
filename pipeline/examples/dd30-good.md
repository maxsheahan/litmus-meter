# Deep Dive 30-second cut: the one-shot

Max 2026-12-21 8:23 AM PT, after the house-style Cuba cut: "Alright, excellent. One shot this. Do we have a skill for
these 30-second videos? If not, make one shot this and then use the others as anti-patterns." Read this file and
`dd30-bad.md` before step 1 of `pipeline/prompts/deep-dive-30s.md`. Copy the SHAPE, the order, the pacing and the
look. Never copy the words: every line comes from that day's cards page.

The files: `/mnt/project-files/deep-dive-2026-12-21/tiktok-30s-house/` (cut-1080.mp4, cut-720.mp4, caption.txt,
cover.jpg, stills.jpg). Plan in the gate's shape: `pipeline/examples/dd30/2026-12-21-cuba.plan.json`. Every line below
was measured from cut-720.mp4 (faster-whisper word times for the voice, ffmpeg scene cuts for the picture, both
about +/- 0.3 s), not taken from a plan.

**The cover is the exception:** that cut's `cover.jpg` is anti-pattern C3 (a card shrunk into 9:16). Every cut's TikTok
cover is `cut30/tiktok-cover.jpg` from `pipeline/tools/tiktok_cover.py` (1080x1440): `pipeline/examples/tiktok-cover.md`.

## G1. Trump and Cuba: war, or a deal? (12-21, 34.7 s, held)

Story: Trump said some regimes "are going to topple"; Cuba's president vowed "hell on earth for any invader"; the same
week Cuba pardoned 709 prisoners, which Newsweek says the U.S. and the Vatican brokered. Cards page: litmus-private
PR 298, `data/2026-12-21.json`.

| t (s) | Beat | Picture | Sound |
|---|---|---|---|
| 0.0-2.9 | 1 cold open | Trump on camera (Fox News vod main.mp4, 25.7-28.6 of the whole file). Quote box top: "there are some that are going to topple". Lower third: "Donald Trump, Dec. 18 / Footage: Fox News" | Trump's own voice |
| 2.9-6.7 | 1 cold open | Díaz-Canel on camera (Cuban state TV via X post 2134392677181313080, 13.1-16.9, fetched through api.fxtwitter.com). Quote box "hell on earth for any invader". Lower third "Miguel Diaz-Canel, Dec. 19 / Cuba's parliament · Cuban state TV" | his own voice, state TV subtitles burned in |
| 6.7-10.1 | 2 title | TRUMP AND CUBA: WAR, OR A DEAL? in title type; the one music bed starts here | anchor reads the title: "Trump and Cuba: war, or a deal?" (Max 8:19 AM: "have the narrator say whatever the opening screen is") |
| 10.1-12.7 | 3 framing | HOW HOT IT RAN + heat strip "29 of 30 reports scored, 1.0 to 3.5: 9 Calm, 12 Grounded, 5 Mixed, 3 Hot" | "Litmus read 30 reports on this story." |
| 12.7-17.3 | 4 heat cards | three page headlines land one by one as each is named, page scores, the read's underline: ZeroHedge 3.5 RUNNING HOT ("...As Havana **Sweats**"), Truthout 3.5 RUNNING HOT ("Report: Trump Admin Conducting "**High-Level**" Planning for Cuba Military Operation"), The Hill 1.0 CALM ("GOP rep on potential US operations in Cuba: 'I'll leave that to Marco Rubio'"); heat strip stays above | "ZeroHedge ran hot. Truthout too. The Hill stayed calm." |
| 17.3-20.9 | 5 left out | WHAT THE COVERAGE OBSCURED: "Cuba pardoned 709 prisoners, and Pope Leo welcomed it Dec. 20." | "The same week, Cuba pardoned 709 prisoners." |
| 20.9-23.9 | 6 reveal | 3 OF 30 / mention the release of the prisoners / TRUTHOUT · NEW YORK POST · NEWSWEEK | "Only three of thirty mention the release." |
| 23.9-29.4 | 7 payoff | MOST REPORTS: INVASION. NEWSWEEK: U.S. + VATICAN DEAL. (title type, the deal half in orange) | "Most reports: invasion. Newsweek: a deal brokered by the U.S. and the Vatican." |
| 29.4-34.7 | 8 close | WAR, OR A DEAL? + THE FULL STORY litmusreport.com | "So is this war, or a deal? litmusreport.com" |

Throughout: one music bed from the title on, crossfaded under the clips' own sound; the Deep Dive's 2-line
word-by-word captions (Newsreader in the dark box with the orange left bar); Archivo/Newsreader/Instrument Sans; the
teal ground and card shadows of the full video; the lower half filled during the cards. Rendered by the Deep Dive's
own renderer (stage.html), checked by a still side by side with the full video.

Caption (caption.txt): `Trump: "there are some that are going to topple." Cuba's president: "hell on earth for any
invader." The same week, Cuba pardoned 709 prisoners. Newsweek says the U.S. and the Vatican brokered it. Only 3 of 30
reports mention the release. War, or a deal? Full story: litmusreport.com` then `#Cuba #Trump #DiazCanel #PopeLeo`
and the footage credits.

### Why each beat works (Max's words where he gave them)
- **Real people at 0:00, both sides of the clash, each in his own voice.** The hot line is a whole phrase cut on
  silence, with name, date and source on screen. A trim of our own card video was "short but not interesting" (12-20).
- **The title is read aloud.** The viewer hears the spine question before any data. Max 8:19 AM: "have the narrator say whatever the opening screen is."
- **Framing before heat.** "The narrator needs to frame what he's doing before he just says who was running hot."
  (7:59 AM). The framing number is the page's N (30), the same N as the reveal.
- **Hot and calm, left and right, page scores, verbatim headlines.** The spread (3.5 vs 1.0) is the Litmus product in
  five seconds. Every headline is the page's, with the read's underline, not ours.
- **The left-out fact, then the count.** One count only, worded as the page prints it ("mention the release", not our
  paraphrase "told you").
- **The payoff carries Max's key detail, attributed.** "The U.S. and the Vatican brokering it. That's the key detail."
  (7:55 AM) and "the payoff is that the prisoner's release was organized by the Vatican in the U.S., not something an
  invading force would do" (7:56 AM). The payoff answers the title question with it.
- **Ends on the title's own question plus the address.** The loop closes on the words it opened with.
- **It looks like our videos.** Same renderer, fonts, captions and colors as the full Deep Dive (Max 8:03 AM on a cut
  that didn't: "This looks different than most of our videos. The captions look different.").

### What it would still lift
34.7 s is OVER the hard 30-second cap Max set at 9:57 AM (dd30-bad.md D11), because the title is now voiced. If a cut must come in under 30, tighten the cold open to
the quote words and the close's tail first; never drop the framing line, the key detail or the voiced title without
Max's word.

## G2. When the hot quotes are posts: setup line first (Max 12-21 9:57 AM PT)

On camera, the person speaking IS the context, so G1 opens on them at 0:00. Posts are not: "we gotta film it before
the Twitter things about what the hell's happening. Who, what, when, where, why." So a posts cut opens with one voiced
setup line, then the posts, then G1's beats unchanged, all inside 30 seconds. Shape, from the Minnesota Easter story
(the words come from that day's page, never from here):

| Beat | Picture | Voice (example shape) |
|---|---|---|
| 0 setup | title-type who/what line over the story's ground | "Last week Minnesota's Legislature dropped Easter from its 2026 calendar and kept Eid. Here's what happened next." |
| 1 cold open | the posts, each with name, platform and date | (posts on screen; the anchor does not read them all) |
| 2-8 | as G1 | as G1 |

Plan: `beats` starts with `{"id": "setup", "who", "what", "when", "where", "why", "line", "voiced": true}`;
`cold_open` carries `"kind": "posts"`; `segments[0]` is the setup narration (`"setup": true`) and `segments[1]` the hot
quote.

Every quoted person is named aloud by the anchor (Max 12-21 9:59 AM: "You gotta name these people too. Pete Hegseth,
Robert Barron."): a posts cut's narration says "Pete Hegseth: ..." and "Bishop Robert Barron: ..." over each post.
`cold_open.speakers` lists the full names; the gate checks each is in a narration line (dd30-bad.md D12).
