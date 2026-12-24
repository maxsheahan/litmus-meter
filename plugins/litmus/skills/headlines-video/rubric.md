# Headlines video rubric (spine hook, then Just the facts)

Max, 2026-12-17: "We have pretty high criteria. Build a rubric." Grade every cut against this before Max sees it. Scripts
enforce the rows marked **[S]** (`pipeline/headlines/rubric.py`, `checks.py`); the rest are graded by the reviewing Claude
from the stills and the script, each scored 0-2. Total /60 (30 rows). **A+ = 60: every row a 2, and every [S] row passing.** A = 55-59 with no zero.
B = 46-54. **The Deep Dive video needs an A+** (Max 2026-12-23: both Deep Dive videos "gotta be A+++++ in your rubrics"):
`pipeline/headlines/grade.py` works the letter out from your row scores and `upload_youtube.py` refuses a Deep Dive package
without it. Any other headlines video needs an A. Anything under 46, or any zero, goes back to production.json, not to Max.

## The John Oliver arc (one story in depth, in about a minute)
1. **Cold open on a question** the viewer wants answered (the Deep Dive's question, in plain words).
2. **The simple version**: three headlines that sound like three different stories (calm, middle, hot), each with its heat number.
3. **"If you only read X, you'd think Y."** One outlet's frame, named, as the setup.
4. **The turn**: what those headlines leave out, a specific event, number, quote or document from the page, never another outlet's analysis.
5. **The count**: "only N of M reports carry both", the fact row filling.
6. **The reveal**: one fact, the most interesting line, and the thing it contradicts (what he says / what happened).
7. **The payoff**: the hard cut to two to four lines in title type that name the contradiction, the answering quote under it.
8. **The sign-off and loop**: the voiced "litmus report dot com" over the outro card, then back to the title.

## Scored rows (0 = absent or wrong, 1 = present but weak, 2 = an A)
| # | Row | An A looks like |
|---|---|---|
| 1 | Cold open | Title hold = the thumbnail and it is the spine hook (names the person the Deep Dive is about, Max 2026-12-18), Just the facts right after it, the question on screen next, no throat-clearing. **[S]** `hook_problems`. |
| 2 | Spine | Question open, answer close; the payoff answers the question asked in beat 1. |
| 3 | Setup | "If you only read X you'd think Y; read the others and you'd know Z", said as narration. |
| 4 | The turn | One omitted fact that is an event/number/quote/document, highlighted on the word it is spoken. |
| 5 | Hot-to-cold | At least three headline cards with heat numbers, hottest and calmest both on screen (spread 1.5+); one band word said (played down, played up, running hot, calm). **[S]** cards/spread, warning on band word. A minute is enough for this: the cards ARE the scale. |
| 6 | The count | N of M voiced and shown filling; the number moves the story. **The played-down count (N of M played it down) is on the page, voiced and shown in the production file.** **[S]** check_production stops the run if the page lacks it: fix the Deep Dive page, never the video. |
| 7 | Quotes readable | Every quote, pull quote, echo and strip is up for words/4 + 0.7 s (floor 1.6 s). **[S]** |
| 8 | Intro | Two beats of theme first, the title in the thumbnail design, opening frame = uploaded thumbnail. **[S]** |
| 9 | Outro | Payoff in title type, echo quote under it, voiced sign-off over an outro card of 3+ s, snap back to the title. **[S]** |
| 10 | Density | No screen under 18% of the safe box for more than 1 s; end screens carry a big quote, a payoff or a graphic, never one small card on empty. **[S]** |
| 11 | TikTok format | 1080x1920, everything inside x 60-860, y 270-1500, graphics 800 wide, captions y 1330-1490, 90 s or under. **[S]** |
| 12 | Motion | Something changes every 2.4 s, no blank frame, no frozen stretch over 3 s. **[S]** |
| 13 | Voice | Narrated, never listed; numbers voiced only if they move the story; titles name people. |
| 14 | Accuracy | Every headline, heat, phrase and quote word for word from the page; count = outlets. **[S]** (check_production) |
| 15 | Fairness | Played-down proof cites text; one-sided labels in the writer's voice count; no spin added to anyone's words. |
| 16 | Ending line | Ends on the most interesting line, never minutiae; no trailing facts after the payoff. |
| 17 | Audio | Theme bed untouched, -14..-15 LUFS, tail 1.0-2.5 s after the last word, on a beat. **[S]** |
| 18 | Thumbnail | Verbatim cards, hook strip at most 44 characters, shown on the review page exactly as uploaded. |
| 19 | Humor / punch | The dodge or the contradiction is the joke; a laugh line is not forced onto a serious story. A serious story with no joke is a 2 when the contradiction itself lands; a 1 is a punch that falls flat or a joke that does not belong. |
| 20 | Loop | The last frames return to the opening shot, so the replay runs on from the ending. **[S]** `cold_open.loop_overlay`. |
| 21 | Sharp captures | Every page capture is at least 2x its output box (1600 px for the 800 px frame), never upscaled; text too small or a flat card is rebuilt as our own stat or quote chip, never shipped soft. **[S]** `polish.crisp_problems`. |
| 22 | Facts card | The Just the facts screen is the dark styled card (PR 130 look, as the Kennedy Shorts: near-black, orange tab, big who/fact type, source chips), not a plain list. **[S]** `polish.facts_card_problems` on a frame of the finished file. |
| 23 | No flashing | Every card or quote holds words/4 + 0.7 s, and no more than 2 new elements arrive inside any 1 s. **[S]** `rubric.lint_timeline` + `polish.flash_problems`. |
| 24 | Beat after the hook | At least 0.5 s of quiet between the spoken hook and the first facts card. **[S]** `polish.hook_gap_problems`. |
| 25 | Music once | One theme onset at the start of the file: no restart, no doubled copy (audio cross-correlation against the bed). **[S]** `polish.music_problems`. |
| 26 | Faces and names | Every person named on screen has a photo and a name card (`people` in production.json). **[S]** `polish.people_problems`. |
| 27 | TikTok cover | `tiktok-cover.jpg` is the 1080x1440 house cover drawn by `tiktok_cover.py`, no word or face cut. **[S]** `tiktok_cover.check`. |
| 28 | Footage earns its place | Every clip is the moment the line is about (the handshake, the answer, the door), not filler of the same person; the sound clip is a line people would repeat. Count, gaps and credit are **[S]** `lively.py`, `footage.py`; the choice of moment is yours. |
| 29 | Open question | The question is one a stranger would want answered, and the answer, when it lands late, is a surprise and not a restatement. Timing and no early leak are **[S]** `lively.py`. |
| 30 | Alive | Watched in order, nearly every line brings a new picture, the cuts ride an audible beat, and nothing feels like a slide deck. Hold times and music level are **[S]**; the feel is yours. |

## One-shots (the shipped standard)
- **G20 v4** (`pipeline/headlines/examples/g20-2026-12-16.json`, 70 s, 106 beats). Open: "What did Trump say about Putin and Zelensky at the end of the G20? Fox: he declares America undisputed leader of the world. The Post: he slams Zelensky. Raw Story: he dodges..." Turn: "Read the Washington Post or the Journal and you'd know what those headlines leave out." Count: "Only eight of twenty-six reports put Trump's line beside Europe's answer." Payoff: "The man / who offered / to quit." Sign-off: "The full story is at litmus report dot com."
- **Cold open that works**: three outlets, three verbs (declares / slams / dodges), then the strip "Not one of them mentions Europe". Same shape for the veto episode: "Fox: he calls it unconstitutional... Not one of those headlines mentions survivors."
- **Payoff that works**: the contradiction in four short lines in title type ("He says / it protects. / A survivor / says it's false."), the answering quote under it, held long enough to read.

## Anti-patterns (each one cost Max a rejected cut)
- A quote that flashes past (12-17: Trump's pull quote and the survivor's quote, both under 1.5 s).
- Sparse end screens: one small card on an empty plate (12-17 veto draft sat at 13-17% fill for 6 s; G20 never under 21%).
- Shorts layout, not TikTok: graphics to x 1020, captions at y 1490-1640 under TikTok's caption, mark at y 176 under the search bar.
- Headline numbers missing: cards without heat pills, no hottest-to-calmest spread, no played-down/up count.
- Blank seconds, self-drawn graphics instead of the Deep Dive page's own, a one-beat or missing theme intro.
- Beat labels on screen ("I know this"), numbered segments outside countdowns, a list read aloud.
- No voiced sign-off, or a sign-off that runs into the last second.
- Spin added to someone's words; another outlet's analysis passed off as the missing fact.
- Captures that look flat or soft (12-18): a low-scale or upscaled screenshot of the page, small text, a plain list on a plain plate. Make our own chips (stat, quote, name card) so the facts page looks impressive, as in the Kennedy Shorts; never ship the raw capture.
- Facts shown as a plain list instead of the dark Just the facts card; cards that stack three in a second; no beat between the hook and the facts.
- The theme starting twice or doubled under itself; a named person with no face or name card; a TikTok cover with words in the top or bottom strip TikTok crops.
- Video only in the first 3 seconds, then cards that sit 6 to 8 s and 18 s of dark facts text (12-23 first cut).
- The facts card giving away the answer the title asks for; the theme so far under the voice that no beat is heard (19.5 dB, 12-23).
- A voice take that starts or ends mid-word; a caption box over the end-screen meter bars; the payoff ghosting under the LITMUS mark (12-23).
- Uploading before Max's word, or a thumbnail that is not the one the review page shows.

## How to grade
Run `python3 run.py ...`, open every still, read the script aloud against the timeline, then fill the table above in the
review reply: row, score, one line of evidence. State the total and the grade. Every row under a 2 lists the exact
production.json change that lifts it, then re-run. A Deep Dive video's scores go in `grade.json` (`grade.py new`, then `check`).
Score what is on the screen: a 2 you cannot point to is a 1, and a true A on Max's page beats a false A+.

## Gate row (not scored, always enforced)
**Polish gates (Max 2026-12-18, rows 21-27).** `pipeline/headlines/polish.py`, bound to productions dated 2026-12-18 or later (`timeline.polish_required`); `plan.py`/`rubric.lint_timeline` run the timeline ones before render, `checks.py` the file ones after mix. Tests: `test_polish.py` (fixtures).

**Say what happened, plainly (Max 2026-12-18, Massie video: "too opaque").** From 2026-12-19 the hook or facts beat names the event in plain words (`event.terms`, e.g. "veto override", "Epstein files"), the facts beat says why it matters (`event.why`), and the voice says "the bill"/"his bill" at most twice. `check_production.plain_event_problems`; tests `test_headlines.PlainEvent`.

**Hook, then facts (Max 2026-12-18).** Every Deep Dive video opens on the spine hook (`title.lines`, naming the page's person; the fixed "One <noun>. <count> headlines." is retired) and the beat right after it is the Just the facts beat. `check_production.py` `hook_problems` and `facts_beat`; tests in `test_headlines.CheckProduction`.

**Just the facts (Max 2026-12-17).** First beat after the title card is `facts`: the page's who-is lines and 3-5 sourced facts,
word for word, held long enough to read. `check_production.py` `facts_beat`, `rubric.lint_timeline`; tests in
`test_headlines.JustTheFacts`.
