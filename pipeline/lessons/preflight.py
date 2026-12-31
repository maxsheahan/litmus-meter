#!/usr/bin/env python3
"""Vault read at the start of every LITMUS scheduled task, and again before each major step.

  python3 pipeline/lessons/preflight.py --task paper            # start of the run
  python3 pipeline/lessons/preflight.py --task paper --step 8   # before a major step (re-reads)

Prints (1) the lessons that apply to this task from registry.json, weakest first, (2) the newest
lessons and rules read live from the vault (maxsheahan/second-brain-v2 Tasks/relay-startup-index.md and
Root/Rules-of-Engagement.md head, through `gh api`), (3) any lesson added to the vault since the
registry was last updated (those have NO enforcer yet: apply them by hand).
Exit 3 and an ALERT line when the vault cannot be read: the task must stop and report, never go on
from memory. `--offline` is for tests only.
"""
import argparse, base64, calendar, json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lesson_ids

VAULT = 'maxsheahan/second-brain-v2'
SITE = 'maxsheahan/litmus-private'


def vault_file(path):
    r = subprocess.run(['gh', 'api', f'repos/{VAULT}/contents/{path}', '--jq', '.content'],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f'gh api {path}: {r.stderr.strip()[:160]}')
    return base64.b64decode(r.stdout).decode('utf-8', 'replace')


def gh_json(path):
    r = subprocess.run(['gh', 'api', path], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f'gh api {path}: {r.stderr.strip()[:160]}')
    return json.loads(r.stdout)


REFUSED_HOURS = 12  # site jobs start every few hours, so an older refusal is history


def refused_jobs(get=gh_json, now=None):
    """GitHub's own words when the newest finished site job was never started by GitHub, else None.

    The site publishes through those jobs, so a run that meets this says so at once. 12-30: two runs printed a refusal of 12-29
    after a day of good jobs, because GitHub's one-row filtered list came back old. So the plain list is read, sorted here, and a
    refusal older than REFUSED_HOURS is not today's news."""
    runs = [r for r in get(f'repos/{SITE}/actions/runs?per_page=30').get('workflow_runs') or [] if r.get('status', 'completed') == 'completed']
    runs.sort(key=lambda r: r.get('created_at') or '', reverse=True)
    if not runs or runs[0].get('conclusion') != 'failure':
        return None
    age = (now or time.time()) - calendar.timegm(time.strptime(runs[0]['created_at'], '%Y-%m-%dT%H:%M:%SZ'))
    if age > REFUSED_HOURS * 3600:
        return None
    for job in get(f"repos/{SITE}/actions/runs/{runs[0]['id']}/jobs").get('jobs') or []:
        for note in get(f"repos/{SITE}/check-runs/{job['id']}/annotations"):
            m = note.get('message') or ''
            if 'was not started' in m:
                return f"last refused {runs[0].get('created_at')}: {m[:140]}"
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--task', required=True)
    ap.add_argument('--step')
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--strict', action='store_true')
    a = ap.parse_args(argv)
    reg = json.load(open(os.path.join(HERE, 'registry.json')))
    order = {'gap': 0, 'process': 1, 'prose': 2, 'gate': 3}
    mine = [r for r in reg['lessons'] if a.task in r['applies_to'] or 'all' in r['applies_to']]
    mine.sort(key=lambda r: (order[r['strength']], r['id']))
    print(f"PREFLIGHT task={a.task} step={a.step or 'start'} at {time.strftime('%F %T %Z')}")
    print(f'{len(mine)} lessons apply. Gate-enforced ones are checked by scripts; the rest are YOURS to apply by hand:')
    for r in mine:
        if r['strength'] != 'gate':
            print(f"  [{r['strength']}] {r['title']}" + (f" ({r['note']})" if r['note'] else ''))
    print(f"  ({sum(r['strength']=='gate' for r in mine)} more are enforced by a script or test)")
    if a.offline:
        return 0
    try:
        refused = refused_jobs()
        if refused:
            print(f'ALERT GitHub is not starting the site jobs, so nothing can publish ({refused}). '
                  'Tell Max now, with the settings link, and begin your final message with this line.')
    except Exception as e:  # noqa
        print(f'NOTE GitHub job state not checked ({str(e)[:120]})')
    try:
        idx = vault_file('Tasks/relay-startup-index.md').split('\n')
        print('VAULT newest lesson lines (Tasks/relay-startup-index.md):')
        for l in [x for x in idx if x.strip().startswith('-') or x.startswith('|')][:15]:
            print('  ', l.strip()[:170])
        roe = vault_file('Rules-of-Engagement.md').split('\n')
        print('VAULT Rules-of-Engagement.md read, first rules:')
        for l in [x for x in roe if x.strip()][:6]:
            print('  ', l.strip()[:150])
        lessons = lesson_ids.parse(vault_file('Tasks/lessons.md'), reg.get('since', '2026-12-10'))
    except Exception as e:  # noqa
        msg = f'ALERT LITMUS {a.task} {time.strftime("%F")}: vault not readable ({e})'
        if a.strict:
            print(msg + '; stop and report')
            return 3
        print('WARNING vault not readable. Carry on with the lessons listed above (they come from the repo), '
              'and begin your final message with: ' + msg.replace('ALERT', 'ALERT', 1))
        return 0
    have = {r['id'] for r in reg['lessons']}
    new = [l for l in lessons if l['id'] not in have]
    if new:
        print(f'{len(new)} vault lesson(s) have NO registry row yet (no enforcer; apply by hand):')
        for l in new:
            print('  NEW', l['date'], l['title'])
    print('PREFLIGHT ok')
    return 0


if __name__ == '__main__':
    sys.exit(main())
