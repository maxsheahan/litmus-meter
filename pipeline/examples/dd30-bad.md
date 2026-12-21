# Deep Dive 30-second cut: anti-patterns

Every entry happened on 2026-12-21 (Trump and Cuba), with Max's words. It took nine versions to reach the one-shot in
`dd30-good.md`. Read both before step 1 of `pipeline/prompts/deep-dive-30s.md`. The plan's `anti_patterns` must name
every `D` id below with one line on how this cut avoids it; `dd30_gate.py` fails a plan that skips one.
Files for each are kept in `/mnt/project-files/deep-dive-2026-12-21/` (same folder names) so a builder can watch them.

## D1. An ffmpeg trim of the full video (`tiktok-30s/`, 27 s)
- What happened: the full 89 s Deep Dive was trimmed to its cold-open still, the 709 beat, "only three of 30" and the
  closing question, spliced with ffmpeg.
- Why it failed: the narrator's lines start and stop mid-thought, the music bed jumps at every splice, and a trim of
  our own card video has no real person at 0:00 (Max 12-20 on the first trim: "short but not interesting").
- Rule: the cut is built for 30 seconds, never cut out of the 89. A trim ships only as a labeled fallback
  (`"fallback": "trim"`), said to Max up front as weaker.

## D2. Quotes plus spliced narrator lines, graded only on paper (`tiktok-30s-aplus/`, 28 s)
- What happened: real Trump and Díaz-Canel footage at 0:00 (right), then narrator lines lifted from three places in
  the full video's mix, no framing line, called "A+" from the paper plan.
- Max 7:54 AM: "What? This is terrible. It just jumps in there. The narrator." / later "how did this get to be an A+?"
- Rule: narration is voiced fresh for the cut (`voiced_for_cut`), the bed is crossfaded at every cut point, and the
  RENDER is graded (stills, transcript, every cut point listened to). Paper A+ is not A+.

## D3. Drawn with default fonts instead of the house renderer (`tiktok-30s-v3/`, `-v4/`, `-v5/`, `-final/`)
- What happened: the frames were drawn with throwaway PIL code in DejaVu Sans/Serif: flat caption box with no orange
  bar, cards with no shadow, a duller teal, a stray "LITMUS" label. v3 also had no captions and an empty lower half.
- Max 8:03 AM: "This looks different than most of our videos. The captions look different. What's different about it?"
- Rule: render through `pipeline/headlines/run.py` (stage.html, brand fonts, capPages captions). Compare one still side
  by side with the full Deep Dive before delivering. Never a one-off PIL or ffmpeg renderer.

## D4. Max's key detail dropped from the beat sheet (the 7:55 AM sheet)
- What happened: to save time the sheet cut "Newsweek says the U.S. and the Vatican brokered it" as "disputed", and
  the payoff became "Threats: most reports. Prisoners: three."
- Max 7:55 AM: "the U.S. and the Vatican brokering it. That's the key detail." 7:56 AM: "the payoff is that the
  prisoner's release was organized by the Vatican in the U.S., not something an invading force would do."
- Rule: the payoff carries the detail that answers the title question, attributed to who reported it
  (`payoff.key_detail`, gated). Cut time elsewhere; ask before cutting anything Max named.

## D5. Two different report counts on screen ("29" vs "3 of 30")
- What happened: the framing draft said "Litmus scored the language of 29 reports" while the reveal said 3 of 30.
  Both numbers were on the page (30 read, 29 scored), but side by side they read as an error.
- Rule: the framing's "N reports" is the reveal's "of N" (gated). Other page numbers (29 scored) may sit on a strip,
  never in the voice.

## D6. Heat named before Litmus says what it did (v3)
- What happened: the anchor went straight to "ZeroHedge ran hot. Truthout too."
- Max 7:59 AM: "The narrator needs to frame what he's doing before he just says who was running hot."
- Rule: the framing beat ("Litmus read N reports on this story.") comes before any heat card.

