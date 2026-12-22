import os
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dd30_gate as g

PAGE = '{"playedDown": "3 of 30 reports told you about the 709 prisoners"}'
GOOD = {
    'hot_quote': {'text': 'Some regimes are going to topple.', 'speaker': 'President Trump'},
    'segments': [
        {'source': 'src/trump-whole.mp4', 'url': 'https://www.whitehouse.gov/videos/x', 'start': 12.0, 'end': 15.0,
         'hot_quote': True, 'av_sync': 'PASS'},
        {'source': 'src/trump-whole.mp4', 'url': 'https://www.whitehouse.gov/videos/x', 'start': 40.0, 'end': 62.0,
         'av_sync': 'PASS'},
    ],
    'count': {'text': 'Only 3 of 30 reports told you about the 709 prisoners.'},
    'question': 'War, or a deal?',
    'seconds': 29.0,
    'caption': 'x',
    'music': {'crossfade_s': 0.3},
    'production': {'music_beds': 1, 'captions': True, 'lower_half': 'filled', 'renderer': 'pipeline/headlines/run.py'},
    'beats': [
        {'id': 'cold_open', 'footage': True, 'speakers': ['Trump']},
        {'id': 'title', 'text': 'Trump and Cuba: war, or a deal?', 'voiced': True},
        {'id': 'framing', 'line': 'Litmus scored the language of 30 reports.'},
        {'id': 'heat_cards', 'cards': [
            {'outlet': 'ZeroHedge', 'lean': 'right', 'heat': 3.8, 'headline': 'x'},
            {'outlet': 'Truthout', 'lean': 'left', 'heat': 3.4, 'headline': 'y'},
            {'outlet': 'The Hill', 'lean': 'center-left', 'heat': 1.6, 'headline': 'z'}]},
        {'id': 'left_out', 'text': 'Cuba pardoned 709 prisoners, brokered by the U.S. and the Vatican.', 'source': 'Newsweek'},
        {'id': 'reveal', 'text': 'Only 3 of 30 reports told you.'},
        {'id': 'payoff', 'text': 'A deal, brokered with the U.S. and the Vatican.', 'style': 'title',
         'key_detail': 'the U.S. and the Vatican'},
        {'id': 'close', 'text': 'War, or a deal? litmusreport.com'}],
    'render_grade': {'letter': 'A+', 'stills': ['s0.jpg', 's1.jpg', 's2.jpg', 's3.jpg'], 'transcript': 'tr.txt',
                     'abrupt_starts': []},
    'grade': {'letter': 'A+', 'items': {k: True for k in g.RUBRIC}},
    'anti_patterns': {i: 'avoided' for i in g.anti_pattern_ids()},
}


def test_good_plan_passes():
    assert g.check_plan(GOOD, PAGE) == (0, [])


def test_trim_of_our_own_video_fails():
    p = copy.deepcopy(GOOD)
    p['segments'][0]['source'] = 'pipeline/runs/deepdive-cuba-20261221/work/final.mp4'
    code, probs = g.check_plan(p, PAGE)
    assert code == 1 and any('not a trim' in x for x in probs)


def test_blocked_clip_alerts_before_render():
    p = dict(GOOD, blocked={'clip': 'Trump at the Pentagon', 'why': 'bot-walled'})
    code, probs = g.check_plan(p, PAGE)
    assert code == 2 and 'Trump at the Pentagon' in probs[0]


def test_trim_fallback_is_flagged_not_passed():
    code, _ = g.check_plan(dict(GOOD, fallback='trim'), PAGE)
    assert code == 2


def test_hot_quote_must_open():
    p = copy.deepcopy(GOOD)
    p['segments'][0].pop('hot_quote')
    assert g.check_plan(p, PAGE)[0] == 1


def test_count_must_be_on_page_and_single():
    p = copy.deepcopy(GOOD)
    p['count']['text'] = 'Only 4 of 30 reports told you.'
    assert any('not printed on the page' in x for x in g.check_plan(p, PAGE)[1])
    p['count']['text'] = '3 of 30 told you, 4 of 30 played it down'
    assert any('exactly one' in x for x in g.check_plan(p, PAGE)[1])


def test_question_length_and_grade():
    p = dict(GOOD, question='War or a deal.', seconds=45, grade={'letter': 'A', 'items': {}})
    probs = g.check_plan(p, PAGE)[1]
    assert any('"?"' in x for x in probs)
    assert any('outside' in x for x in probs)
    assert any("needs 'A+'" in x for x in probs)
    assert sum('rubric row' in x for x in probs) == len(g.RUBRIC)


def test_missing_plan_fails(tmp_path):
    page = tmp_path / 'page.json'
    page.write_text(PAGE)
    assert g.main([str(tmp_path), '--page', str(page)]) == 1


