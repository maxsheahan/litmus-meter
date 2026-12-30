#!/usr/bin/env python3
"""Post one public video to X through litmus-private's x-post.yml, wait for it, and print its result (2026-12-30).

  x_dispatch.py <video_id> <litmus-meter branch> <run folder> [--link]
  x_dispatch.py --check          sign in on GitHub and post nothing
Exit 0: posted; prints {"platform": "x", "url"}. Exit 3: not set up (the X secrets are not in litmus-private yet).
Exit 1: failed; the reason is on stderr. The run folder must be pushed first. Uses gh (REST).
"""
import json, re, subprocess, sys, time, uuid

API = "repos/maxsheahan/litmus-private/actions/"
WORKFLOW = API + "workflows/x-post.yml/"


def gh(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-300:])
    return r.stdout


def parse(log):
    """The last X_RESULT in a job log, or None. A step's echoed source never matches: the marker must be followed by valid JSON."""
    for m in reversed(re.findall(r"X_RESULT (\{.*\})\s*$", log, re.M)):
        try:
            return json.loads(m)
        except ValueError:
            continue
    return None


def outcome(res):
    """(exit code, stdout line or None, stderr line or None) for a workflow result."""
    status = (res or {}).get("status")
    if status == "posted":
        return 0, json.dumps({"platform": "x", "url": res["url"]}), res.get("warning")
    if status == "ready":
        return 0, json.dumps({"platform": "x", "ready": True, "account": res.get("account")}), None
    if status == "not set up":
        return 3, None, "X is not set up: litmus-private needs the secrets " + ", ".join(res.get("missing", []))
    return 1, None, "x_dispatch: " + ((res or {}).get("error") or "the run gave no result; look at @litmusnewshq before posting again")


def main(argv, sleep=time.sleep):
    check, link = "--check" in argv, "--link" in argv
    args = [a for a in argv if not a.startswith("--")]
    if not check and len(args) != 3:
        sys.exit(__doc__)
    tag = uuid.uuid4().hex[:12]
    inputs = {"mode": "check" if check else "post", "tag": tag}
    if not check:
        inputs.update(video_id=args[0], branch=args[1], folder=args[2], as_link=str(link).lower())
    try:
        gh("-X", "POST", WORKFLOW + "dispatches", "-f", "ref=main", *[x for k, v in inputs.items() for x in ("-f", f"inputs[{k}]={v}")])
        run, waited = None, 0
        while waited < 1500:
            sleep(5); waited += 5
            if run is None:
                runs = json.loads(gh(WORKFLOW + "runs?per_page=10"))["workflow_runs"]
                run = next((r["id"] for r in runs if tag in r["display_title"]), None)
                if run is None and waited >= 120:
                    raise RuntimeError("the GitHub run did not start in 2 minutes")
            elif json.loads(gh(f"{API}runs/{run}"))["status"] == "completed":
                break
        else:
            raise RuntimeError(f"run {run} is still going; look at @litmusnewshq before posting again")
        job = json.loads(gh(f"{API}runs/{run}/jobs"))["jobs"][0]["id"]
        code, out, err = outcome(parse(gh(f"{API}jobs/{job}/logs")))
    except RuntimeError as e:
        sys.exit(f"x_dispatch: {e}")
    if err: print(err, file=sys.stderr)
    if out: print(out)
    sys.exit(code)


if __name__ == "__main__":
    main(sys.argv[1:])
