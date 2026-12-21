#!/usr/bin/env python3
"""Gate: every Deep Dive ships a second video, the 30-second cut (Max 2026-12-20 9:45 PM PT, 2026-12-21 7:44 AM PT).

Max 12-21, after the 6:30 AM task built only the full video because the rule was a memory note, and after a
32 s ffmpeg trim of the card video was called "short but not interesting": "Fuck then make the A+. This is the
tenth time you've flaked on something like this." So the cut is REAL ON-CAMERA FOOTAGE, never a trim of our
own card video, and this gate fails the run when it is missing or weaker.

The plan lives at <run>/cut30/plan.json (shape: pipeline/prompts/deep-dive-30s.md). Two checks:

  python3 dd30_gate.py <run> --page <cards data json or page html>             # on paper, BEFORE render
  python3 dd30_gate.py <run> --page <...> --rendered                          # after render, before hand-back

Exit 0  PASS: A+ on paper (and, with --rendered, the files match the plan).
Exit 1  FAIL: missing or wrong. Fix the plan or the cut; never the gate.
Exit 2  ALERT: a key clip cannot be downloaded (plan `blocked`), or the plan is the flagged trim fallback.
        Say so to Max up front, before rendering, in the first line of the final message. Never swap in a
        weaker version silently.
"""
import argparse, json, os, re, subprocess, sys

MIN_S, MAX_S = 20.0, 36.0          # "about 30 seconds"; avg watch on LITMUS TikTok is 18-24 s (tiktok-reach 12-20)
RENDER_TOL_S = 1.5
COUNT = re.compile(r'\b(\d+) of (\d+)\b')
# The A+ paper grade, one row each (from the 12-20 Kennedy cut Max OK'd). Every row must be true.
RUBRIC = {
    'hot_quote_at_0': 'the hottest on-camera line plays at 0:00, whole sentence, cut on silence',
    'real_footage': 'real on-camera footage of the moment, never a trim of our own card video',
    'length': 'about 30 seconds (20-36 s)',
    'one_clash': 'one clash or moment on camera carries it, not cards',
    'whole_lines': 'whole question and whole answer, punchline last, hard cut',
    'count_from_page': 'exactly one played-down count, worded as the page counts it, printed on the page',
    'question_end': 'ends on a question that names the people and splits the room both ways',
    'names': 'searchable names on screen and in the caption',
    'concrete': 'concrete words (no vague "it" or "his bill"), no insider acronyms',
    'av_sync': 'every segment passes av_sync.py against the whole source',
    'fair': 'the other side is heard or named',
}
OWN_RENDER = re.compile(r'(^|/)(final|final-open|cut-1080|cut-720)\.mp4$|/work/|deep-dive-\d{4}-\d{2}-\d{2}/cut', re.I)


