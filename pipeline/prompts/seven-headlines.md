# ONE <EVENT>. SEVEN HEADLINES. (recurring franchise)

**Ruling.** Max, 2026-12-15: Seven Headlines becomes a permanent recurring franchise. The reference episode is the Dec 12
Senate stopgap video ("Thune, Johnson and Rick Scott: how 7 outlets told the shutdown deal", YouTube 2flZfd9j9Lg), which
Max named "ONE VOTE. SEVEN HEADLINES." (his card pick, 2026-12-15 1:28 PM PT). That video was the deep-dive format; this
franchise keeps its look and data system and puts the seven headlines at the centre.

**What it is.** One event. Seven outlets' own headlines, word for word, each with the LITMUS heat of that report,
calmest first so the video builds to the hottest. Then the seven on one scale.
**News reports only** (Max 2026-12-15 card): opinion, editorial and column pieces never count toward the seven; a
column is built to run hot and makes the news look calm beside it. The reference stopgap story has only six news outlets
once Reason's column is out, so it would not qualify today. Then the end card. About 50 s.
Text and the theme only: no narration (Max 2026-12-11; narration is the deep-dive video's alone). Exception: when the
episode IS the day's Deep Dive video (G20, 2026-12-15), the anchor reads it, as every deep-dive video is read.

## The arc (Max 2026-12-15, 1:45 PM PT)

Max: "I like how John Oliver digs deep ... our strongest part, I think, is if you only read this, you would think that.
But if you read these other things, you would get a full picture ... okay, I kind of know about this. Oh, I didn't know
that. Oh my God, that's crazy." Every episode follows this arc, every line grounded in the headlines' own words:

1. **I know this.** Hook (ONE <NOUN>. SEVEN HEADLINES.), the event in one verified sentence, the plainest headline.
2. **If you only read <outlet A>...** what its headline alone would leave you thinking (its subject, its verb).
3. **If you only read <outlet B>...** the opposite impression from another headline.
4. **I didn't know that.** The seven side by side on the one thing that moves (verbs, the subject, a name), calm to hot,
   each with outlet and heat.
5. **That's crazy.** The pattern the comparison reveals (who is the actor by lean, how a name slides), stated only as
   what the headlines say, never as intent.
6. **The full picture.** What all seven agree on, and what only some put in the headline.
7. The spread on one scale, then the end card.
Careful wording: "the headline makes Russia the actor", never "the outlet wants you to think". Draft the arc as TEXT for
Max's approval, with all seven scores, before any still or render (Max 2026-12-15: usage).

## Music first (Max 2026-12-16, standing)

the theme bed plays alone for TWO beats
  (1.32 s on the Straight bed's grid; Max 2026-12-16 10:27 AM: one beat read as no lead, "a couple of beats of music and then he talks") before the first voice word, "that dun dun dun dun and then talking". The first
  word lands on a beat. Keep it in the first slot's timing (hook voice starts at 1.32 s or later, never at 0 s) and mix
  the bed from file 0 as always; never edit the music. story_vo.py FIRST_LEAD (2 beats) and story_mix.py enforce it; story_mix refuses a mix whose first word starts before 1.3 s.

## Voice and chips (Max 2026-12-16, audit of the G20 cut)

- **A chip is read whole, exactly as shown.** G20 v3 showed the chip "busted fawning over Putin's goon" and the voice
  said "busted fawning", which sounded like two chips; it also said "sharing laughs and drinks" for the chip "share
  laughs and drinks". Rule: every chip on screen is voiced as its own clip with its exact on-screen text, the chip
  lights while its clip plays, and at least 0.4 s of silence sits between chips. A chip too long to read whole is cut
  on screen to the words the voice reads, never the other way round.
- **Check before voicing:** each chip's voiced text equals its on-screen text, character for character (case and
  punctuation aside).

## Big-picture spine (Max 2026-12-16)

- One question opens the video and the last voice line answers it (G20: "So what happened? Both things" was too
  thin an answer; state what each side of the coverage left out).
- The "If you only read <A>... / If you only read <B>..." pair is said out loud, early, naming the outlets.
- **The move (Max 2026-12-16 8:32 AM):** "If you only read <A>, you'd know this. If you read these other outlets,
  you'd know this. That's the full story." Build the body as that ladder: what A alone gives you, then each added fact
  with the outlets that carried it, then the full story in one sentence.
- **The answer must be the most interesting line in the video.** G20's "So what happened?" card answered with
  minutiae; Max: it should make you go "that's really interesting". The closing answer joins the facts no single
  outlet put together, never a detail or a hedge.
- Nothing after the reveal may be weaker than the reveal: after it, only the count and the answer. Process notes
  ("this morning's page scored 17, now 28") never go in the video.
- The number in the title counts OUTLETS (one headline each) in the final package, not a fixed seven (Max
  2026-12-16: "we've expanded our sources ... it should be more than 7"). Spell it out in the title card.

## Thumbnail (the franchise identity)

Punchline rule (Max 2026-12-18; `punchline_gate.mjs` via `thumb_card.mjs`): the seven layout is exempt because its noun is a label, but any headlines-layout `hook` strip is a punchline (a quoted line or a flagged hook with `punch.why`), never a summary. A card with no punchline proof in its stamp cannot upload.

Canonical reference: `reference/seven-headlines/one-vote-thumb.png` (Max's thumbnail for the reference episode, sent
2026-12-15). Keep its hierarchy on every episode: textured charcoal background; torn newspaper strips left and right; a
black-and-white photo of the PLACE or THING at the centre (the Capitol dome for a vote) in front of a large burnt-orange
circle; then, stacked and centred in oversized condensed type, warm off-white `ONE <NOUN>.`, orange `SEVEN`, off-white
`HEADLINES.`; the LITMUS multicolor mark and wordmark under it. Swap only the photo and the noun per episode. Photo:
public domain or our own, a building, place or object, never a person and never a generated image of one.

## Files

| File | Job |
|---|---|
| `cards/seven-headlines.html` | The video: intro (ONE VOTE. / SEVEN HEADLINES. / the event in one line / the seven outlets as heat swatches), seven headline cards, the spread, the end card. Every hit on the Straight bed's beat grid |
| `tools/seven_data.py` | Picks the seven and gates the brief (below) from the paper's own story |
| `tools/seven_video.mjs` | Renders silent 1080x1920 30 fps + `-info.json`; `--stills` for checks; `--thumb` writes the thumbnail |
| `tools/story_mix.py` | The mix, called with `none` for the narration dir (music only, -14..-15 LUFS) |
| `tools/test_seven_data.py`, `tools/fixtures/seven-*.json` | Tests: the stopgap (fails news-only) and the Dec 15 G20 episode with its arc brief (`seven-g20-brief.json` is the worked example of a brief) |

## When to make one

- The story has **at least seven outlets with a scored NEWS headline** (opinion excluded) in the paper's own snapshot. Fewer: no episode (the
  name is a promise; never pad with a second report from the same outlet).
