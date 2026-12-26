# Deep Dive anti-patterns (each one cost Max a morning)

Each has a check that now fails the build, named in brackets.

1. **The scheduled task ran an old recipe (12-17).** The 1:37 AM paper task's own prompt still carried the 12-12 auto
   "Daily Deep Dive" video steps, and lessons written to the repo never reached it. Before anyone says a lesson is
   wired, read the task's own prompt. [The paper task's prompt calls this skill; the gates below run in its build.]
2. **Ten outlets (12-17).** A roster-only run (cloud 403s, a prompt rule "fetch only roster feeds") put 10 outlets on the
   veto, no NYT, WaPo or WSJ. [coverage floor 20, majors read or named missing]
3. **Outlets added in waves (12-17).** 18, then 24, then 31 reports: every addition redid the blind reads, four full
   re-reads, hours lost (Max 8:07 AM: "we could do full litmus runs with thousands of articles in this time"). Gather
   everything first; later, score only new reports. [coverage.reads: late gather, read twice]
4. **No played-down line (12-15, 12-16, 12-17 until PR 220).** No Deep Dive said how many reports played the story
   down, so the video had nothing to say (Max: "Why doesn't it have a play down line?"). [the computed block and its
   pair, checkDeepDive]
5. **The override buried (12-17).** The House's 415-5 vote went in under the fold until Max asked. [latest leads, under
   BREAKING]
6. **"NYT 1 / NYT 2" (12-17).** Two reports from one outlet were numbered. [tags]
7. **The phone layout on a desktop (12-17).** With no video in the slot, the top sat in a narrow column at 1440. [layout
   check: desktop width and title width]
8. **Clipped timeline circles (12-17).** Dates wider than the 44 px circle. [timeline when <= 6 characters; layout check]
9. **The old template (12-15, 12-16).** A brief that did not name the design built the old page; the 12-16 paper had no
   cards step. [the paper task writes data/<date>.json from this skill]
10. **The black block (12-15).** A prototype's dark-scheme CSS in a light-only site. [lightOnly gate; layout check, dark]
11. **Counting reports from before the fact existed (12-15).** [cutoff from the primary source; checkDeepDive]
12. **A typed-in count (12-15: "26 of 28 told one half" when 2 told neither).** [every count a token]
13. **A skill and a Deep Dive in one thread (12-16).** Never.
14. **A record for a question (12-18).** The override page asked "first override in his second term". True and significant, but a
    statistic, not a story (Max: "We're telling stories here"). Lead with the person: Massie, the man Trump got voted out of
    Congress, led the bill that beat him (2 of 127). The record becomes a card. [rubric row 21; `angleProblems` refuses a record or
    "first" headline and arc]
15. **A named person with no who-is line (12-18).** The question named Massie and Just the facts never said who he is. [row 22;
    `angleProblems`: every name in the headline or `spine.people` needs a who-is line]
16. **A rival headline (12-18).** A supporting angle written as a second headline pulls the page two ways. It is a card in the
    same arc. [row 23, graded]
17. **Our jargon on the page (12-18).** "Kept texts" means nothing to a reader. [row 24; the jargon list in `angleProblems`]
18. **Single-brace tokens (12-18).** `{N}` prints raw and fails the build; tokens are `{{N}}`. [row 24; `angleProblems`, and
    fillTokens refuses it]
19. **Copying one page as the template.** One shot is an anti-pattern (Max 2026-12-18: "You need rubrics for that, and one shot's an
    anti-pattern."): a one-shot teaches the shape, a rubric row grades the choice. Every lesson from a one-shot gets a rubric row
    and, where it can be measured, a check, before it counts as wired.
20. **"Reports disagree", with the tape one click away (12-25).** The page said reports disagreed on whether Trump's "If they don't
    behave" meant Cuba or Iran, "so this page does not say which is right". Fox News's own report, already on the page, carried the
    video: he meant Iran. It went live wrong. [`tapeProblems`, from 12-26]
