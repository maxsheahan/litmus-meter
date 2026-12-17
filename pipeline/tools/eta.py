#!/usr/bin/env python3
"""No ETA without a check. Stdlib only.

Max, 2026-12-17: a "10 minutes" ETA was missed and he found out by asking; threads sat idle for hours. An ETA is a promise with a
time to look at it, so the only way to state one is `promise`, which records the deadline in a shared ledger and prints the line
to post, naming the check time. `overdue` lists every promise past its deadline with no `met`/`missed` outcome: run it at the
start of every turn and on every send_later check; each line is a message to Max owed now ("missed: said 12:40, now 12:52, state: ...").

  eta.py promise --what "Cantor re-render" --minutes 10 [--thread T]   prints: ETA 12:40 PM PT for ...; I check at 12:40 PM PT
  eta.py met --id N | eta.py missed --id N --state "what step it is on"
  eta.py overdue                                                         exit 1 and list when any promise is overdue
Ledger: $LITMUS_ETA_FILE, default /mnt/project-files/eta/ledger.json (shared by every thread; falls back to ./eta-ledger.json).
"""
import argparse, datetime, json, os, sys

UTC = datetime.timezone.utc


def ledger_file():
    p = os.environ.get("LITMUS_ETA_FILE")
    if p:
        return p
    d = "/mnt/project-files/eta"
    return os.path.join(d, "ledger.json") if os.path.isdir("/mnt/project-files") else "eta-ledger.json"


def load(path):
    return json.load(open(path)) if os.path.exists(path) else {"promises": []}


def save(led, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    json.dump(led, open(path, "w"), indent=1)


def pt(t):
    from zoneinfo import ZoneInfo
    return t.astimezone(ZoneInfo("America/Los_Angeles")).strftime("%-I:%M %p PT")


def promise(led, what, minutes, thread="", now=None):
    now = now or datetime.datetime.now(UTC)
    due = now + datetime.timedelta(minutes=minutes)
    pid = len(led["promises"]) + 1
    led["promises"].append({"id": pid, "what": what, "thread": thread, "made": now.isoformat(timespec="seconds"),
                            "due": due.isoformat(timespec="seconds"), "outcome": None})
    return pid, f"ETA {pt(due)} for {what}; I check at {pt(due)} and report hit or miss"


def overdue(led, now=None):
    now = now or datetime.datetime.now(UTC)
    return [p for p in led["promises"] if not p["outcome"] and datetime.datetime.fromisoformat(p["due"]) < now]


def main(argv=None):
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("promise"); p.add_argument("--what", required=True); p.add_argument("--minutes", type=int, required=True); p.add_argument("--thread", default="")
    for n in ("met", "missed"):
        m = sub.add_parser(n); m.add_argument("--id", type=int, required=True)
        if n == "missed":
            m.add_argument("--state", required=True)
    sub.add_parser("overdue")
    a = ap.parse_args(argv); path = ledger_file(); led = load(path)
    if a.cmd == "promise":
        if a.minutes < 1:
            print("REFUSED: an ETA needs at least 1 minute and a real deadline"); return 1
        pid, line = promise(led, a.what, a.minutes, a.thread); save(led, path); print(f"[{pid}] {line}"); return 0
    if a.cmd in ("met", "missed"):
        for x in led["promises"]:
            if x["id"] == a.id:
                x["outcome"] = "met" if a.cmd == "met" else "missed: " + a.state; save(led, path); print("recorded"); return 0
        print("no such id"); return 1
    od = overdue(led)
    for x in od:
        print(f"OVERDUE [{x['id']}] {x['what']}: due {pt(datetime.datetime.fromisoformat(x['due']))}; tell Max now whether it landed or what step it is on")
    if not od:
        print("none")
    return 1 if od else 0


if __name__ == "__main__":
    sys.exit(main())