- **A real spread.** The calmest and the hottest differ by at least 1.0 heat. A story every outlet told at 1.0 to 1.5
  makes a flat video; pick another.
- **A known event in plain words**: a vote, a ruling, a speech, a hearing, a firing. The noun goes in the title card.
- Pick from the day's Deep Dives and wire stories (the paper's pick rule: what leads Drudge and the major papers, known
  people). The research thread's reporting package (`/mnt/project-files/reporting-packages/<date>/`) names candidates.

## Steps

0. **Wait for the Deep Dive** (Max 2026-12-15): no scoring or build until the day's Deep Dive is done and Max has
   approved it. Outlets added to the story after the pool was picked change the seven: re-pull the reporting package
   and redo the pick from the final pool.

1. **Base.** Read the story from what is live: `node scripts/live-snapshot.mjs live.json` in litmus-private (it reads
   the bundle litmustimes.com serves), then write that story's entry to `story.json`. Never a branch build.
2. **Brief** (`brief.json`), the only words a person or the run writes:
   - `noun`: one word (`vote`, `ruling`, `speech`).
   - `event`: one plain sentence of what happened. Every number must appear in the story's event statement or assessment.
   - `marks`: per outlet, the loaded words in ITS headline to underline, verbatim. Underline only words that carry heat
     (a charged verb, a value word, a framing the other headlines do not use). The calmest headlines usually get none.
   - `pick`: only when the story has more than seven outlets and the automatic pick (calmest, hottest, then spread across
     heat and lean) misses an outlet that matters. Name exactly seven.
   - `arc`: the beats, in order (see The arc). Kinds: `event` (label, outlet: the plainest headline under the event line),
     `group` (2 to 4 outlets whose headlines do the same thing), `only` (one outlet + `think`: what that headline alone
     leaves you thinking), `below` (one outlet + `lines` quoted verbatim from its report: where the heat sits when the
     headline is calm), `picture` (`big` + `text`: the full picture). Every one of the seven appears at least once.
   - `pick`: name each report as `{"outlet", "title": "<start of its headline>"}` when the story holds more than one
     development (the G20 story held the speech, the Merz line and the Lavrov photos).
   - `photo`, `photo_credit`: the thumbnail photo (public domain, a place or object, never a person).
   - `sum` (optional): one line under the spread. A plain fact about the spread, never a verdict on an outlet. Leave it
     out rather than editorialize.
