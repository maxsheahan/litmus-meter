#!/usr/bin/env python3
# Queue shim for `claude -p` (the container's Claude Code is not signed in). Writes the meter's exact system prompt,
# user message and schema to ~/q/pending/<id>.json and waits for ~/q/done/<id>.json, answered by a Claude subagent
# acting as the model. Prints the same JSON envelope `claude -p --output-format json` prints.
import sys, json, os, time, uuid
a = sys.argv[1:]
def arg(n):
    return a[a.index(n)+1] if n in a else None
req = {"model": arg("--model"), "system": arg("--system-prompt"), "schema": json.loads(arg("--json-schema") or "{}"), "user": sys.stdin.read()}
rid = time.strftime("%H%M%S") + "-" + uuid.uuid4().hex[:6]
Q = os.path.expanduser("~/q")
tmp = f"{Q}/pending/.{rid}.tmp"; json.dump(req, open(tmp, "w"), indent=1); os.rename(tmp, f"{Q}/pending/{rid}.json")
t0 = time.time()
while not os.path.exists(f"{Q}/done/{rid}.json"):
    if time.time() - t0 > 3600: print(json.dumps({"result": "timeout"})); sys.exit(1)
    time.sleep(2)
time.sleep(0.5)
ans = json.load(open(f"{Q}/done/{rid}.json"))
print(json.dumps({"type": "result", "result": "", "structured_output": ans, "modelUsage": {"claude-opus-5-5 (subagent via queue shim)": {}}}))
