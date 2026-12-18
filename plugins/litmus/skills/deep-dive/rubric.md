# Deep Dive rubric (the Story of the Day, cards design)

Max, 2026-12-17: one-shots, anti-patterns and a rubric for the Deep Dive, like the headlines video's. Grade every page
against this before Max sees it. Rows marked **[S]** are scripts that stop the build (litmus-private
`deepDiveModel.ts` checkDeepDive, `deepDiveSkill.ts`, `deep-dive-layout-check.mjs`; litmus-meter `check_production.py`
for the approval). The rest are graded by the reviewing Claude from the page itself, each 0-2. Total /48.
**A = 44+ with no zero and every [S] row passing.** B = 36-43. Under 36 or any zero: fix the page, not the grade.

## The John Oliver arc (one story, in depth)
1. **The question** in the headline: the contradiction in one line ("Trump said X. Y had happened.").
2. **What the headlines told you** (belief): the wall of headlines, loaded words marked.
3. **"If you only read..."**: the plain think / know block AND the swipe cards, hottest to calmest.
4. **How it happened**: the timeline, in order.
5. **From "says" to a verdict**: the verb ladder.
6. **What most missed**: the split between the two halves, with the count.
7. **Fact by fact**: the builder and the matrix.
8. **How hot it ran**: every scored report in the band columns.
9. **The whole picture**: the answer to the question asked at the top.

## Scored rows (0 = absent or wrong, 1 = present but weak, 2 = an A)
| # | Row | An A looks like |
|---|---|---|
| 1 | Pick | Leads Drudge or the majors' fronts; known people; a real heat range. Reason stated in the run report. |
| 2 | Gather first | Every outlet gathered (roster, wordings, discovery passes, majors) before the first read; no report read late that was there to gather. **[S]** `coverage.reads` |
| 3 | Read once | A report is read and scored once; later rounds hold only reports published after the first round began. **[S]** |
| 4 | Every outlet | 20+ outlets, or two+ discovery passes and the reason; NYT, WaPo and WSJ read or named missing with why; missing outlets named on the page. **[S]** |
| 5 | Cutoff | From the primary source (the post, the vote, the filing), stated on the page; counts only over reports after it. **[S]** checkDeepDive |
| 6 | Fact map | Every report read by hand in full text, each carried fact with its own verbatim passage; counts all computed. **[S]** checkDeepDive |
| 7 | Played down | The played-down block: "N of M reports played something down", N and M computed from the story's reading, with one matched pair the reading marks (what it left out, what that loses). **[S]** checkDeepDive + skill gate |
| 8 | Headline | The contradiction in plain words; names the people; a reader knows what the page will answer. |
| 9 | Breaking | News after the first read is the page's first line under BREAKING, with its source and time. **[S]** |
| 10 | Headlines wall | The loudest headlines, word for word, loaded words marked with a gloss. **[S]** verbatim |
| 11 | If you only read | Both halves said plainly, and 3+ cards running hottest to calmest (heat spread 1.5+). **[S]** cards, spread |
| 12 | Timeline | In order, short, every circle fits its date (6 characters at most). **[S]** |
| 13 | Verb ladder | From the literal verb to the verdict, each from a member's own headline. |
| 14 | What most missed | The missing fact is an event, number, quote or document, never another outlet's analysis. |
| 15 | Heat | Every scored report in the columns; editor-graded dots marked. **[S]** checkDeepDive |
| 16 | Whole picture | Answers the headline's question; ends on the most interesting line, no trailing minutiae. |
| 17 | Chips and labels | A report reads by what it is ("NYT · veto"), never "NYT 1 / NYT 2"; headings are written, never the arc words. **[S]** tags |
| 18 | Desktop and phone | A real desktop layout at 1440 (no phone column), phone at 375 and 768 with no sideways scroll, light AND dark. **[S]** layout check |
| 19 | Fairness and sourcing | Every quote attributed to who said it; one-sided labels in the writer's voice count as heat; no column labeled a news report; no spin added. |
| 21 | Angle: a person with an arc | The question box is the most story-like buried fact: a person with an arc (who they were, what was done to them, what they did), never a record or a statistic. Test: could you tell it to a friend in one breath as a story? "The man Trump got voted out of Congress led the bill that beat him" passes; "first override in his second term" fails. The arc is named in `spine.arc`. **[S]** record-framed headline or arc fails (`angleProblems`, from 12-19) |
| 22 | Who is who | Every person the question or the spine names has a who-is line in Just the facts. **[S]** `angleProblems` (`spine.people` plus names in the headline) |
| 23 | Supporting angles as cards | The record, the vote count and the other angles sit as cards inside the same arc, in service of the question; never a rival headline or a second story. |
| 24 | Plain language | No pipeline words on the page ("kept texts", "fact map", "the reading", "composite"); tokens are {{double}} braces only, a single-brace {N} prints raw and fails the build. **[S]** `angleProblems` (jargon list and braces, from 12-18) |
| 20 | Approval before video | Max's yes recorded on the page (`approval`, his words verbatim) before any video builds. **[S]** check_production |

## Gate row (not scored, always enforced)
**Just the facts (Max 2026-12-17).** The page opens with the facts block: who is who, 3-5 sourced facts, above every headline.
**[S]** `justFactsProblems`; fails the build from 2026-12-17 (the veto page predates it). Completeness rows R3-R5 of `facts-rubric.md` fail it from 2026-12-18.

## How to grade
Open the preview on a phone-sized screen and at 1440, read every section top to bottom, run the checks, then put the
table in the review reply: row, score, one line of evidence. State the total and the grade. Anything under an A lists
the exact change that lifts it; make it and re-grade. Send Max the A page only, with what is still missing named.
