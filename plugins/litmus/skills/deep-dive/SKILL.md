---
name: deep-dive
description: Build the LITMUS Deep Dive (the Story of the Day in the cards design, John Oliver arc) for one story, graded against a written rubric, with scripted checks that stop the build. Use for every Deep Dive, by hand or from the paper task, before any video of it.
---

# Deep Dive (the Story of the Day, cards design)

Max, 2026-12-17: "Do we have one-shots and anti-patterns for the deep dive page?" ... "Yes, do that." The page is built in
litmus-private; this skill is the order of work, the rubric it is graded on (`rubric.md`), the pages to copy
(`one-shots.md`) and the misses never to repeat (`anti-patterns.md`). The scripted checks live where the page is built,
so a miss stops the build:

- `litmus-client/src/components/deepdive/deepDiveModel.ts` `checkDeepDive` (counts, verbatim headlines, cutoff, fact map)
- `litmus-client/src/components/deepdive/deepDiveSkill.ts` `skillProblems` / `skillStoryProblems` (this skill's [S] rows),
  run by `src/gates/deepDiveSkill.gate.test.ts` (every test run, CI) and the page-label gate in `build-daily-site.sh`
- `scripts/inhouse/deep-dive-layout-check.mjs <url>` (375/768/1440 px, light and dark)
- litmus-meter `pipeline/headlines/check_production.py` refuses a video built by hand from a page with no recorded approval (the scheduled video needs none, Max 2026-12-29)

Every page dated 2026-12-18 or later must pass them. Never weaken a check to get a page out: fix the page, or hold the
paper with the ALERT line (scripts/inhouse/README.md) and say why. The plain template never ships; there is no override.

## Never in the same thread
Never build this skill (or change it) and a Deep Dive in the same thread (Max 2026-12-16: "it's been a disaster"). A Deep
Dive thread uses the skill; it does not edit it.

## 0. Angle (Max 2026-12-18: "We're always telling stories")
**The video opens on the spine (Max 2026-12-18).** The Deep Dive video's title is the spine hook naming the person (`title.lines` in the headlines-video production file), with Just the facts right after it; the fixed "One <noun>. <count> headlines." title is retired. `check_production.py` enforces hook-then-facts.

Before writing, list the buried facts and choose the headline question by rubric rows 21-24: the question is the most story-like
one, a person with an arc, not a record or a statistic. Write it as `spine` {arc, people} in the data file; every person named gets a
who-is line; the record and the other angles become cards in the same arc. Plain words only; tokens in {{double}} braces.
Checked by `angleProblems` (deepDiveSkill.ts).
**Name what happened, in plain words (Max 2026-12-18, "Big miss").** The question box says what happened before the person's arc,
in the words a reader would use ("Congress overrode Trump's veto of the Epstein files bill"), never just "the bill" or "his bill".
List those words as `spine.event` (["veto", "Epstein files"]); `angleProblems` fails a question that leaves any out. A played-down
line never denies what the report's own headline states (litmus-private `checkread.mjs`, headlineContradictions).

## 1. Pick (before 2 AM in the paper run)
What leads Drudge and the fronts of the NYT, WaPo and WSJ; known people; a real heat range (an all-calm story gets no
video). Record the pick reason in the run report.

## 2. Gather EVERY outlet, then read once
1. Roster feeds with every wording (`fetch-story.mts --query "a|b|c"`: supporters', opponents', procedural).
2. Discovery passes outside the roster until `homogeneity-check.mjs --national` stops firing (two or more passes when it
   fires), web search by outlet, pulled in with `--urls`.
3. The majors (NYT, WaPo, WSJ) through Max's own subscriptions in his signed-in Chrome, when the Mac is on. Never an
   archive or cache. A paywall with no subscription: headline + lede, marked partial.
4. Anything that cannot be read goes into `coverage.missing` with the reason, and the page names it (`{{MISSING}}`).

Only then start the first read. Record each reading round in `coverage.reads` ({at, articleIds}). After the first round,
a report joins only if it was published after that round began, it is read and scored ALONE, and nothing already read
is read again. Keep the reading files in `/mnt/project-files/<date>-deep-dive/` so a later thread can reuse them. The gate
fails on a report read late that was there to gather, and on any report read twice.

Floor: 20 outlets. Fewer only with two or more discovery passes recorded and `coverage.underFloor` saying why.

**Video thumbnail and cover text (Max 2026-12-18):** the Deep Dive video's card line is a punchline, never a summary: a speaker's own memorable line from the story, word for word, or a flagged hook; `pipeline/tools/punchline_gate.mjs` (run by `thumb_card.mjs`) refuses "X tells Y", "making the...", "how..." and anything not in the transcript. Record the best quotable lines while you read (`quotes` in your notes) so the video step has them.
**A lead quote is clear on its own (Max 2026-12-29, 10:02 AM PT, on "Did we find a statement somewhere along the line they will be attacking? No": "Economy of language…that's super opaque").** The quote in the page headline, the video's opening clip, a cover or a caption's first line is short and makes sense to someone who has seen nothing else. He picked "We may go all the way" instead. Read the quote alone, without the sentence around it; if it needs explaining, use another. The unclear one may still sit lower on the page as evidence. A quote he turns down goes into `pipeline/tiktok_gap/rejected_quotes.txt` that same minute; every video check then refuses it.

## 3. Write the data file (`components/deepdive/data/<date>.json`)
Model on the one-shots. Same section ids, in order: what, belief, iyor, how, verbs, missed, build, heat, whole.
- **Just the facts (Max 2026-12-17, every Deep Dive from today):** `justFacts` {who: [{name, line, source}], facts: [{text,
  source}]} and, as the very first thing in `bodyHtml`, `<div class="dd-facts" id="just-the-facts">` (a `<h2>Just the facts</h2>`
  and one `<li>` per line with its source link) above the first `<section>`. One flat who-is line per named person (office,
  what the office does, one documented fact such as an ownership or a vote); 3-5 verifiable facts (what happened, when, the
  number, the document); each sourced to a primary https URL; no adjectives, no spin words, no question or exclamation, 200
  characters at most. Headlines are written to draw clicks and we do not play that game: the block comes first, the
  competing headlines after. **Test every stated reason (Max
  2026-12-17: "every fact's important, not just the big ones"):** if the story turns on a stated reason or claim (a veto message
  saying it protects victims, a hearing answer, a vote's stated purpose), the block carries the fact that tests it, even a small
  number (how many people are named, redacted, protected, paid, affected). `justFacts.tests` = [{claim, fact: index into
  facts}], one per claim. If no report gives the number, the fact line says so ("No report we read counts ...") and the
  entry is marked `noSource: true`; never invent a figure. A page with no `tests` entry, a dangling index, or a no-source line
  not marked as such is refused. Gates: `justFactsProblems` in deepDiveSkill.ts (litmus-private).
  **Completeness (from 12-18):** the block carries every number in the BREAKING line (`justFacts.covers` names every fact in 3+ reports: a
  line that holds its numbers, or an `omit` with a reason). Grade with `facts-rubric.md`; `facts_block.py --grade <data.json>` prints the table.
- Fact map by hand from each report's full text, `snip` verbatim under 30 words; counts only as `{{tokens}}`.
- Cutoff from the primary source (the post, the vote, the filing), not from the first outlet.
- A report dated by day only, on the cutoff's own day, is never called "before" it (12-30: the page said so of four reports, some of which quoted the remarks). `cutoff.before` says what is known: "dated Monday, with no time of day". The skill gate refuses the rest.
- ABC, BBC, CBS, CNN, Fox, NPR, NBC, Politico, The Guardian and the big three are each read or named in `coverage.missing` with a reason (12-30: the record left out The Guardian and the BBC). The skill gate checks it.
- Cards: 3+ reports with scores, headline word for word, hottest to calmest (spread 1.5+).
- The played-down block (litmus-private PR 220): `playedDown` {k} names one report the story's reader marked played
  down (written after the cutoff), and the page carries `<div class="pd" id="played-down">` with
  "{{PLAYED_DOWN}} of {{PLAYED_JUDGED}} reports played something down" and the pair `{{PD_OUTLET}}`, `{{PD_WHAT}}`,
  `{{PD_LOSES}}`. Every number comes from the story's reading; never type one. Copy the veto page's block.
- **Reports disagree about what a speaker meant: watch the recording (12-25).** Start with the videos on the reports themselves.
  The page then says what the recording shows and which reports got it right. If you still write that reports disagree, record
  `tape` [{quote, url, at, found}], or {quote, none: where you looked, found} when no recording exists. Gate: `tapeProblems`.
- Two reports from one outlet each get a `tag` ("veto", "explainer"); never "NYT 1 / NYT 2".
- Timeline `when` is 6 characters at most ("Dec 10", "11:39", "Thu").
- News that broke after the first read: `latest` {at, text, source} and the first line of the page under BREAKING.
- Section headings are written headlines, never the arc words ("John Oliver", "the turn").

## 4. Check, grade, show
1. `npx vitest run src/gates/deepDiveSkill.gate.test.ts src/components/deepdive` (litmus-client) passes.
2. Iterate on the standalone page (`scripts/deep-dive-standalone.mjs`, seconds); build the site once.
3. `node scripts/inhouse/deep-dive-layout-check.mjs <preview-url>` passes.
4. Grade it with `rubric.md`: table of 24 rows, one line of evidence each. Only an A (44+/48, no zero, every [S] passing)
   goes to Max. Below A: fix and re-grade.
5. Send Max the preview link (opens on his phone), the grade, and what is missing.

## 5. Approval, then video
When Max says yes, write `approval` {by: "Max", at, words: his words verbatim} into the data file (PR, merge when green).
A video built by hand refuses to start without it; the scheduled Deep Dive video builds and publishes by itself (Max 2026-12-29). When outlets are added after his yes, tell the video thread to re-pull.

## Punctuation in the video (Max 2026-12-17)
For future Deep Dive videos every narrated line carries accurate punctuation (periods, question marks). `script_lint.py` (litmus-meter `pipeline/tools`, the gate that must PASS before voicing) fails a line that does not end in . ? or !, or that opens like a question and ends in a period, via `punct.line_problems`.


**Title, caption line 1 and description line 2 are punchlines too (Max 2026-12-18: "titles, thumbnails and descriptions should use the speaker's actual punchy language").** Same gate as the thumbnail (`pipeline/tools/punchline_gate.mjs --package`, via `punch_text.py`): a quoted span of 3+ words word for word from `package.json` `transcript`, or a flagged hook (`punch.<field>`), never a summary. `upload_youtube.py`, `caption_txt.py`, `social_text.py` and rubric rows 13 and 14 refuse without it. Tests: `pipeline/tools/test_punch_text.py`.
