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
    (r'no-deploy-near-:20|:15 and :25 past the hour|:15-:25', 'the no-deploy window is retired (12-15; rule 7: a fix goes live at once by quick patch)'),
    (r'(live|publish)[^\n]{0,40}(06:15|6:15 AM|06:30|6:30 AM)', 'the paper goes live at 09:00 PT (12-18, rule 8), not 06:15/06:30'),
    (r'Resources/litmus-deep-dive|--slot deep-dive|slot: deep-dive', 'the paper/Short hand-off for the Deep Dive video is retired (12-18); one task builds it from the cards page'),
    (r'made public without Max.s OK|held unlisted for Max', 'the Deep Dive video publishes itself (Max 12-29); 12-31: two task prompts still said it waits'),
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
