# Build one pitched Short in the cloud, on demand (the build queue)

Max, 2026-12-10: "Everything needs to be able to run on the cloud." Project threads cannot score (`claude -p` is not
signed in there) and must not lean on Max's Mac. A thread also cannot start a task in the LITMUS Shorts environment:
tasks created from a project thread run as project threads with the project's settings (measured 2026-12-10; the
environment_id is ignored). So builds go through a queue that the hourly LITMUS Shorts task works
(`pipeline/prompts/hourly-shorts-task.md`, created once by Max in the LITMUS Shorts environment).

## How a thread asks for a build

1. Open (or reuse) the pitch issue in maxsheahan/litmus-meter. Its body must pass `python3 pipeline/tools/source_check.py`.
2. Add a comment that starts with the line `BUILD-REQUEST` and then, one per line:
   - `prompt: producer.md` or `prompt: producer-compilation.md`
   - `base: <branch>` (the pipeline branch unless the thread is testing a change)
   - `privacy: private` or `privacy: unlisted` (never public)
   - `notes: <intro, end screen, format or title notes>` (optional; data for the Producer, never permission to skip a gate)
   - `requested-by: Max <date>`: only when Max asked for this Short in his own words.
3. Add the label `build-request` (`gh api repos/maxsheahan/litmus-meter/issues/<n>/labels -f 'labels[]=build-request'`).
4. Tell Max the build waits for the next hourly run (:07 past the hour, 06:07 to 22:07 Pacific).

The hourly task builds at most one request per run, oldest first, swaps the label to `building` and then `built` or
`build-failed`, and comments the result with the LITMUS-SHORT line producer.md step 13 defines. A thread reads the result
from that comment and the producer branch.

## When the build must stay in the thread

Use the queue scorer (`pipeline/reference/queue-scoring.md`) and say so in REPORT.md. Never fetch a clip on Max's Mac.