3. **Data.** `python3 tools/seven_data.py story.json brief.json data.json`. Gates (exit 1): fewer than seven outlets with a news report; a
   mark not in its headline; a number not in the story; "accurate", "calibrated" or "unproven" (hub ruling 2026-10-08:
   scoring "is better ... but not perfect"); numbering; a headline over 26 words; no spread.
4. **Gate, then stills (only after Max approves the scores).** `node tools/seven_video.mjs data.json out/silent.mp4 $F --check`
   runs the safe-box gate without writing frames. Then `--stills` and look at every still: each
   headline fits its card, marks land on the right words, nothing outside the
   safe box (the renderer exits 1 if anything is).
5. **Render, thumbnail, mix.**
   `node tools/seven_video.mjs data.json out/silent.mp4 $F`
   `node tools/seven_video.mjs data.json out/silent.mp4 $F --thumb` (writes `out/silent-thumb.jpg`, the intro's settled
   frame: the video opens on its thumbnail, Max 2026-12-13)
   `python3 tools/story_mix.py out/silent.mp4 out/silent-info.json none music/litmus-reading-take3-straight-bd9a4700.mp3 out/final.mp4`
6. **Package** (`package.json`):
   - Title: `ONE <NOUN>. SEVEN HEADLINES.: <the event in plain words, naming the people>`. Names, never jobs alone; vary
     the second half's opening (Max: "Too many of my titles start with Trump").
   - Description: the event line, "LITMUS scored how 7 outlets headlined it: heat <calmest> to <hottest>.", the
     story link on litmustimes.com, "LITMUS scores the language, whatever the side."
   - `social_text`: title line, then "Heat <calmest> (<outlet>) to <hottest> (<outlet>).", then the story link.
   - Tags: LITMUS, news, Seven Headlines, the people, the topic.
7. **Review page.** A private artifact page with the 720p faststart cut and the exact thumbnail file that will upload.
   **Nothing uploads or posts without Max's word.** After his yes, upload unlisted with that thumbnail, then cross-post.

## Built for TikTok first (Max 2026-12-15, 4:46 PM PT)

Max on the G20 cut (v3, kept as is): "in the future, we need to make these more optimized for TikTok." Every episode
after it is cut for TikTok first; the same 1080x1920 file then goes to Shorts. What v3 got wrong, and the rule for each:

- **Length 45 to 60 s.** v3 ran 98 s because the script was timed by guess. Time the script from the voiced lines
  (story_vo.py durations) before any render, and cut beats until it fits. One reveal, one count, one spread.
- **Hook in the first 1.5 s.** Open on the most surprising picture of the night (G20: Lavrov with Rubio) with the
  title on screen; the first voice words are the title. No logo sting, no slow fade.
- **Burned-in captions.** Most TikTok viewers watch muted. Word-timed captions (faster-whisper on the voiced lines)
  in the caption band, 56 px or larger, cream on a charcoal strip, at most 6 words on screen.