from test_tiktok_cover import fake_cover  # noqa: E402

g.tiktok_cover.LEDGER = os.devnull + '.none'  # the cover-layout ledger is tested in test_tiktok_cover


g.HEAR = lambda *_: 'Some regimes are going to topple.'  # the opening clip, as heard
FLAT = lambda _: [40.0] * 700  # 35 s of steady level, 50 ms windows


def rendered_dir(tmp_path):
    d = tmp_path / 'cut30'
    d.mkdir(exist_ok=True)
    (d / 'cut-1080.mp4').write_bytes(b'x')
    fake_cover(d / 'tiktok-cover.jpg')
    (d / 'caption.txt').write_text('Only 3 of 30 reports told you. War, or a deal? litmusreport.com')
    (d / 'work').mkdir(exist_ok=True)
    for f in ('production.json', 'work/plan.json', 'work/final.mp4'):
        (d / f).write_text('x')
    for n in range(4):
        (tmp_path / f's{n}.jpg').write_bytes(b'x')
    (tmp_path / 'tr.txt').write_text('Some regimes are going to topple. Only three of thirty...')
    return d


def test_rendered_checks(tmp_path):
    (tmp_path / 'cut30').mkdir()
    assert any('not rendered' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.0, levels=FLAT))
    rendered_dir(tmp_path)
    assert g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.2, levels=FLAT) == []
    assert any('plan said' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 33.0, levels=FLAT))
    p = copy.deepcopy(GOOD)
    p['segments'][1]['av_sync'] = 'FAIL'
    assert any('av_sync' in x for x in g.check_render(str(tmp_path), p, dur=lambda _: 29.0, levels=FLAT))


def test_paper_a_plus_is_not_enough(tmp_path):
    rendered_dir(tmp_path)
    p = copy.deepcopy(GOOD)
    p.pop('render_grade')
    probs = g.check_render(str(tmp_path), p, dur=lambda _: 29.0, levels=FLAT)
    assert any('paper A+ is not enough' in x for x in probs)
    assert any('stills' in x for x in probs) and any('transcript' in x for x in probs)
    p = copy.deepcopy(GOOD)
    (tmp_path / 'tr.txt').write_text('something else entirely')
    assert any('not heard' in x for x in g.check_render(str(tmp_path), p, dur=lambda _: 29.0, levels=FLAT))


def test_music_needs_crossfade_and_no_jump_at_cut(tmp_path):
    rendered_dir(tmp_path)
    p = copy.deepcopy(GOOD)
    p['music'] = {'crossfade_s': 0.0}
    assert any('crossfade' in x for x in g.check_render(str(tmp_path), p, dur=lambda _: 29.0, levels=FLAT))
    # the 12-21 failure: the narrator "just jumps in" at the cut (3.0 s here), a 20 dB step in one window
    jump = lambda _: [40.0] * 60 + [62.0] * 640
    probs = g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.0, levels=jump)
    assert any('abrupt jump at 3.00' in x for x in probs)
    # the same step away from any cut point (a speaker's onset inside a clip) is fine
    inside = lambda _: [40.0] * 200 + [62.0] * 500
    assert g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.0, levels=inside) == []
    p = copy.deepcopy(GOOD)
    p['music'] = {'bed': False}
    assert g.check_render(str(tmp_path), p, dur=lambda _: 29.0, levels=FLAT) == []


def test_narration_voiced_fresh(tmp_path):
    p = copy.deepcopy(GOOD)
    p['segments'].insert(1, {'kind': 'narration', 'text': 'The same week, Cuba freed 709 prisoners.',
                             'vo': 'cut30/vo-1.mp3', 'secs': 3.5, 'voiced_for_cut': True})
    assert g.check_plan(p, PAGE) == (0, [])
    p['segments'][1]['vo'] = 'pipeline/runs/deepdive-cuba-20261221/work/final.mp4'
    assert any('full video' in x for x in g.check_plan(p, PAGE)[1])
    p['segments'][1].update(vo='cut30/vo-1.mp3', voiced_for_cut=False)
    assert any('voiced fresh' in x for x in g.check_plan(p, PAGE)[1])
    assert g.cut_points(dict(GOOD, segments=[{'kind': 'card', 'secs': 2}, *GOOD['segments']])) == [2.0, 5.0]


