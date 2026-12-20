# Queue scoring: when `claude -p` is not signed in

Max, 2026-12-10: "Everything needs to be able to run on the cloud." The scheduled tasks' environment (LITMUS Shorts) has
`claude -p` signed in, so the meter and the duck reads score there with no change. Project-thread boxes do not
("Claude Code isn't signed in inside this container", measured 2026-12-10). There, `setup.sh` writes
`LITMUS_CLAUDE_BIN=pipeline/tools/claude-queue.py` into `env.sh`, and each model call waits in a queue for the session
to answer.

Prefer not to need this: a thread that wants a Short built should hand the pitch to a one-off task in the LITMUS Shorts
environment (`pipeline/prompts/producer-on-demand.md`). Use the queue only when the build has to stay in the thread.

## How the session answers

1. `export LITMUS_QUEUE=~/q` (the default) before starting `local-meter.mjs` or `duck-read.mjs`.
2. Watch `~/q/pending/*.json`. Each file holds `{model, system, schema, user}`: the meter's own system prompt, the
   user message and the JSON schema of the forced tool call, exactly as `claude -p` would have received them.
3. Answer each one with a subagent (Agent tool, the strongest model the session has; the meter asks for opus). Brief it
   with ONLY the file: "You are the model. Follow this system prompt exactly, read this user message, and return one
   JSON object that satisfies this schema. Return the JSON only." Never add LITMUS context, the clip, earlier answers or
   what the Short is meant to show: the meter's blindness is the point.
4. Validate the answer against `schema` (`python3 -c` with a json-schema check, or by hand for required keys and
   enums), then write it to `~/q/done/<same id>.json` (write to a temp name, then rename). The caller prints it as the
   `structured_output` of a `claude -p` envelope.
5. **Batch per run, not per call (Massie Short 2026-12-19: about 75k tokens per subagent, 97+ calls).** `python3 pipeline/tools/claude-queue.py --batch bundle ~/q bundle.json` moves every pending request into one bundle; ONE subagent (briefed with only that file) returns `answers.json` = `{"<id>": {...}}`; `claude-queue.py --batch answer ~/q answers.json` checks each answer's required keys and writes `done/<id>.json`. Three meter runs means three subagents (one per run), never one per call and never one run's answer reused for another. Better still, ask Max once about a signed-in `claude -p` for cloud runs.

## What the report says

`local-meter.log` and `/local/status` name the scorer as `queue (session subagent; claude -p not signed in)`. REPORT.md
must say the Short was scored through the queue, by how many subagent calls, and on which model.

The queue waits up to `LITMUS_QUEUE_TIMEOUT` seconds (default 3600) per call, then fails the call: the meter reports it
as a model error and the gate fails, so nothing is ever scored silently by something else.