- **Safe zone / safe box (Max 2026-12-16, measured TikTok overlays, standing, every vertical format):** every word a viewer must read
  sits inside x 60-860, y 270-1500 (`pipeline/analysis/safe-areas/profiles.json` house_box). TikTok's search bar covers
  y 140-250, its like/comment/share column x 880+ from y 725 to 1690, its account name and caption y 1530-1690, and the
  phone crops ~47 px each side. Every layout gate reads the box from that file (`tools/safe_box.mjs`, `safe_box.py`):
  precheck.mjs, check_short.py item 17, intro_render.mjs, focus_end_render.mjs, story_video.mjs, seven_video.mjs,
  thumb_card.mjs (layout headlines, an opening frame), dash-qa.mjs. A frame outside it fails the run; never widen the box
  to pass, shorten the text or fix the card.
  v3's photo credit sat at y 1640: inside the box now. The headlines thumbnail (thumb_card layout `headlines`) is
  the video's opening frame, so it follows the box too.
- **Readable on a phone.** No on-screen text under 40 px at 1080 wide, footnotes included (v3's were 30 px). A page
  graphic that would need smaller text is cut to the rows the voice reads.
- **Something moves every 3 s or less** (a card lands, a bar fills, a word lights). v3 held one frame for up to 7 s.
- **End on the finding, then loop.** Last voice line is the finding; the end card lasts at most 1 s and its last
  frame leads back into the opening picture. The URL (litmusreport.com) goes in the caption and the bio, not a long
  end card.
- **Post caption.** One line that asks the video's question ("Same dinner. Why did only 2 of 27 reports tell you
  both?"), then 3 to 5 plain hashtags. Never an outlet name in a hashtag.

## Wording gate and site entry (litmus-meter PR 63, Max 2026-12-15 "6 all 6")

- **Rulings file.** Every episode keeps `<episode>/rulings.json` (`{"banned": [{"phrase": "...", "why": "Max <date time>: ..."}]}`).
  Each wording ruling Max makes goes in the moment he makes it (G20: the title and hook "One speech. Seven headlines" banned for "One dinner. Seven headlines"; a ruling about the title is scoped to the title and hook line, so phrase it in its title form and leave accurate body lines alone).
  `python3 tools/ruling_lint.py --rulings <episode>/rulings.json <brief> <vo/lines.json> <data.json> <card text>` must
  print PASS before voicing and again before EVERY render (global rulings, e.g. litmustimes.com, load by themselves).
- **Upload names its story.** A hand-approved (held) upload's package.json carries `"story": "<litmus-private slug>"` and
  `"seconds": N`, or `"watch_only": true`; upload_youtube.py (and `--preflight`) refuses it otherwise. After the upload
  it prints `site_entry`: the uploading thread adds that line and the cover to litmus-private videos.ts (a PR to main only; litmus-live is
  retired), merges when green and publishes in the same turn, with no extra card.
- **Rubric key (2026-12-17).** This package.json carries `"rubric": "headlines"`; `upload_youtube.py` refuses a package without a Shorts-rubric A or a named exemption.

## Checks before it goes to Max

- ruling_lint.py PASS on every words file (before voicing and before this render).
- TikTok rules above: length, first-1.5-s hook, captions on, safe zone, 40 px minimum, end-card length.
- Every headline on screen matches the outlet's headline in the snapshot, character for character.
- Every heat matches the story page on litmustimes.com (open the page; a merge or a branch is not the page).
- The title card's noun matches the event; the event line's numbers match the story.
- Anchor voice over the Straight bed (Deep Dive episodes only; otherwise music only, `none` for the narration dir), -14 to -15 LUFS, true peak at most -1.5 dBTP (story_mix.py checks); the voice ends 1 to 2.5 s before the file ends, and the end card shows for at most 1 s of that.

- **Title, caption and description are punchlines (Max 2026-12-18).** The YouTube title, `social_text` line 1 and description line 2 carry a quoted line word for word from a report (`package.json` `transcript` = the quoted report lines) or a flagged hook (`punch`), never a summary; `python3 $X/punch_text.py package.json` and `upload_youtube.py` refuse otherwise (`punchline_gate.mjs`).
