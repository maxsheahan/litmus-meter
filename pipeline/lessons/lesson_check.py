#!/usr/bin/env python3
"""Fail loudly when a LITMUS lesson has no enforcing check.

Two modes.
  registry only (CI):      lesson_check.py --repo litmus-meter=<dir> [--repo litmus-private=<dir>]
  coverage (nightly run):  lesson_check.py --lessons <vault>/Tasks/lessons.md --repo ...

A lesson counts as WIRED only when registry.json has a row for it whose strength is
`gate` (a test or gate script that fails the run). `prose` (recipe text), `process` (conduct
rule held by project instructions and preflight) and `gap` are reported, never called wired.

Exit 1 when: a lesson in lessons.md has no registry row; a row names an enforcer path that
does not exist in a provided repo; a `gate` row has no test/gate enforcer; ids repeat.
Exit 0 otherwise, even with gaps; `--strict` makes any `gap` row exit 1 too.
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lesson_ids


def check(registry, lessons=None, repos=None, strict=False):
    repos = repos or {}
    problems, warnings = [], []
    ids = [r['id'] for r in registry['lessons']]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f'duplicate registry id {i}')
    for r in registry['lessons']:
        kinds = [e['kind'] for e in r['enforcers']]
        if r['strength'] == 'gate' and not any(k in ('test', 'gate') for k in kinds):
            problems.append(f"{r['id']}: strength gate but no test/gate enforcer")
        if r['strength'] not in registry['strengths']:
            problems.append(f"{r['id']}: unknown strength {r['strength']}")
        for e in r['enforcers']:
            root = repos.get(e['repo'])
            if root is not None and not os.path.exists(os.path.join(root, e['path'])):
                problems.append(f"{r['id']}: enforcer missing {e['repo']}:{e['path']}")
        if r['strength'] == 'gap':
            (problems if strict else warnings).append(f"GAP {r['id']}: {r.get('note','')}")
    if lessons is not None:
        have = set(ids)
        for l in lessons:
            if l['id'] not in have:
                problems.append(f"NO ENFORCER: lesson '{l['title']}' ({l['date']}) has no registry row; "
                                f"add one to pipeline/lessons/registry.json with the check that enforces it")
    return problems, warnings


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--registry', default=os.path.join(HERE, 'registry.json'))
    ap.add_argument('--lessons')
    ap.add_argument('--repo', action='append', default=[], help='name=path')
    ap.add_argument('--strict', action='store_true')
    a = ap.parse_args(argv)
    registry = json.load(open(a.registry))
    repos = dict(x.split('=', 1) for x in a.repo)
    lessons = lesson_ids.parse(open(a.lessons).read(), registry.get('since', '2026-12-10')) if a.lessons else None
    problems, warnings = check(registry, lessons, repos, a.strict)
    from collections import Counter
    c = Counter(r['strength'] for r in registry['lessons'])
    print('LESSON ENFORCEMENT: ' + ', '.join(f'{k} {c.get(k,0)}' for k in registry['strengths']))
    for w in warnings:
        print('warn:', w)
    for p in problems:
        print('FAIL:', p)
    if problems:
        print(f'ALERT LESSONS: {len(problems)} problem(s); lessons without an enforcing check are not wired')
        return 1
    print('lesson check ok')
    return 0


if __name__ == '__main__':
    sys.exit(main())
