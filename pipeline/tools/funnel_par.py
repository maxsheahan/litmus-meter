#!/usr/bin/env python3
"""funnel_par: run the dash2 funnel's independent steps at the same time, and fail the run if they ran one after another. Stdlib only.

Max 2026-12-17/18: a Short took 68 minutes; target about 35. Steps with no data dependency waited for each other. Three groups are
parallel BY DEFAULT (producer.md step 5-dash2 item 7):
  analysis-meter  after the transcript: `litmus_analysis analyze` (dash2 analysis) beside the three meter scoring runs
  body-side       once dash-spec.json and spec-v1.json exist: the dash2 body render beside intro, thumbnail and the end screen
                  (the end screen takes its background from the clip's last footage frame, not from body.mp4, so it need not wait)
  audit-rubric    after the final file: the independent audit beside the rubric's machine rows

  funnel_par.py run <group> --dir <run-dir> --job "name=<shell command>" [--job ...]   run the jobs together, record timing
  funnel_par.py mark <group> --dir <run-dir> --job name --start|--end [--rc N]         record a job that is not a shell command (the audit subagent)
  funnel_par.py waive <group> --dir <run-dir> --reason "<why>"                         a group that cannot run in parallel this time, said out loud
  funnel_par.py verify --dir <run-dir>                                                 exit 1 unless every group ran >= 2 jobs overlapping, or is waived

Timing lives in <run-dir>/funnel-timing.json and is committed with the run; the weekly review reads it.
"""
import argparse, json, os, subprocess, sys, time

GROUPS = ("analysis-meter", "body-side", "audit-rubric")
MIN_JOBS = 2
START_SKEW = 120.0


def _path(d): return os.path.join(d, "funnel-timing.json")


def load(d):
    try: return json.load(open(_path(d)))
    except (OSError, ValueError): return {"groups": {}, "waived": {}}


def save(d, t):
    os.makedirs(d, exist_ok=True)
    tmp = _path(d) + ".tmp"; json.dump(t, open(tmp, "w"), indent=1); os.replace(tmp, _path(d))


def record(d, group, name, start=None, end=None, rc=None):
    t = load(d); j = t["groups"].setdefault(group, {}).setdefault(name, {})
    if start is not None: j["start"] = start
    if end is not None: j["end"] = end
    if rc is not None: j["rc"] = rc
    save(d, t)


def run_group(d, group, jobs):
    """jobs {name: shell cmd}. Starts all at once, waits for all. Returns {name: rc}."""
    procs = {}
    for n, c in jobs.items():
        st = time.time(); record(d, group, n, start=st)
        procs[n] = (subprocess.Popen(c, shell=True), st)
    rcs = {}
    for n, (p, st) in procs.items():
        rcs[n] = p.wait(); record(d, group, n, end=time.time(), rc=rcs[n])
    return rcs


def overlap(jobs):
    """Seconds during which at least two jobs were running at once (0 if they ran one after another)."""
    ev = []
    for j in jobs.values():
        if "start" in j and "end" in j: ev += [(j["start"], 1), (j["end"], -1)]
    ev.sort(); n, last, tot = 0, None, 0.0
    for ts, dv in ev:
        if n >= 2 and last is not None: tot += ts - last
        n += dv; last = ts
    return round(tot, 1)


def problems(d, groups=GROUPS):
    t = load(d); out = []
    for g in groups:
        if g in t.get("waived", {}):
            if not str(t["waived"][g]).strip(): out.append(f"{g}: waiver has no reason")
            continue
        jobs = t["groups"].get(g)
        if not jobs: out.append(f"{g}: never recorded (run it with funnel_par.py run/mark, or waive it with a reason)"); continue
        done = {n: j for n, j in jobs.items() if "start" in j and "end" in j}
        if len(done) < MIN_JOBS: out.append(f"{g}: only {len(done)} finished job(s), need {MIN_JOBS}"); continue
        if overlap(done) <= 0: out.append(f"{g}: the jobs ran one after another (no overlap)")
        elif g == "analysis-meter":
            # Massie lesson 21: analysis was started only after the meter had finished and a 1-second overlap passed the gate. The analysis
            # needs only the transcript, so it starts with the meter: starts within START_SKEW s, overlap at least half of the shorter job.
            starts = sorted(j["start"] for j in done.values())
            shorter = min(j["end"] - j["start"] for j in done.values())
            if starts[1] - starts[0] > START_SKEW:
                out.append(f"{g}: the second job started {starts[1] - starts[0]:.0f} s after the first (limit {START_SKEW:.0f} s): start analysis in the background at step 4, beside the meter")
            elif shorter > 0 and overlap(done) < 0.5 * shorter:
                out.append(f"{g}: the jobs overlapped {overlap(done):.0f} s of the shorter job's {shorter:.0f} s (need half)")
        bad = [n for n, j in done.items() if j.get("rc") not in (None, 0)]
        if bad: out.append(f"{g}: failed job(s) {', '.join(bad)}")
    return out


def summary(d, group):
    jobs = load(d)["groups"].get(group, {}); done = {n: j for n, j in jobs.items() if "start" in j and "end" in j}
    if not done: return ""
    wall = max(j["end"] for j in done.values()) - min(j["start"] for j in done.values())
    ser = sum(j["end"] - j["start"] for j in done.values())
    return f"{group}: wall {wall:.0f}s, one-after-another would be {ser:.0f}s " + ", ".join(f"{n} {j['end']-j['start']:.0f}s" for n, j in done.items())


def main(argv=None):
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("run", "mark", "waive"):
        p = sub.add_parser(c); p.add_argument("group", choices=GROUPS); p.add_argument("--dir", required=True)
        if c == "run": p.add_argument("--job", action="append", required=True)
        if c == "mark":
            p.add_argument("--job", required=True); p.add_argument("--start", action="store_true"); p.add_argument("--end", action="store_true"); p.add_argument("--rc", type=int)
        if c == "waive": p.add_argument("--reason", required=True)
    v = sub.add_parser("verify"); v.add_argument("--dir", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "run":
        jobs = {}
        for s in a.job:
            n, _, c = s.partition("=")
            if not c: print(f"bad --job {s!r}: want name=command"); return 2
            jobs[n] = c
        if len(jobs) < MIN_JOBS: print(f"a parallel group needs at least {MIN_JOBS} jobs"); return 2
        rcs = run_group(a.dir, a.group, jobs); print(summary(a.dir, a.group))
        bad = [n for n, r in rcs.items() if r]
        if bad: print("FAILED: " + ", ".join(bad)); return 1
        return 0
    if a.cmd == "mark":
        now = time.time()
        if a.start: record(a.dir, a.group, a.job, start=now)
        if a.end: record(a.dir, a.group, a.job, end=now, rc=a.rc if a.rc is not None else 0)
        return 0
    if a.cmd == "waive":
        if not a.reason.strip(): print("a waiver needs a reason"); return 2
        t = load(a.dir); t.setdefault("waived", {})[a.group] = a.reason; save(a.dir, t); print(f"waived {a.group}: {a.reason}"); return 0
    bad = problems(a.dir)
    for g in GROUPS: s = summary(a.dir, g); print(s) if s else None
    if bad: print("FUNNEL NOT PARALLEL:\n  " + "\n  ".join(bad)); return 1
    print("funnel_par: PASS"); return 0


if __name__ == "__main__":
    sys.exit(main())
