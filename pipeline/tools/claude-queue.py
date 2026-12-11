#!/usr/bin/env python3
"""Stand-in for `claude -p` where Claude Code is not signed in (project-thread boxes; measured 2026-12-10:
"Claude Code isn't signed in inside this container").

local-meter.mjs and duck-read.mjs call `$LITMUS_CLAUDE_BIN` (default `claude`). Point it at this file and each model
call is written, unchanged (the meter's own system prompt, user message and tool schema), to
`$LITMUS_QUEUE/pending/<id>.json`. The session running the build answers it with a subagent acting as the model
(pipeline/reference/queue-scoring.md), writing the structured answer to `$LITMUS_QUEUE/done/<id>.json`. This prints
the same JSON envelope `claude -p --output-format json` prints, with modelUsage naming the queue so REPORT.md shows
which scorer ran. Used only as a fallback: the scheduled tasks' environment has `claude -p` signed in.

Env: LITMUS_QUEUE (default ~/q), LITMUS_QUEUE_TIMEOUT seconds (default 3600). Stdlib only.
"""
import json, os, sys, time, uuid


def arg(argv, name):
    return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else None


def request(argv, stdin_text):
    return {"model": arg(argv, "--model"), "system": arg(argv, "--system-prompt"),
            "schema": json.loads(arg(argv, "--json-schema") or "{}"), "user": stdin_text}


def enqueue(qdir, req):
    rid = time.strftime("%H%M%S") + "-" + uuid.uuid4().hex[:6]
    os.makedirs(os.path.join(qdir, "pending"), exist_ok=True)
    os.makedirs(os.path.join(qdir, "done"), exist_ok=True)
    tmp = os.path.join(qdir, "pending", f".{rid}.tmp")
    with open(tmp, "w") as f:
        json.dump(req, f, indent=1)
    os.rename(tmp, os.path.join(qdir, "pending", f"{rid}.json"))  # atomic: answerers never see half a request
    return rid


def wait(qdir, rid, timeout, poll=2.0):
    done = os.path.join(qdir, "done", f"{rid}.json")
    t0 = time.time()
    while not os.path.exists(done):
        if time.time() - t0 > timeout:
            return None
        time.sleep(poll)
    time.sleep(0.2)
    with open(done) as f:
        return json.load(f)


def envelope(answer):
    return {"type": "result", "result": "", "structured_output": answer,
            "modelUsage": {"queue (session subagent; claude -p not signed in)": {}}}


def main():
    qdir = os.path.expanduser(os.environ.get("LITMUS_QUEUE", "~/q"))
    timeout = float(os.environ.get("LITMUS_QUEUE_TIMEOUT", "3600"))
    rid = enqueue(qdir, request(sys.argv[1:], sys.stdin.read()))
    ans = wait(qdir, rid, timeout)
    if ans is None:
        sys.stderr.write(f"claude-queue: no answer for {rid} within {int(timeout)} s\n")
        sys.exit(1)
    print(json.dumps(envelope(ans)))


if __name__ == "__main__":
    main()
