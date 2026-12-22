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
--rendered also grades the RENDER (Max 12-21, first "A+" cut spliced narrator lines from the full video that
"just jump in"): narration voiced fresh for the cut, music crossfade >= 0.25 s at every cut point, no level step
over 15 dB in 50 ms at any cut point, and a render_grade (A+, >= 4 stills looked at, a transcript that carries the
hot quote, no abrupt starts). Paper A+ alone is never A+.

Beat order (Max 12-21, the Cuba cut is the template): cold_open, title, framing, heat_cards, left_out, reveal,
payoff, close (BEATS / beat_problems). The framing line's "N reports" must equal the reveal's "of N".

Exit 2  ALERT: a key clip cannot be downloaded (plan `blocked`), or the plan is the flagged trim fallback.
        Say so to Max up front, before rendering, in the first line of the final message. Never swap in a
        weaker version silently.
"""
import argparse, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiktok_cover  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'headlines'))
import cold_open  # noqa: E402
HEAR = cold_open.hear  # transcript of the first N seconds of a file (tests swap it)

MIN_S, MAX_S = 20.0, 30.0          # a hard 30-second cap (Max 12-21 9:57 AM PT: "We gotta keep the 30-second cap too")
RENDER_TOL_S = 1.5
COUNT = re.compile(r'\b(\d+) of (\d+)\b')
# The A+ paper grade, one row each (from the 12-20 Kennedy cut Max OK'd). Every row must be true.
RUBRIC = {
    'hot_quote_at_0': 'the hottest on-camera line plays at 0:00, whole sentence, cut on silence',
    'real_footage': 'real on-camera footage of the moment, never a trim of our own card video',
    'length': '30 seconds at most (20-30 s)',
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


MIN_XFADE_S = 0.25   # music crossfade at every cut point (Max 12-21: "It just jumps in there")
JUMP_DB = 15.0       # a level step this big across one 50 ms window at a cut point is an abrupt start
WIN_S = 0.05


def narration_problems(i, s):
    """Narration in the cut is voiced FRESH for the cut, never spliced from the full video (Max 12-21)."""
    p = []
    vo = str(s.get('vo', ''))
    if s.get('voiced_for_cut') is not True or not vo or not s.get('text'):
        p.append(f'segment {i}: narration must be voiced fresh for the cut (text, vo file, "voiced_for_cut": true)')
    if vo and ('cut30/' not in vo or OWN_RENDER.search(vo)):
        p.append(f'segment {i}: narration {vo} comes from the full video; voice the line fresh into cut30/')
    if not isinstance(s.get('secs'), (int, float)) or s['secs'] <= 0:
        p.append(f'segment {i}: narration needs secs > 0')
    return p


def seg_secs(s):
    if s.get('kind', 'footage') in ('narration', 'card'):
        return float(s.get('secs') or 0)
    return float(s['end']) - float(s['start'])


def cut_points(plan):
    t, out = 0.0, []
    for s in (plan.get('segments') or [])[:-1]:
        t += seg_secs(s)
        out.append(round(t, 3))
    return out


def levels_db(path, sr=16000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True).stdout
    import numpy as np
    x = np.frombuffer(raw, np.int16).astype(np.float32)
    w = int(sr * WIN_S)
    n = len(x) // w
    return 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1.0)


def abrupt_at_cuts(db, cuts):
    """Cut points where the sound steps up or down by JUMP_DB within one window: a hard splice, not a crossfade."""
    bad = []
    for t in cuts:
        k = int(round(t / WIN_S))
        lo, hi = max(k - 2, 1), min(k + 3, len(db))
        step = max((abs(float(db[j]) - float(db[j - 1])) for j in range(lo, hi)), default=0.0)
        if step > JUMP_DB:
            bad.append((t, round(step, 1)))
    return bad


# The template (Max 2026-12-21 8:02 AM PT, on the 12-21 Cuba cut: "Our version with the framing is better. That
# needs to be the new version."; 7:59 AM: "The narrator needs to frame what he's doing before he just says who was
# running hot."). Every 30-second cut runs these beats, in this order.
RENDERER = 'pipeline/headlines/run.py'   # the Deep Dive's own renderer: stage.html + render.mjs + brand fonts
BEATS = ['cold_open', 'title', 'framing', 'heat_cards', 'left_out', 'reveal', 'payoff', 'close']
LEFT, RIGHT = {'left', 'lean left', 'center-left'}, {'right', 'lean right', 'center-right'}
HOT, CALM = 3.0, 2.0   # heat at or above HOT is a hot card, at or below CALM a calm one


SETUP_W = ('who', 'what', 'when', 'where', 'why')
SETUP_MAX_WORDS = 25


def is_posts(plan):
    """The hot quotes are posts (X, Truth Social...) rather than someone speaking on camera."""
    for b in plan.get('beats') or []:
        if b.get('id') == 'cold_open':
            return b.get('kind') == 'posts'
    return False


def setup_problems(beat):
    """Posts need context first (Max 12-21 9:57 AM PT on the Minnesota Easter cut: "we gotta film it before the
    Twitter things about what the hell's happening. Who, what, when, where, why.")."""
    p = []
    miss = [w for w in SETUP_W if not str(beat.get(w, '')).strip()]
    if miss:
        p.append(f'setup: name the {", ".join(miss)} (one line: who, what, when, where, why) before the posts')
    line = str(beat.get('line', '')).strip()
    if not line or beat.get('voiced') is not True:
        p.append('setup: one line the anchor reads ("line", "voiced": true) before the first post')
    elif len(line.split()) > SETUP_MAX_WORDS:
        p.append(f'setup: one line, at most {SETUP_MAX_WORDS} words (has {len(line.split())}); the cap is 30 s')
    return p


def naming_problems(plan, cold):
    """Every quoted person is named aloud by the anchor (Max 12-21 9:59 AM PT: "You gotta name these people too.
    Pete Hegseth, Robert Barron."). cold_open.speakers lists their full names; each must be in the anchor's voice."""
    names = [str(n).strip() for n in cold.get('speakers') or [] if str(n).strip()]
    if not names:
        return ['cold_open.speakers: list the full name of every quoted person (the anchor names each one aloud)']
    voiced = ' '.join(str(s.get('text', '')) for s in plan.get('segments') or [] if s.get('kind') == 'narration')
    voiced += ' ' + ' '.join(str(b.get('line') or b.get('text') or '') for b in plan.get('beats') or [] if b.get('voiced'))
    low = voiced.lower()
    miss = [n for n in names if n.lower() not in low]
    return [f'the anchor never says {", ".join(miss)}: name every quoted person aloud ("Pete Hegseth: ...")'] if miss else []


def beat_problems(plan):
    """The 8-beat template, each beat checked for what Max asked it to carry."""
    p = []
    beats = plan.get('beats') or []
    ids = [b.get('id') for b in beats]
    posts = is_posts(plan)
    want = ['setup'] + BEATS if posts else BEATS
    if ids != want:
        why = (' (the hot quotes are posts, so a who/what/when/where/why setup line comes first)' if posts else
               ' (a setup beat belongs only before posts: cold_open "kind": "posts")' if 'setup' in ids else '')
        return [f'beats must be exactly {want} in that order (got {ids}){why}']
    b = {x['id']: x for x in beats}
    if posts:
        p += setup_problems(b['setup'])
    reveal = COUNT.findall(b['reveal'].get('text', ''))
    n_total = reveal[0][1] if len(reveal) == 1 else None
    p += naming_problems(plan, b['cold_open'])
    if b['cold_open'].get('kind') not in ('on_camera', 'posts', None):
        p.append('cold_open.kind is "on_camera" or "posts"')
    if not b['cold_open'].get('footage'):
        p.append('cold_open: the real hot quotes on screen ("footage": true: people on camera, or the posts themselves), '
                 'the hot_quote segment first')
    if '?' not in b['title'].get('text', ''):
        p.append('title: the spine question, with "?"')
    if b['title'].get('voiced') is not True:
        p.append('title: the anchor reads the title aloud ("voiced": true); Max 12-21 8:19 AM: "have the narrator say '
                 'whatever the opening screen is" (dd30-bad.md D7)')
    fr = b['framing'].get('line', '')
    if not re.search(r'\b(scored|read)\b', fr.lower()):
        p.append('framing: the narrator says what Litmus did before any heat card ("Litmus read N reports on this story.")')
    nums = re.findall(r'\b(\d+) reports\b', fr)
    if n_total and nums != [n_total]:
        p.append(f'framing says {nums or "no"} reports but the reveal says of {n_total}: use the page\'s one number')
    cards = b['heat_cards'].get('cards') or []
    leans = {str(c.get('lean', '')).lower() for c in cards}
    heats = [c.get('heat') for c in cards if isinstance(c.get('heat'), (int, float))]
    if len(cards) < 2 or len(heats) != len(cards) or not all(c.get('outlet') and c.get('headline') for c in cards):
        p.append('heat_cards: at least 2 cards, each with outlet, lean, heat (the page score) and headline verbatim')
    if not (leans & LEFT and leans & RIGHT):
        p.append('heat_cards: cards from both the left and the right')
    if heats and not (max(heats) >= HOT and min(heats) <= CALM):
        p.append(f'heat_cards: a hot card (heat >= {HOT}) and a calm one (<= {CALM})')
    lo = b['left_out']
    if not lo.get('text') or not lo.get('source'):
        p.append('left_out: the fact the coverage left out, attributed ("source": who reported it)')
    if len(reveal) != 1:
        p.append('reveal: exactly one "X of N"')
    elif COUNT.findall((plan.get('count') or {}).get('text', '')) != reveal:
        p.append('reveal must be the same "X of N" as count.text')
    if not b['payoff'].get('text') or b['payoff'].get('style') != 'title':
        p.append('payoff: a line that answers the question, in title type ("style": "title")')
    kd = str(b['payoff'].get('key_detail') or '').strip()
    if not kd or kd.lower() not in str(b['payoff'].get('text', '')).lower():
        p.append('payoff.key_detail: the detail that answers the question (the one Max names, if he named one) must be '
                 'in the payoff text, attributed; Max 12-21: "the U.S. and the Vatican brokering it. That\'s the key '
                 'detail." (dd30-bad.md D4)')
    cl = b['close'].get('text', '')
    if '?' not in cl or 'litmusreport.com' not in cl:
        p.append('close: the question plus litmusreport.com')
    prod = plan.get('production') or {}
    if prod.get('music_beds') != 1:
        p.append('production.music_beds must be 1 (one bed under the whole cut)')
    if prod.get('captions') is not True:
        p.append('production.captions must be true (the Deep Dive 2-line word-by-word captions)')
    if prod.get('renderer') != RENDERER:
        p.append(f'production.renderer must be "{RENDERER}" (stage.html, brand fonts, capPages captions); never a '
                 'stand-in ffmpeg/PIL renderer (Max 12-21: "The captions look different. What\'s different about it?")')
    if prod.get('lower_half') != 'filled':
        p.append('production.lower_half must be "filled" (no empty bottom half during the cards)')
    return p


BAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'dd30-bad.md')


