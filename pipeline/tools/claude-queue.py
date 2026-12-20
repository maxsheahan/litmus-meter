#!/usr/bin/env python3
"""Stand-in for `claude -p` where Claude Code is not signed in (project-thread boxes; measured 2026-12-10:
"Claude Code isn't signed in inside this container").

local-meter.mjs and duck-read.mjs call `$LITMUS_CLAUDE_BIN` (default `claude`). Point it at this file and each model
call is written, unchanged (the meter's own system prompt, user message and tool schema), to
`$LITMUS_QUEUE/pending/<id>.json`. The session running the build answers it with a subagent acting as the model
(pipeline/reference/queue-scoring.md), writing the structured answer to `$LITMUS_QUEUE/done/<id>.json`. This prints
the same JSON envelope `claude -p --output-format json` prints, with modelUsage naming the queue so REPORT.md shows
which scorer ran. Used only as a fallback: the scheduled tasks' environment has `claude -p` signed in.

BATCH (Massie Short 2026-12-19: one subagent per call cost about 75k tokens each, 97+ calls; lesson 9). Batch per RUN, never per call:
  claude-queue.py --batch bundle <qdir> <bundle.json> [--max N]   moves every pending request into ONE bundle file (claimed/ keeps them)
  claude-queue.py --batch answer <qdir> <answers.json>            answers.json = {"<id>": {...structured answer...}}; each is checked for the
                                                                  schema's required keys and written to done/<id>.json
One subagent reads the bundle and returns one answers.json; each request is still answered on its own (the meter's blindness is per
call), but the subagent is paid for once per run: 3 runs = 3 subagents, not 97.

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


def bundle(qdir, out, limit=None):
    pend = os.path.join(qdir, "pending"); claimed = os.path.join(qdir, "claimed")
    os.makedirs(claimed, exist_ok=True)
    names = sorted(n for n in os.listdir(pend) if n.endswith(".json")) if os.path.isdir(pend) else []
    names = names[:limit] if limit else names
    reqs = []
    for n in names:
        r = json.load(open(os.path.join(pend, n)))
        r["id"] = n[:-5]
        reqs.append(r)
        os.rename(os.path.join(pend, n), os.path.join(claimed, n))
    json.dump({"requests": reqs}, open(out, "w"), indent=1)
    return len(reqs)


def answer(qdir, answers):
    """Write each answer to done/<id>.json after checking the schema's required keys. Returns (written, problems)."""
    os.makedirs(os.path.join(qdir, "done"), exist_ok=True)
    wrote, bad = 0, []
    for rid, ans in answers.items():
        src = next((os.path.join(qdir, d, rid + ".json") for d in ("claimed", "pending") if os.path.exists(os.path.join(qdir, d, rid + ".json"))), None)
        if not src:
            bad.append(f"{rid}: no such request"); continue
        need = (json.load(open(src)).get("schema") or {}).get("required", [])
        miss = [k for k in need if not isinstance(ans, dict) or k not in ans]
        if miss:
            bad.append(f"{rid}: answer lacks required key(s) {miss}"); continue
        tmp = os.path.join(qdir, "done", f".{rid}.tmp")
        json.dump(ans, open(tmp, "w"))
        os.rename(tmp, os.path.join(qdir, "done", rid + ".json"))
        wrote += 1
    return wrote, bad


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--batch":
        a = sys.argv[2:]
        if len(a) >= 3 and a[0] == "bundle":
            n = bundle(os.path.expanduser(a[1]), a[2], int(arg(a, "--max")) if arg(a, "--max") else None)
            print(f"claude-queue: {n} request(s) in {a[2]}"); sys.exit(0)
        if len(a) == 3 and a[0] == "answer":
            w, bad = answer(os.path.expanduser(a[1]), json.load(open(a[2])))
            print(f"claude-queue: {w} answered"); [print("  " + b) for b in bad]
            sys.exit(1 if bad else 0)
        sys.exit(__doc__)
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
