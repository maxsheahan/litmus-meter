# Your task (reader, D1 ducked the question)

Your folder is `/Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/scoring/duck/r2`. Everything you need is in it.

Read METHOD.md section "Reading three: ducked the question (D1, spoken answers)" in full, including its worked calls
and traps; it is your whole method. You may read the rest of METHOD.md for its general rules ("What stays fixed").
Then read lines.json: spoken answers in groups; each group is one answer, with its setting (`setting`,
`context_before`, `note`) and the question just before it (`said_before`). Read each group's whole answer before any line.
Each group is read on its own lines only. Several groups are successive answers in one exchange (z1 to z4, b1 and b2);
read each as its own answer to its own question.

Write `out/ducks.json` in the form the method gives, one entry per line id across all groups, every id exactly once.
Copy `asked`, `words` and `answer_words` exactly, word for word, from said_before / the line.
Then, from this folder, run the compute tool (it checks your words and makes every label):
  cd /Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/scoring/duck/r2 && /Users/maxsheahan/LITMUS2/.claude/worktrees/scoring-rebuild/litmus-server/node_modules/.bin/tsx kit/scripts/inhouse/v2/compute-v2.mts duck . > out/first-run.txt 2>&1; cat out/first-run.txt
Save that first output untouched (the command above does it), fix only what it reports, and run the command again
without the redirect until it exits 0 or what remains is something you cannot fix honestly:
  cd /Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/scoring/duck/r2 && /Users/maxsheahan/LITMUS2/.claude/worktrees/scoring-rebuild/litmus-server/node_modules/.bin/tsx kit/scripts/inhouse/v2/compute-v2.mts duck .

Write only inside `out/`. Never edit lines.json, sheets, the method file or anything under kit/; your result is scored
from the original files, and a folder whose inputs were edited is refused. Open nothing outside this folder. No web.
Say in your last message whether the final run exited 0 and, if not, what remains and why. Then list, per group,
each line id with the label compute gave it.
