#!/usr/bin/env python3
"""render_run: check the spec BEFORE the render, then run the render and its side jobs at the same time. Stdlib only.

Max 2026-12-17: a 2-minute Bessent re-render took 30 minutes. The caption punctuation check ran after the body render, so one
punctuation fix cost a second full render; and the cover, mix and caption steps waited for the render instead of running beside it.

  render_run.py --spec dash-spec.json [--meter spec-v1.json] [--template T] [--flags "F"] [--out body.mp4]
                [--job "cover=<shell command>"]... -- <render command and args>

1. Pre-render checks on the spec (no render starts if any fails): punct.py (every speaker turn ends in . ? !, a question reads as
   a question) and, with --meter, check_marks.py (an underline never points against the meter's call; fake-news dismissals are
   played down).
2. With --out and --template, work_cache.py render-status: an unchanged spec/template/flags and an existing --out skip the render.
3. The render and every --job run concurrently; the run waits for all, prints each one's seconds, exits 1 if any failed, and on a
   good render writes the render stamp. Timings go to <out>.timing.json (or render-timing.json).
"""
import argparse, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import punct, check_marks, work_cache


def pre_problems(spec_path, meter_path=None):
    spec = json.load(open(spec_path))
    out = [f"caption punctuation: {p}" for p in punct.problems(spec.get("pages", []))]
    if meter_path:
        out += [f"marks: {p}" for p in check_marks.problems(spec, json.load(open(meter_path)))]
    return out


def run_jobs(jobs, render_cmd=None, skip_render=False):
    """jobs: {name: shell command}. Runs everything at once; returns {name: (returncode, seconds)}."""
    procs, t0 = {}, time.time()
    if render_cmd and not skip_render:
        procs["render"] = (subprocess.Popen(render_cmd), time.time())
    for n, c in jobs.items():
        procs[n] = (subprocess.Popen(c, shell=True), time.time())
    res = {}
    for n, (p, st) in procs.items():
        rc = p.wait(); res[n] = (rc, round(time.time() - st, 1))
    res["_wall"] = (0, round(time.time() - t0, 1))
    return res


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = []
    if "--" in argv:
        i = argv.index("--"); argv, cmd = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True); ap.add_argument("--meter"); ap.add_argument("--template"); ap.add_argument("--flags", default="")
    ap.add_argument("--out"); ap.add_argument("--job", action="append", default=[])
    a = ap.parse_args(argv)
    bad = pre_problems(a.spec, a.meter)
    if bad:
        print("REFUSED before render (fix the spec, nothing was rendered):\n  " + "\n  ".join(bad)); return 1
    skip = False
    if a.out and a.template:
        key = work_cache.render_key(open(a.spec, "rb").read(), open(a.template, "rb").read(), a.flags)
        skip = work_cache.render_fresh(a.out, key)
        if skip:
            print(f"render skipped: {a.out} is fresh (spec, template and flags unchanged)")
    jobs = {}
    for j in a.job:
        n, _, c = j.partition("=")
        jobs[n.strip()] = c
    res = run_jobs(jobs, cmd or None, skip)
    for n, (rc, s) in res.items():
        if n != "_wall":
            print(f"{'ok  ' if rc == 0 else 'FAIL'} {n}: {s} s (exit {rc})")
    print(f"wall time {res['_wall'][1]} s")
    json.dump({n: {"rc": rc, "seconds": s} for n, (rc, s) in res.items()}, open((a.out or "render") + ".timing.json", "w"), indent=1)
    failed = [n for n, (rc, _) in res.items() if n != "_wall" and rc != 0]
    if failed:
        print("FAILED: " + ", ".join(failed)); return 1
    if cmd and not skip and a.out and a.template:
        open(work_cache.stamp_path(a.out), "w").write(key + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
