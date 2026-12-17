#!/usr/bin/env python3
"""Reuse finished work: a score is redone only when what it read changed; a render only when what it drew changed. Stdlib only.

Max, 2026-12-17: "it tried to do all 4 cuts and rescore them. We talked about this yesterday ... we don't need to rescore
everything if we're just changing one thing." A template or render-setting change cannot reach a score, so a score is keyed by
the plan (brief + lines) + model + the scoring code, never by the template or render flags; a render is keyed by the spec, the
template file's bytes and the render flags. Each cut has its own run folder, so each cut has its own cache.

  work_cache.py score-status PLAN --run RUN [--model opus]      CACHED <dir> (exit 0) or SCORE (exit 10)
  work_cache.py score-store  PLAN --run RUN [--model M] FILE... copies the score files (dial-*.json, readings-*.json, ...) into the cache
  work_cache.py score-restore PLAN --run RUN --to DIR [--model M]
  work_cache.py rescore-guard PLAN --run RUN [--model M] [--force-rescore "<reason>"]
        run it before starting the meter: exit 1 REFUSED when the cut's scores are cached for this exact plan, so a re-render
        that only changed a template, a flag or a caption timing cannot start a rescore. A real reason (the plan text changed is
        automatic; "scorer changed" is automatic) is never needed; --force-rescore is for "I distrust the stored scores" and
        is written to RUN/rescore-reasons.log.
  work_cache.py render-status --spec SPEC --template T --flags "F" --out OUT   FRESH (exit 0) or RENDER (exit 10)
  work_cache.py render-stamp  --spec SPEC --template T --flags "F" --out OUT   call after a render succeeds
"""
import argparse, hashlib, json, os, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SCORER_FILES = ("scripts/shorts/score-key-par.mjs", "scripts/shorts/readings-key.mjs", "pipeline/tools/combine3.py", "pipeline/tools/verdict3.py",
                "pipeline/tools/local-meter.mjs")


def _h(*parts):
    h = hashlib.sha256()
    for p in parts:
        b = p if isinstance(p, bytes) else str(p).encode()
        h.update(len(b).to_bytes(8, "big")); h.update(b)
    return h.hexdigest()


def scorer_fingerprint(repo=REPO):
    parts = []
    for rel in SCORER_FILES:
        p = os.path.join(repo, rel)
        parts.append(rel + ":" + (hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else "absent"))
    srv = os.path.join(repo, "server")
    for root, _, files in sorted(os.walk(srv)):
        for f in sorted(files):
            if f.endswith(".ts"):
                p = os.path.join(root, f)
                parts.append(os.path.relpath(p, repo) + ":" + hashlib.sha256(open(p, "rb").read()).hexdigest())
    return _h(*parts)


def plan_text(plan):
    """What the scorer reads: each group's brief and line ids and words. Order matters; nothing else does."""
    out = []
    for g in plan:
        out.append([g.get("group"), g.get("brief"), [[l.get("id"), l.get("text")] if isinstance(l, dict) else l for l in g.get("lines", [])]])
    return json.dumps(out, sort_keys=True)


def score_key(plan, model="opus", fingerprint=None):
    return _h("score/1", plan_text(plan), model, fingerprint if fingerprint is not None else scorer_fingerprint())[:24]


def score_dir(run, key):
    return os.path.join(run, "score-cache", key)


def render_key(spec_bytes, template_bytes, flags):
    return _h("render/1", spec_bytes, template_bytes, " ".join(str(flags).split()))[:24]


def stamp_path(out):
    return out + ".render-stamp"


def render_fresh(out, key):
    sp = stamp_path(out)
    return os.path.isfile(out) and os.path.getsize(out) > 0 and os.path.isfile(sp) and open(sp).read().strip() == key


def guard(plan, run, model="opus", force=None, fingerprint=None):
    """Returns (ok, message). Refuses a rescore of a plan whose scores are already stored."""
    d = score_dir(run, score_key(plan, model, fingerprint))
    stored = os.path.isdir(d) and bool(os.listdir(d))
    if not stored:
        return True, "no stored score for this exact plan: scoring is needed"
    if force and force.strip():
        os.makedirs(run, exist_ok=True)
        open(os.path.join(run, "rescore-reasons.log"), "a").write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {force.strip()}\n")
        return True, f"forced rescore, reason logged: {force.strip()}"
    return False, (f"REFUSED: this cut's plan, model and scoring code are unchanged and its scores are stored in {d}; a template, render "
                   f"flag or timing change does not touch a score. Restore them with score-restore and re-render. If you distrust the "
                   f"stored scores, pass --force-rescore \"<why>\"")


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("score-status", "score-store", "score-restore", "rescore-guard"):
        s = sub.add_parser(name); s.add_argument("plan"); s.add_argument("--run", required=True); s.add_argument("--model", default="opus")
        if name == "score-store":
            s.add_argument("files", nargs="+")
        if name == "score-restore":
            s.add_argument("--to", required=True)
        if name == "rescore-guard":
            s.add_argument("--force-rescore")
    for name in ("render-status", "render-stamp"):
        s = sub.add_parser(name)
        for a in ("spec", "template", "out"):
            s.add_argument("--" + a, required=True)
        s.add_argument("--flags", default="")
    a = ap.parse_args(argv)
    if a.cmd.startswith("render"):
        key = render_key(open(a.spec, "rb").read(), open(a.template, "rb").read(), a.flags)
        if a.cmd == "render-stamp":
            open(stamp_path(a.out), "w").write(key + "\n"); print("stamped " + key); return 0
        if render_fresh(a.out, key):
            print(f"FRESH {a.out}: the spec, template and flags are unchanged since it was drawn"); return 0
        print("RENDER"); return 10
    plan = json.load(open(a.plan)); key = score_key(plan, a.model); d = score_dir(a.run, key)
    if a.cmd == "score-status":
        if os.path.isdir(d) and os.listdir(d):
            print(f"CACHED {d}"); return 0
        print("SCORE"); return 10
    if a.cmd == "score-store":
        os.makedirs(d, exist_ok=True)
        for f in a.files:
            shutil.copyfile(f, os.path.join(d, os.path.basename(f)))
        print(f"stored {len(a.files)} file(s) in {d}"); return 0
    if a.cmd == "score-restore":
        if not (os.path.isdir(d) and os.listdir(d)):
            print("nothing stored for this plan"); return 1
        os.makedirs(a.to, exist_ok=True)
        for f in os.listdir(d):
            shutil.copyfile(os.path.join(d, f), os.path.join(a.to, f))
        print(f"restored {len(os.listdir(d))} file(s) to {a.to}"); return 0
    ok, msg = guard(plan, a.run, a.model, a.force_rescore)
    print(msg); return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