def test_levels_db_real_file(tmp_path):
    import shutil, subprocess
    if not shutil.which('ffmpeg'):
        return
    f = tmp_path / 'a.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=16000:cl=mono', '-f', 'lavfi',
                    '-i', 'sine=f=440:r=16000', '-filter_complex', '[0]atrim=0:1[a];[1]atrim=0:1[b];[a][b]concat=n=2:v=0:a=1',
                    str(f)], check=True)
    assert g.abrupt_at_cuts(g.levels_db(str(f)), [1.0]) and not g.abrupt_at_cuts(g.levels_db(str(f)), [0.5])


def test_main_end_to_end(tmp_path):
    (tmp_path / 'cut30').mkdir()
    (tmp_path / 'cut30' / 'plan.json').write_text(json.dumps(GOOD))
    page = tmp_path / 'page.json'
    page.write_text(PAGE)
    assert g.main([str(tmp_path), '--page', str(page)]) == 0
    assert g.main([str(tmp_path), '--page', str(page), '--rendered']) == 1  # no render yet


def beat(p, i):
    return next(b for b in p['beats'] if b['id'] == i)


def test_template_beats_in_order():
    p = copy.deepcopy(GOOD)
    p['beats'][2], p['beats'][3] = p['beats'][3], p['beats'][2]   # heat cards before the framing line
    assert any('in that order' in x for x in g.check_plan(p, PAGE)[1])


def test_framing_count_matches_reveal():
    # 12-21: the framing said "29 reports" while the reveal said "3 of 30"
    p = copy.deepcopy(GOOD)
    beat(p, 'framing')['line'] = 'Litmus scored the language of 29 reports.'
    assert any("page's one number" in x for x in g.check_plan(p, PAGE)[1])
    beat(p, 'framing')['line'] = 'Here is who ran hot.'
    assert any('says what Litmus did' in x for x in g.check_plan(p, PAGE)[1])


def test_cards_need_both_sides_and_hot_and_calm():
    p = copy.deepcopy(GOOD)
    for c in beat(p, 'heat_cards')['cards']:
        c['lean'] = 'right'
    assert any('left and the right' in x for x in g.check_plan(p, PAGE)[1])
    p = copy.deepcopy(GOOD)
    for c in beat(p, 'heat_cards')['cards']:
        c['heat'] = 3.5
    assert any('calm one' in x for x in g.check_plan(p, PAGE)[1])


def test_left_out_payoff_close_production():
    p = copy.deepcopy(GOOD)
    beat(p, 'left_out').pop('source')
    beat(p, 'payoff')['style'] = 'card'
    beat(p, 'close')['text'] = 'War, or a deal?'
    p['production'] = {'music_beds': 2, 'captions': False}
    probs = g.check_plan(p, PAGE)[1]
    for want in ('attributed', 'title type', 'litmusreport.com', 'one bed', 'captions', 'lower_half'):
        assert any(want in x for x in probs), want


def test_template_example_passes():
    ex = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'dd30', '2026-12-21-cuba.plan.json')
    plan = json.load(open(ex, encoding='utf-8'))
    plan['anti_patterns'] = {i: 'avoided' for i in g.anti_pattern_ids()}
    code, probs = g.check_plan(plan, 'Only 3 of 30 mention the release of the prisoners')
    # its shape passes; built before two later rulings that morning: over the 30-second cap (D11) and
    # Díaz-Canel never named aloud (D12)
    assert sorted(probs) == sorted(['seconds 34.7 outside 20-30',
                                    'the anchor never says Díaz-Canel: name every quoted person aloud ("Pete Hegseth: ...")'])


def test_own_renderer_required(tmp_path):
    p = copy.deepcopy(GOOD)
    p['production']['renderer'] = 'ffmpeg+PIL'
    assert any('stand-in' in x for x in g.check_plan(p, PAGE)[1])
    d = rendered_dir(tmp_path)
    os.remove(d / 'work' / 'plan.json')
    assert any('work/plan.json missing' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.0, levels=FLAT))


def test_anti_patterns_file_has_ids():
    ids = g.anti_pattern_ids()
    assert ids[:3] == ['D1', 'D2', 'D3'] and len(ids) >= 9


def test_every_anti_pattern_named_in_plan():
    p = copy.deepcopy(GOOD)
    del p['anti_patterns']['D4']
    code, probs = g.check_plan(p, PAGE)
    assert code == 1 and any('anti_patterns' in x and 'D4' in x for x in probs)
    p['anti_patterns']['D4'] = '  '
    assert g.check_plan(p, PAGE)[0] == 1


def test_title_is_voiced():
    p = copy.deepcopy(GOOD)
    p['beats'][1]['voiced'] = False
    code, probs = g.check_plan(p, PAGE)
    assert code == 1 and any('reads the title aloud' in x for x in probs)