def page_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def check_plan(plan, page=None):
    """Return (code, problems). code 0 pass, 1 fail, 2 alert."""
    if plan.get('blocked'):
        b = plan['blocked']
        return 2, [f"ALERT key clip cannot be downloaded: {b.get('clip', '?')} ({b.get('why', 'no reason given')}). "
                   "Tell Max before rendering; never swap in a weaker version silently."]
    if plan.get('fallback'):
        return 2, [f"ALERT fallback '{plan['fallback']}' is not the A+ cut: flag it to Max up front as a weaker version."]
    p = []
    segs = plan.get('segments') or []
    hq = plan.get('hot_quote') or {}
    if not hq.get('text') or not hq.get('speaker'):
        p.append('hot_quote needs text and speaker (the hottest line, verbatim)')
    if not segs:
        p.append('no segments: the cut is built from real footage segments')
    for i, s in enumerate(segs):
        src = str(s.get('source', ''))
        if not src or not s.get('url'):
            p.append(f'segment {i}: needs source (whole downloaded file) and url (where the footage came from)')
        if OWN_RENDER.search(src):
            p.append(f'segment {i}: {src} is our own rendered video; the cut is real footage, not a trim')
        if not (isinstance(s.get('start'), (int, float)) and isinstance(s.get('end'), (int, float)) and s['end'] > s['start']):
            p.append(f'segment {i}: start/end must be numbers with end > start')
    if segs:
        first = segs[0]
        if not first.get('hot_quote'):
            p.append('segment 0 must be the hot quote (mark it "hot_quote": true): the hot line plays at 0:00')
    cnt = plan.get('count') or {}
    found = COUNT.findall(cnt.get('text', ''))
    if len(found) != 1:
        p.append(f'count.text must carry exactly one "n of N" (found {len(found)})')
    elif page is not None:
        n_of = f'{found[0][0]} of {found[0][1]}'
        if n_of not in page:
            p.append(f'count "{n_of}" is not printed on the page; copy the page, never recount')
    q = (plan.get('question') or '').strip()
    if not q.endswith('?'):
        p.append('question must end with "?" (the cut ends on a question)')
    secs = plan.get('seconds')
    if not isinstance(secs, (int, float)) or not MIN_S <= secs <= MAX_S:
        p.append(f'seconds {secs} outside {MIN_S:g}-{MAX_S:g}')
    g = plan.get('grade') or {}
    if g.get('letter') != 'A+':
        p.append(f"grade is {g.get('letter')!r}, needs 'A+' on paper before render")
    items = g.get('items') or {}
    for k, why in RUBRIC.items():
        if items.get(k) is not True:
            p.append(f'rubric row {k} not true: {why}')
    if not plan.get('caption'):
        p.append('caption missing (names, the count, the question)')
    return (1 if p else 0), p


def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def check_render(run, plan, dur=duration):
    p = []
    d = os.path.join(run, 'cut30')
    mp4 = os.path.join(d, 'cut-1080.mp4')
    if not os.path.isfile(mp4):
        return [f'{mp4} missing: the 30-second cut was not rendered']
    secs = dur(mp4)
    if not MIN_S <= secs <= MAX_S:
        p.append(f'cut-1080.mp4 runs {secs:.1f} s, outside {MIN_S:g}-{MAX_S:g}')
    if isinstance(plan.get('seconds'), (int, float)) and abs(secs - plan['seconds']) > RENDER_TOL_S:
        p.append(f"cut runs {secs:.1f} s but the A+ plan said {plan['seconds']} s: re-grade the change")
    for i, s in enumerate(plan.get('segments') or []):
        if s.get('av_sync') != 'PASS':
            p.append(f'segment {i}: av_sync must be "PASS" (run av_sync.py on it)')
    for f in ('caption.txt', 'thumb-tiktok-cover.jpg'):
        if not os.path.isfile(os.path.join(d, f)):
            p.append(f'cut30/{f} missing')
    cap = os.path.join(d, 'caption.txt')
    if os.path.isfile(cap):
        text = open(cap, encoding='utf-8').read()
        m = COUNT.search((plan.get('count') or {}).get('text', ''))
        if m and m.group(0) not in text:
            p.append(f'caption.txt lacks the count "{m.group(0)}"')
        if (plan.get('question') or '').strip() and plan['question'].strip() not in text:
            p.append('caption.txt lacks the closing question')
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('run')
    ap.add_argument('--page', required=True, help="the paper's cards data json (or page html) the count must be printed on")
    ap.add_argument('--rendered', action='store_true')
    a = ap.parse_args(argv)
    path = os.path.join(a.run, 'cut30', 'plan.json')
    if not os.path.isfile(path):
        print(f'FAIL dd30_gate: {path} missing. Every Deep Dive ships the 30-second cut (deep-dive-30s.md).')
        return 1
    plan = json.load(open(path, encoding='utf-8'))
    code, probs = check_plan(plan, page_text(a.page))
    if code == 0 and a.rendered:
        probs = check_render(a.run, plan)
        code = 1 if probs else 0
    if code == 0:
        print(f"PASS dd30_gate{' (rendered)' if a.rendered else ' (A+ on paper)'}: {plan.get('seconds')} s, "
              f"{(plan.get('count') or {}).get('text')}, ends \"{plan.get('question')}\"")
    else:
        print(('ALERT' if code == 2 else 'FAIL') + ' dd30_gate:')
        for x in probs:
            print('  - ' + x)
    return code


if __name__ == '__main__':
    sys.exit(main())
