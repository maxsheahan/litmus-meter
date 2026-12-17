# Just the facts: rubric, one-shots, anti-patterns

Max, 2026-12-17: "every fact's important, not just the big ones" (e.g. how many people are named vs redacted) and "create like a
rubric for these facts, one-shots, and anti-patterns." Applies to the block at the top of every Deep Dive page (and the same
block on headlines videos). Scripted in `pipeline/tools/facts_block.py` (`validate`, `claim_tests`, `completeness`, `grade`) and
mirrored in litmus-private `deepDiveSkill.ts` `justFactsProblems`. Grade a page: `python pipeline/tools/facts_block.py --grade <data.json>`.
Pages dated 2026-12-18 and later fail the build on any FAIL row; the 12-17 veto page is graded, not failed.

## Rubric (every row PASS, no partial credit)
| # | Row | Check |
|---|---|---|
| R1 | Shape | One who-is line per named person; 3-5 sourced facts; https source on every line; 200 characters at most; no spin word, question or exclamation. `validate` |
| R2 | Stated reasons tested | Each reason or claim the story turns on has `justFacts.tests` pointing at the fact line that tests it; if no report gives the number, the line says "No report we read counts ..." and is marked `noSource`. `claim_tests` |
| R3 | Latest outcome | Every number in the BREAKING line is in the block. A block describing yesterday's state after today's outcome is wrong. `completeness` K1 |
| R4 | Everything the reports share | Every fact-map entry carried by 3+ reports has `justFacts.covers[id]`: either `{line: "facts:N"}` (that line holds every number of the entry) or `{omit: <reason, 15+ characters>}`. `completeness` K2 |
| R5 | No padding | `covers` names only ids that exist in the fact map. K3 |

R2 and R4 are the "every fact counts" rows: a small number that tests a stated reason, or that most reports repeat, is in the
block unless someone wrote down why not. Whether a fact is TRUE stays with the audit (primary source, read in full).

## One-shots (copy the move, never the words)
- **Test the reason with a number.** Claim: Trump's veto message says the bill exposes victims. Line: "Lawyers for Epstein's
  accusers told a New York judge that sloppy redactions had turned the lives of 'nearly 100 victims' upside down. No report we
  read counts how many victims' names are in the files." (R2, marked noSource; the honest line when nobody counts.)
- **Latest outcome in the block.** "The House overrode the veto 415 to 5 on Dec. 17; the Senate voted 98 to 1." The vote the
  page leads with and the block leads with are the same vote. (R3)
- **Contested figure, all of it.** "Reports differ on how much is unreleased: the Justice Department says it holds 6 million pages and
  will release about half (CBS News); Rep. Massie says over 3 million are withheld (NBC News)." Never one number picked for the
  reader. (R4)
- **The claim and its counterweight side by side.** "Trump said the Justice Department has released more than 3.5 million pages
  (NewsNation)." then the withheld line above. (R4)
- **Who-is line.** "Rep. Thomas Massie sponsored the bill. He is a Kentucky Republican." Office, what it does, one documented fact.

## Anti-patterns (each is a FAIL row or a plain-sentence rule)
1. **Yesterday's outcome (12-17 veto).** The block said the bill "would have become law" after Congress overrode the veto. [R3]
2. **The big number only.** The block gave 419-4 and said nothing of the 3.5 million pages Trump cited, the 2.5 to 3 million
   still unreleased, or the people Trump's message named. [R4]
3. **A stated reason with no test.** "To protect victims" stood with nothing that measures it. [R2]
4. **Picking one number when reports disagree.** Two figures, two sources, both in the line. Averaging or choosing is spin.
5. **An invented figure to fill a gap.** No report counts it: say so, mark noSource, never estimate. [R2]
6. **A secondary source for a primary fact.** Cite the document, vote or filing when one exists; the outlet only for what only the outlet has.
7. **"Not important" as the omit reason.** An omit reason names where the fact lives instead (the story body, the cards) or why it
   is not verifiable. [R4 reason length; the reviewer reads it]
8. **Spin in a fact line** ("wild", "last-minute bid"): the line states what happened, the headline is the outlet's. [R1]