def test_payoff_carries_key_detail():
    p = copy.deepcopy(GOOD)
    p['beats'][6]['text'] = 'Threats: most reports. Prisoners: three.'
    code, probs = g.check_plan(p, PAGE)
    assert code == 1 and any('key_detail' in x for x in probs)
    del p['beats'][6]['key_detail']
    assert g.check_plan(p, PAGE)[0] == 1


def posts_plan():
    p = copy.deepcopy(GOOD)
    beat(p, 'cold_open')['kind'] = 'posts'
    p['beats'].insert(0, {'id': 'setup', 'who': 'Minnesota Legislature', 'what': 'dropped Easter, kept Eid',
                          'when': 'Dec. 15', 'where': 'Minnesota', 'why': 'its 2026 session calendar',
                          'line': "Minnesota's Legislature dropped Easter from its 2026 calendar and kept Eid.",
                          'voiced': True})
    p['segments'].insert(0, {'kind': 'narration', 'setup': True, 'text': 'x', 'vo': 'cut30/vo-0.mp3', 'secs': 3.0,
                             'voiced_for_cut': True})
    return p


def test_posts_need_setup_first():
    # Max 12-21 9:57 AM on the Easter cut: "we gotta film it before the Twitter things ... Who, what, when, where, why."
    assert g.check_plan(posts_plan(), PAGE) == (0, [])
    p = posts_plan()
    p['beats'].pop(0)
    assert any('setup line comes first' in x for x in g.check_plan(p, PAGE)[1])
    p = posts_plan()
    p['segments'].pop(0)
    assert any('segment 0 must be the setup' in x for x in g.check_plan(p, PAGE)[1])
    p = posts_plan()
    p['beats'][0]['why'] = ''
    p['beats'][0]['line'] = ' '.join(['word'] * 30)
    probs = g.check_plan(p, PAGE)[1]
    assert any('name the why' in x for x in probs) and any('at most 25 words' in x for x in probs)


def test_setup_only_before_posts():
    p = posts_plan()
    beat(p, 'cold_open')['kind'] = 'on_camera'
    assert any('only before posts' in x for x in g.check_plan(p, PAGE)[1])


def test_hard_30_second_cap(tmp_path):
    assert any('outside 20-30' in x for x in g.check_plan(dict(GOOD, seconds=30.5), PAGE)[1])
    rendered_dir(tmp_path)
    assert any('runs 31.0 s' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 31.0, levels=FLAT))


def test_every_quoted_person_named_aloud():
    # Max 12-21 9:59 AM: "You gotta name these people too. Pete Hegseth, Robert Barron."
    p = copy.deepcopy(GOOD)
    p['segments'].insert(1, {'kind': 'narration', 'text': 'President Trump:', 'vo': 'cut30/vo-n.mp3', 'secs': 1.0,
                             'voiced_for_cut': True})
    p['segments'][0]['hot_quote'] = True
    assert not any('anchor never says' in x for x in g.check_plan(p, PAGE)[1])
    beat(p, 'cold_open')['speakers'] = ['President Trump', 'Pete Hegseth']
    assert not any('President Trump' in x and 'never says' in x for x in g.check_plan(p, PAGE)[1])
    assert any('anchor never says Pete Hegseth' in x for x in g.check_plan(p, PAGE)[1])
    beat(p, 'cold_open')['speakers'] = []
    assert any('cold_open.speakers' in x for x in g.check_plan(p, PAGE)[1])


def test_speaker_not_cut_off(tmp_path):
    # 12-22: DeLauro's clip ended before "stand"; the old 40-character check passed it
    rendered_dir(tmp_path)
    p = copy.deepcopy(GOOD)
    p['hot_quote']['text'] = "They're basically stealing this building, and we can't let this stand."
    (tmp_path / 'tr.txt').write_text(p['hot_quote']['text'])
    old, g.HEAR = g.HEAR, (lambda *_: "They're basically stealing this building.")
    try:
        probs = g.check_render(str(tmp_path), p, dur=lambda _: 29.2, levels=FLAT)
        assert any('cuts the speaker off' in x and 'stand' in x for x in probs)
        g.HEAR = lambda *_: "They're basically stealing this building, and we can't let this stand."
        assert g.check_render(str(tmp_path), p, dur=lambda _: 29.2, levels=FLAT) == []
    finally:
        g.HEAR = old


def test_cut_off_problems():
    co = g.cold_open
    line = "They're basically stealing this building, and we can't let this stand."
    assert co.cut_off_problems(line, "They're basically stealing this building, and we can't let this stand.") == []
    assert 'stand' in co.cut_off_problems(line, "They're basically stealing this building.")[0]
    assert 'first word' in co.cut_off_problems(line, "basically stealing this building, and we can't let this stand.")[0]
    assert 'no caption' in co.cut_off_problems('', 'anything')[0]
