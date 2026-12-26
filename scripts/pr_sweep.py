#!/usr/bin/env python3
"""PR sweep: merge green PRs, and once a day report what is stuck.

Deterministic, stdlib only, no AI calls. Identical in litmus-private, litmus-meter
and second-brain-v2; the repo comes from GITHUB_REPOSITORY (or --repo).
Talks to GitHub through `gh api` (REST only; no GraphQL, no `gh pr`).

  python scripts/pr_sweep.py --merge   [--dry-run]   # default
  python scripts/pr_sweep.py --report  [--dry-run]

MERGE: for each open, non-draft PR, squash-merge only if every condition holds:
  mergeable_state is "clean"; no hold/wip/do-not-merge in title or labels; every
  check run on the head sha is completed with success/neutral/skipped (this
  workflow's own run is ignored); and either at least one check run exists, or the
  repo has no CI workflow at all and the PR is older than 5 minutes with no
  pending/failed commit statuses. A refusal is logged to the job summary and not
  retried; the next scheduled sweep looks again.
REPORT: open PRs older than 30 min and what blocks them; branches ahead of main
  with commits in the last 7 days and no open or merged PR; PRs merged in 24 h.
  Opens ONE issue "PR sweep YYYY-MM-DD" (label pr-sweep, assigned to the owner)
  only if there is a blocked PR or an orphan branch.
What this does not prove: "green" is GitHub's own mergeable_state plus check runs.
It cannot know a required reviewer you forgot to configure.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

OWNER_LOGIN = "maxsheahan"
LABEL = "pr-sweep"
PACIFIC = ZoneInfo("America/Los_Angeles")
OK_CONCLUSIONS = {"success", "neutral", "skipped"}
HOLD_RE = re.compile(r"\b(hold|wip|do[- ]not[- ]merge|do-not-merge|dnm)\b", re.I)
SELF_CHECK_NAMES = {"pr-sweep"}  # the job name in pr-sweep.yml; never wait on ourselves
NON_CI_WORKFLOW_PATHS = {".github/workflows/pr-sweep.yml", ".github/workflows/vault-receipt.yml"}
NO_CI_MIN_AGE = dt.timedelta(minutes=5)
REPORT_MIN_AGE = dt.timedelta(minutes=30)
ORPHAN_WINDOW = dt.timedelta(days=7)
LIVE_MAX_AGE = dt.timedelta(days=3)
# Branch ignore rules (see ignored_branch).
IGNORE_EXACT = {"crawl-data", "gh-pages"}
IGNORE_PREFIXES = ("daily-build-",)
IGNORE_SUFFIX_IF_OLD = "-live"  # ignored only once its last commit is older than LIVE_MAX_AGE


def parse_ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


# ---------- pure logic ----------

def is_held(pr):
    names = [l.get("name", "") for l in pr.get("labels", [])]
    return any(HOLD_RE.search(t) for t in [pr.get("title", "")] + names)


def blockers(pr, runs, statuses, now, has_ci):
    """Reasons this PR cannot merge right now. Empty list means green."""
    out = []
    if pr.get("draft"):
        out.append("draft")
    if is_held(pr):
        out.append("held (hold/wip/do-not-merge)")
    runs = [r for r in runs if r.get("name") not in SELF_CHECK_NAMES]
    red = [r["name"] for r in runs if r.get("status") == "completed" and r.get("conclusion") not in OK_CONCLUSIONS]
    pend = [r["name"] for r in runs if r.get("status") != "completed"]
    if red:
        out.append("red: " + ", ".join(red))
    if pend:
        out.append("pending: " + ", ".join(pend))
    bad_st = [s.get("context", "?") for s in statuses if s.get("state") in ("failure", "error")]
    pend_st = [s.get("context", "?") for s in statuses if s.get("state") == "pending"]
    if bad_st:
        out.append("red status: " + ", ".join(bad_st))
    if pend_st:
        out.append("pending status: " + ", ".join(pend_st))
    if not runs:
        if has_ci:
            out.append("no check runs yet (CI has not started)")
        elif now - parse_ts(pr["created_at"]) <= NO_CI_MIN_AGE:
            out.append("no CI in this repo; waiting 5 min after opening")
    state = pr.get("mergeable_state")
    if state == "dirty":
        out.append("merge conflict")
    elif state == "behind":
        out.append("behind main")
    elif state == "unknown" or state is None:
        out.append("mergeability still computing")
    elif state == "blocked" and not out:
        out.append("blocked by branch protection (review or required check missing)")
    elif state == "unstable" and not any(o.startswith("red") for o in out):
        out.append("unstable (a non-required check is failing)")
    elif state not in ("clean", "blocked", "unstable") and not out:
        out.append("mergeable_state=" + str(state))
    return out


def is_green(pr, runs, statuses, now, has_ci):
    return not blockers(pr, runs, statuses, now, has_ci) and pr.get("mergeable_state") == "clean"


def ignored_branch(name, last_commit, now):
    name = name.rsplit("/", 1)[-1]  # rules match the leaf, so claude/daily-build-... is covered
    if name in IGNORE_EXACT or name.startswith(IGNORE_PREFIXES):
        return True
    if name.endswith(IGNORE_SUFFIX_IF_OLD) and now - last_commit > LIVE_MAX_AGE:
        return True
    return False


def is_orphan_branch(name, default_branch, ahead_by, last_commit, now, has_open_pr, has_merged_pr):
    if name == default_branch or ignored_branch(name, last_commit, now):
        return False
    return ahead_by > 0 and now - last_commit <= ORPHAN_WINDOW and not has_open_pr and not has_merged_pr


def pacific(ts):
    return ts.astimezone(PACIFIC).strftime("%b %-d %-I:%M%p").replace("AM", "am").replace("PM", "pm")


def age_str(delta):
    m = int(delta.total_seconds() // 60)
    return f"{m}m" if m < 120 else (f"{m // 60}h" if m < 2880 else f"{m // 1440}d")


def build_report(repo, now, blocked, orphans, merged):
    """blocked: [(pr, [reasons])]; orphans: [(branch, ahead_by, last_commit)]; merged: [pr]."""
    url = f"https://github.com/{repo}"
    head = f"{len(blocked)} PR stuck, {len(orphans)} branch without a PR" if (blocked or orphans) else "Nothing stuck"
    lines = [f"**{head}** · {len(merged)} merged in 24h · {pacific(now)} PT", ""]
    if blocked:
        lines.append("**Open PRs blocked**")
        for pr, why in blocked:
            age = age_str(now - parse_ts(pr["created_at"]))
            lines.append(f"- [#{pr['number']}]({url}/pull/{pr['number']}) {pr['title']} ({age}): {'; '.join(why)}")
        lines.append("")
    if orphans:
        lines.append("**Branches with commits and no PR (7 days)**")
        for name, ahead, last in orphans[:15]:
            lines.append(f"- `{name}`: {ahead} ahead, last {pacific(last)}")
        if len(orphans) > 15:
            lines.append(f"- and {len(orphans) - 15} more (newest first)")
        lines.append("")
    if merged:
        lines.append("**Merged in the last 24h**")
        for pr in merged[:10]:
            lines.append(f"- [#{pr['number']}]({url}/pull/{pr['number']}) {pr['title']}")
        if len(merged) > 10:
            lines.append(f"- and {len(merged) - 10} more")
    return "\n".join(lines).rstrip() + "\n"


# ---------- GitHub I/O ----------

class Gh:
    def __init__(self, repo, dry):
        self.repo, self.dry = repo, dry

    def api(self, path, method="GET", fields=None, paginate=False, jq=None, ok_fail=False):
        cmd = ["gh", "api", "-X", method]
        if paginate:
            cmd.append("--paginate")
        if jq:
            cmd += ["--jq", jq]
        for k, v in (fields or {}).items():
            cmd += ["-f", f"{k}={v}"]
        cmd.append(path)
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode != 0:
            if ok_fail:
                return None, (p.stdout + p.stderr).strip()
            raise RuntimeError(f"gh api {method} {path} failed: {(p.stdout + p.stderr).strip()}")
        return p.stdout, ""

    def get_json(self, path, paginate=False, jq=None):
        out, _ = self.api(path, paginate=paginate, jq=jq)
        if jq:  # --jq '.[]' style yields one JSON value per line
            return [json.loads(l) for l in out.splitlines() if l.strip()]
        return json.loads(out) if out.strip() else None

    def has_ci(self):
        wf = self.get_json(f"repos/{self.repo}/actions/workflows?per_page=100", jq=".workflows[]")
        return any(w["path"] not in NON_CI_WORKFLOW_PATHS and w["state"] == "active" for w in wf)

    def open_prs(self):
        return self.get_json(f"repos/{self.repo}/pulls?state=open&per_page=100", paginate=True, jq=".[]")

    def pr(self, n):
        return self.get_json(f"repos/{self.repo}/pulls/{n}")

    def runs_and_statuses(self, sha):
        runs = self.get_json(f"repos/{self.repo}/commits/{sha}/check-runs?per_page=100", paginate=True, jq=".check_runs[]")
        st = self.get_json(f"repos/{self.repo}/commits/{sha}/status")
        return runs, st.get("statuses", [])


def summary(text):
    print(text)
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as f:
            f.write(text + "\n")


def today_title(now):
    return "PR sweep " + now.astimezone(PACIFIC).strftime("%Y-%m-%d")


def ensure_label(gh):
    out, err = gh.api(f"repos/{gh.repo}/labels/{LABEL}", ok_fail=True)
    if out is None and not gh.dry:
        gh.api(f"repos/{gh.repo}/labels", "POST", {"name": LABEL, "color": "0e8a16", "description": "Daily PR sweep report"})


def find_issue(gh, title):
    issues = gh.get_json(f"repos/{gh.repo}/issues?state=open&labels={LABEL}&per_page=100", paginate=True, jq=".[]")
    issues = [i for i in issues if "pull_request" not in i]
    return [i for i in issues if i["title"] == title], [i for i in issues if i["title"] != title]


def log_merge_to_issue(gh, now, line):
    title = today_title(now)
    if gh.dry:
        print(f"[dry-run] would append to '{title}': {line}")
        return
    ensure_label(gh)
    same, _ = find_issue(gh, title)
    if same:
        gh.api(f"repos/{gh.repo}/issues/{same[0]['number']}/comments", "POST", {"body": line})
    else:
        gh.api(f"repos/{gh.repo}/issues", "POST", {"title": title, "body": line, "labels[]": LABEL, "assignees[]": OWNER_LOGIN})


def run_merge(gh, now):
    has_ci = gh.has_ci()
    lines = [f"### PR sweep: merge ({pacific(now)} PT, repo has CI: {has_ci})"]
    prs = gh.open_prs()
    if not prs:
        lines.append("No open PRs.")
    for stub in prs:
        pr = gh.pr(stub["number"])
        runs, st = gh.runs_and_statuses(pr["head"]["sha"])
        why = blockers(pr, runs, st, now, has_ci)
        n = pr["number"]
        if why or pr.get("mergeable_state") != "clean":
            lines.append(f"- #{n} not merged: {'; '.join(why) or 'mergeable_state=' + str(pr.get('mergeable_state'))}")
            continue
        if gh.dry:
            lines.append(f"- #{n} [dry-run] would squash-merge: {pr['title']}")
            continue
        out, err = gh.api(f"repos/{gh.repo}/pulls/{n}/merge", "PUT", {"merge_method": "squash"}, ok_fail=True)
        if out is None:
            lines.append(f"- #{n} merge REFUSED: {err[:300]}")  # logged once, never retried here
            continue
        lines.append(f"- #{n} merged (squash): {pr['title']}")
        log_merge_to_issue(gh, now, f"Merged [#{n}](https://github.com/{gh.repo}/pull/{n}) {pr['title']} at {pacific(now)} PT (green, squash).")
    summary("\n".join(lines))


def run_report(gh, now):
    has_ci = gh.has_ci()
    default = gh.get_json(f"repos/{gh.repo}")["default_branch"]
    owner = gh.repo.split("/")[0]
    blocked = []
    open_heads = set()
    for stub in gh.open_prs():
        open_heads.add(stub["head"]["ref"])
        if now - parse_ts(stub["created_at"]) <= REPORT_MIN_AGE:
            continue
        pr = gh.pr(stub["number"])
        runs, st = gh.runs_and_statuses(pr["head"]["sha"])
        why = blockers(pr, runs, st, now, has_ci)
        if why or pr.get("mergeable_state") != "clean":
            blocked.append((pr, why or ["mergeable_state=" + str(pr.get("mergeable_state"))]))
    def check_branch(b):
        name = b["name"]
        leaf = name.rsplit("/", 1)[-1]
        if name == default or name in open_heads or leaf in IGNORE_EXACT or leaf.startswith(IGNORE_PREFIXES):
            return None
        commit = gh.get_json(f"repos/{gh.repo}/commits/{b['commit']['sha']}")
        last = parse_ts(commit["commit"]["committer"]["date"])
        if now - last > ORPHAN_WINDOW:  # cheap filter first: most branches are old
            return None
        out, err = gh.api(f"repos/{gh.repo}/compare/{default}...{name}?per_page=1", ok_fail=True)
        if out is None:
            if "No common ancestor" in err:  # a mailbox branch such as claude/mac-ask: it can never become a PR
                return None
            raise RuntimeError(f"compare {default}...{name} failed: {err[:300]}")
        cmp_ = json.loads(out)
        if not is_orphan_branch(name, default, cmp_["ahead_by"], last, now, False, False):
            return None
        prs_for = gh.get_json(f"repos/{gh.repo}/pulls?state=all&head={owner}:{name}&per_page=100")
        if any(p.get("merged_at") for p in prs_for):
            return None
        return (name, cmp_["ahead_by"], last)

    branches = gh.get_json(f"repos/{gh.repo}/branches?per_page=100", paginate=True, jq=".[]")
    with ThreadPoolExecutor(max_workers=8) as ex:
        orphans = sorted((r for r in ex.map(check_branch, branches) if r), key=lambda r: r[2], reverse=True)
    closed = gh.get_json(f"repos/{gh.repo}/pulls?state=closed&sort=updated&direction=desc&per_page=50")
    merged = [p for p in closed if p.get("merged_at") and now - parse_ts(p["merged_at"]) <= dt.timedelta(hours=24)]
    text = build_report(gh.repo, now, blocked, orphans, merged)
    summary(text)
    if not (blocked or orphans):
        return
    title = today_title(now)
    if gh.dry:
        print(f"[dry-run] would open/update issue '{title}' and close older pr-sweep issues")
        return
    ensure_label(gh)
    same, older = find_issue(gh, title)
    if same:
        gh.api(f"repos/{gh.repo}/issues/{same[0]['number']}/comments", "POST", {"body": text})
    else:
        gh.api(f"repos/{gh.repo}/issues", "POST", {"title": title, "body": text, "labels[]": LABEL, "assignees[]": OWNER_LOGIN})
    for i in older:
        gh.api(f"repos/{gh.repo}/issues/{i['number']}", "PATCH", {"state": "closed"})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--merge", action="store_true")
    g.add_argument("--report", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="read-only: print what would happen")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"))
    a = ap.parse_args(argv)
    if not a.repo:
        ap.error("set GITHUB_REPOSITORY or pass --repo owner/name")
    gh = Gh(a.repo, a.dry_run)
    now = dt.datetime.now(dt.timezone.utc)
    (run_report if a.report else run_merge)(gh, now)
    return 0


if __name__ == "__main__":
    sys.exit(main())
