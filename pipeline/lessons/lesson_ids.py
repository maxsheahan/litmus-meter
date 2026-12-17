"""Parse LITMUS lessons out of the vault's Tasks/lessons.md into stable ids.

A lesson is any `### YYYY-MM-DD — title [LITMUS...]` entry, or a `## YYYY-MM-DD — title [LITMUS...]`
entry that is not just a section header ("Lessons from the ..."). Stable id = date + slug of the
title's first 8 words, so a reworded tail never orphans a registry row.
"""
import re

HEAD = re.compile(r'^(#{2,3}) (\d{4}-\d{2}-\d{2})(?: \([^)]*\))? — (.+)$')
SECTION = re.compile(r'^Lessons from|^Lessons from the', re.I)


def slug(title):
    t = re.sub(r'\[[^\]]*\]', ' ', title).lower()
    words = re.findall(r'[a-z0-9]+', t)
    return '-'.join(words[:8])


def parse(text, since='2026-12-10'):
    out = []
    for line in text.split('\n'):
        m = HEAD.match(line)
        if not m:
            continue
        date, title = m.group(2), m.group(3).strip()
        if SECTION.match(title):
            continue
        if '[LITMUS' not in title and '[all projects' not in title:
            continue
        if date < since:
            continue
        out.append({'id': f'{date}-{slug(title)}', 'date': date,
                    'title': re.sub(r'\s*\[[^\]]*\]', '', title).strip(),
                    'tags': re.findall(r'\[([^\]]*)\]', title)})
    return out


if __name__ == '__main__':
    import sys
    for l in parse(open(sys.argv[1]).read()):
        print(l['id'], '|', ','.join(l['tags'])[:50])