## D7. A silent title screen (house cut before 8:19 AM)
- What happened: the title sat on music alone for two beats.
- Max 8:19 AM: "No, have the narrator say whatever the opening screen is. Trump, Cuba, blah, blah, blah."
- Rule: the anchor reads the title aloud (`title.voiced`, gated).

## D8. Hunting for new footage when Max wanted it fast
- What happened: after Max's yes the thread went searching the web for clips while he expected the cut from what was
  already built. Max 7:43 AM: "Dude we agreed on a deep dive. Does our current deep dive have a cold open?" / "Then
  why are you searching for foootage?" / "You have five minutes to make this video". Then it declared Díaz-Canel
  "blocked" after one pass; Max 7:46 AM: "I need solutions not just blocks."
- Rule: start from the full Deep Dive's own cold-open sources (its run folder already holds the whole files). If a
  second clip is needed, try the routes that worked before saying blocked: Fox article pages carry a vod.foxnews.com
  main.mp4; an X video comes through api.fxtwitter.com/status/<id>; then Max's Mac over Remote Control. Report a block
  in one line with the next route already running.

## D9. Redesigning instead of following the agreed sheet
- What happened: after Max agreed the sheet, the thread offered a new structure ("every full-video beat, ~45 s") and
  kept reshaping beats.
- Max 8:00 AM: "We have a fucking format for our full deep dive. ... when we agreed to what we were going to change it
  to, and now you're just fucking playing jazz."
- Rule: the eight beats in `deep-dive-30s.md` ARE the format (gated in order). Once Max OKs a sheet, build exactly it;
  his later notes are edits to that sheet, never a reason to redesign.

## D10. Posts at 0:00 with no setup (Minnesota Easter trend cut, 12-21)
- What happened: the cut opened on Pete Hegseth's and Bishop Robert Barron's X posts, so a viewer saw angry posts
  before knowing what had happened.
- Max 9:57 AM: "Video's good, but we gotta film it before the Twitter things about what the hell's happening. Who,
  what, when, where, why."
- Rule: when the hot quotes are posts, not someone on camera (`cold_open.kind: "posts"`), the cut opens with ONE
  voiced setup line naming who, what, when, where and why (`setup` beat and a first narration segment with
  `"setup": true`, at most 25 words), then the posts. People speaking on camera still open at 0:00.

## D11. Over the 30-second cap (Cuba 34.7 s, Easter 35.9 s)
- What happened: the voiced title and the posts' setup pushed both cuts past 30 seconds.
- Max 9:57 AM: "We gotta keep the 30-second cap too."
- Rule: 30.0 s is a hard cap (gated, plan and render). Tighten the cold open to the quote words, the framing line and
  the close's tail first; never drop the framing line, the key detail, the voiced title or the setup.

## D12. Quotes with no names said aloud (Minnesota Easter trend cut, 12-21)
- What happened: the posts played with their names only in small type, and the anchor never said who wrote them.
- Max 9:59 AM: "You gotta name these people too. Pete Hegseth, Robert Barron."
- Rule: every quoted person's full name is in the anchor's voice ("Pete Hegseth: ...", "Bishop Robert Barron: ...").
  `cold_open.speakers` lists them; the gate fails a name that no narration line says.

## D13. A TikTok cover in its own size and layout (12-21: Easter, graveyard, Cuba covers)
- What happened: each cut's cover was hand-made: Easter's face filled the frame, the graveyard cover was a headline card
  with no face, the Cuba cover was a card shrunk into 9:16, and TikTok's 3:4 cover editor letterboxed and cut them.
- Max 11:54 AM: "Do we have a rule or workflow for TikTok cover images? Because they're coming out wildly
  inconsistently sized."
- Rule: `cut30/tiktok-cover.jpg` from `pipeline/tools/tiktok_cover.py render` only (1080x1440, face 400 px at the same
  spot, fixed name/quote/question sizes); `dd30_gate.py --rendered` runs its check. Details: `tiktok-cover.md`.