def anti_pattern_ids(path=BAD):
    """The D ids in dd30-bad.md (headings '## D1. ...'). Lessons are code: each one is named in every plan."""
    with open(path, encoding='utf-8') as f:
        return re.findall(r'^## (D\d+)\.', f.read(), re.M)


def anti_pattern_problems(plan, ids=None):
    """The plan names every anti-pattern in dd30-bad.md with one line on how this cut avoids it."""
    ids = anti_pattern_ids() if ids is None else ids
    ap = plan.get('anti_patterns') or {}
    miss = [i for i in ids if not str(ap.get(i, '')).strip()]
    if miss:
        return [f'anti_patterns: read pipeline/examples/dd30-good.md and dd30-bad.md, then say in one line how this cut '
                f'avoids each of {miss}']
    return []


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
        kind = s.get('kind', 'footage')
        if kind == 'narration':
            p += narration_problems(i, s)
            continue
        if kind == 'card':
            if not isinstance(s.get('secs'), (int, float)) or s['secs'] <= 0:
                p.append(f'segment {i}: card needs secs > 0')
            continue
        src = str(s.get('source', ''))
        if not src or not s.get('url'):
            p.append(f'segment {i}: needs source (whole downloaded file) and url (where the footage came from)')
        if OWN_RENDER.search(src):
            p.append(f'segment {i}: {src} is our own rendered video; the cut is real footage, not a trim')
        if not (isinstance(s.get('start'), (int, float)) and isinstance(s.get('end'), (int, float)) and s['end'] > s['start']):
            p.append(f'segment {i}: start/end must be numbers with end > start')
    if segs:
        lead = 1 if is_posts(plan) else 0
        if lead and not (segs[0].get('kind') == 'narration' and segs[0].get('setup') is True):
            p.append('segment 0 must be the setup narration ("setup": true): who, what, when, where, why before the posts')
        if len(segs) <= lead or not segs[lead].get('hot_quote'):
            p.append(f'segment {lead} must be the hot quote (mark it "hot_quote": true): the hot line plays '
                     + ('right after the setup line' if lead else 'at 0:00'))
    cnt = plan.get('count') or {}
    found = COUNT.findall(cnt.get('text', ''))
    if len(found) != 1:
        p.append(f'count.text must carry exactly one "n of N" (found {len(found)})')
    elif page is not None:
        n_of = f'{found[0][0]} of {found[0][1]}'
        if n_of not in page:
            p.append(f'count "{n_of}" is not printed on the page; copy the page, never recount')
    p += beat_problems(plan)
    p += anti_pattern_problems(plan)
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


