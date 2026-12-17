#!/usr/bin/env python3
"""Lint a scheduled task's own prompt text. The task prompt overrides every repo recipe, so a
stale prompt silently beats a fixed recipe (12-17: the paper ran the 12-12 Deep Dive recipe).

Fails when the prompt: does not run preflight.py first; names a retired branch or host as a
live target; or is missing the ALERT rule. Usage: prompt_lint.py <file> [<file>...]
"""
import re, sys
RETIRED = [
    (r'litmus-live', 'litmus-live is retired (12-16); main is the only code branch'),
    (r'claude/yosemite-video-pipeline', 'yosemite branch is retired'),
    (r'blueandyellow44', 'old account name; the vault repo is maxsheahan/second-brain-v2'),
]
CHECK_HOST = re.compile(r'(fetch|curl|read|open|read back)[^\n]{0,80}litmustimes\.com', re.I)


def lint(text):
    out = []
    head = text.strip().split('\n')[:12]
    if not any('preflight.py' in l for l in head):
        out.append('first lines do not run pipeline/lessons/preflight.py (vault read first)')
    for pat, why in RETIRED:
        for m in re.finditer(pat, text):
            line = text[max(0, text.rfind('\n', 0, m.start())):text.find('\n', m.end())]
            if re.search(r'retired|never|read it as|replaces|no longer', line, re.I):
                continue
            out.append(f'{pat}: {why}: ...{line.strip()[:90]}')
    for m in CHECK_HOST.finditer(text):
        out.append('check URL still litmustimes.com (site is litmusreport.com since 12-15): ' + m.group(0)[:90])
    if 'ALERT' not in text:
        out.append('no ALERT rule (no silent failures)')
    return out


if __name__ == '__main__':
    bad = 0
    for f in sys.argv[1:]:
        for p in lint(open(f).read()):
            print(f'{f}: {p}'); bad += 1
    sys.exit(1 if bad else 0)
