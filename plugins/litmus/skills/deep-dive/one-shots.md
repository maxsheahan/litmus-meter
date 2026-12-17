# Deep Dive one-shots (copy these)

Both are in litmus-private `litmus-client/src/components/deepdive/data/`. Copy the shape, the section ids and the token
use; never the copy.

## G20 dinner, 2026-12-15 (`2026-12-15.json`), the page that set the design
Max 3:29 PM PT: "this deep dive is fucking awesome... a killer feature." Why it works:
- Headline is the contradiction: "Trump told G20 leaders he doesn't respect some of them. Hours later, Russia posted
  photos of Vance and Rubio laughing with Lavrov."
- The cutoff is the primary source: Zakharova's Telegram post, 9:50 p.m. ET Monday. Reports written before it are not
  counted against it (the first audit had charged three that were).
- The two halves (the remark, the photos) split the reports almost evenly; "About half the reports never reached the
  photos. About half never reached the remark." Only 2 of 27 carried both.
- The verb ladder runs from "chatting" to "shamelessly sucked up to".
- Every count is a token (`{{count_after:photos}}`, `{{both_after:remark,photos}}`), so a regrade cannot leave a stale number.
- Photos used unaltered and credited, on the site only.
What it lacked (now checked): 17 outlets, no played-down line, no coverage record.

## Epstein files veto, 2026-12-17 (`2026-12-17.json`), the page that set the coverage bar
- 31 reports from 27 outlets, NYT, WaPo and WSJ read through Max's subscriptions.
- Headline: "Trump said he vetoed the Epstein files bill to protect victims. Survivors had backed the bill."
- BREAKING as the first line: "Thursday: the House voted 415 to 5 to override the veto." with its source (ABC News).
- Chips by what the report is: "NYT · veto", "NYT · reaction", "NYT · explainer", "Reuters · override push".
- Halves: Trump's reason (victims) against the survivors; only a handful of reports carried the survivors, and the page
  names them.
- Played down: the run counted 14 of 31. The page itself did not say it; the gate test's one-shot adds the record
  (`src/gates/deepDiveSkill.gate.test.ts`), with an illustrative pair (Fox News, no survivors, beside BBC News, which
  carries them). On a real page the `down` half must be a report the story's reader called played down (the gate checks
  it against the story), and from 12-18 every page must carry the line.
What it cost: outlets added in three waves (18, 24, 31) and four full re-reads, and the override sat below the top until
Max asked.