def norm(t):
    return ' '.join(re.findall(r"[a-z0-9']+", t.lower()))


def check_render(run, plan, dur=duration, levels=levels_db):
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
        if s.get('kind', 'footage') != 'footage':
            continue
        if s.get('av_sync') != 'PASS':
            p.append(f'segment {i}: av_sync must be "PASS" (run av_sync.py on it)')
    if not os.path.isfile(os.path.join(d, 'caption.txt')):
        p.append('cut30/caption.txt missing')
    # One TikTok cover for every cut (Max 12-21: "wildly inconsistently sized"): 1080x1440, the fixed face/name/quote/
    # question layout, drawn by tiktok_cover.py. A 9:16 cover is letterboxed and cut by TikTok's cover editor.
    for e in tiktok_cover.check_for_cut(os.path.join(d, 'tiktok-cover.jpg')):
        p.append(f'cut30/tiktok-cover.jpg: {e}')
    # Max 12-22: "markedly different covers for my short deep dive and my long deep dive on TikTok."
    full = os.path.join(run, 'work', 'tiktok-cover.jpg')
    if os.path.isfile(full) and os.path.isfile(os.path.join(d, 'tiktok-cover.jpg')):
        for e in tiktok_cover.pair_errors(full, os.path.join(d, 'tiktok-cover.jpg')):
            p.append(f'covers: {e}')
    # Music crossfades at every cut point, and the render has no abrupt jumps there (Max 12-21 on the first
    # "A+" cut: "This is terrible. It just jumps in there. The narrator." / "how did this get to be an A+?").
    m = plan.get('music') or {}
    if m.get('bed', True) and not (isinstance(m.get('crossfade_s'), (int, float)) and m['crossfade_s'] >= MIN_XFADE_S):
        p.append(f'music.crossfade_s must be >= {MIN_XFADE_S} at every cut point (or "bed": false for source audio only)')
    for t, step in abrupt_at_cuts(levels(mp4), cut_points(plan)):
        p.append(f'abrupt jump at {t:.2f} s ({step} dB in 50 ms): crossfade or re-cut on silence')
    # Rendered by the Deep Dive's own renderer: run.py leaves its plan and final.mp4 in cut30/work (Max 12-21: the
    # first template cut was drawn with PIL in default DejaVu fonts and its captions looked off-brand).
    for f in ('production.json', 'work/plan.json', 'work/final.mp4'):
        if not os.path.isfile(os.path.join(d, f)):
            p.append(f'cut30/{f} missing: render the cut with {RENDERER} --work cut30/work, never a stand-in renderer')
    # The RENDER is graded, not just the paper plan.
    rg = plan.get('render_grade') or {}
    if rg.get('letter') != 'A+':
        p.append("render_grade.letter must be 'A+' after watching the render (paper A+ is not enough)")
    stills = [x for x in rg.get('stills') or [] if os.path.isfile(os.path.join(run, x)) or os.path.isfile(x)]
    if len(stills) < 4:
        p.append('render_grade.stills: look at >= 4 stills of the render (0 s, each cut point, end) and list them')
    tr = rg.get('transcript') or ''
    tpath = tr if os.path.isfile(tr) else os.path.join(run, tr)
    if not tr or not os.path.isfile(tpath):
        p.append('render_grade.transcript: transcribe the render (whisper) and save it')
    else:
        heard = norm(open(tpath, encoding='utf-8').read())
        quote = norm((plan.get('hot_quote') or {}).get('text', ''))
        if quote and quote[:40] not in heard:
            p.append('the hot quote is not heard in the render transcript')
    # The speaker finishes the line inside the opening clip (Max 12-22: "we cut off the cold open before she says
    # stand ... we do that a lot"). The old check read only the quote's first 40 characters, so a clip that stopped a
    # word short passed. Heard from the render's own opening seconds, not the whole transcript.
    quote = (plan.get('hot_quote') or {}).get('text', '')
    lead = 0.0
    for s in plan.get('segments') or []:
        if s.get('kind', 'footage') != 'footage' or not s.get('hot_quote'):
            break
        lead += seg_secs(s)
    if quote and lead > 0:
        try:
            p += cold_open.cut_off_problems(quote, HEAR(mp4, lead))
        except Exception as e:
            p.append(f'could not hear the opening clip ({e}): an unchecked clip is not a passed clip')
    if rg.get('abrupt_starts'):
        p.append(f"render_grade.abrupt_starts not empty: {rg['abrupt_starts']}")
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
