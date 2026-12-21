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
    'grade': {'letter': 'A+', 'items': {k: True for k in g.RUBRIC}},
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


def test_rendered_checks(tmp_path):
    d = tmp_path / 'cut30'
    d.mkdir()
    assert any('not rendered' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.0))
    (d / 'cut-1080.mp4').write_bytes(b'x')
    (d / 'thumb-tiktok-cover.jpg').write_bytes(b'x')
    (d / 'caption.txt').write_text('Only 3 of 30 reports told you. War, or a deal? litmusreport.com')
    assert g.check_render(str(tmp_path), GOOD, dur=lambda _: 29.2) == []
    assert any('plan said' in x for x in g.check_render(str(tmp_path), GOOD, dur=lambda _: 33.0))
    p = copy.deepcopy(GOOD)
    p['segments'][1]['av_sync'] = 'FAIL'
    assert any('av_sync' in x for x in g.check_render(str(tmp_path), p, dur=lambda _: 29.0))


def test_main_end_to_end(tmp_path):
    (tmp_path / 'cut30').mkdir()
    (tmp_path / 'cut30' / 'plan.json').write_text(json.dumps(GOOD))
    page = tmp_path / 'page.json'
    page.write_text(PAGE)
    assert g.main([str(tmp_path), '--page', str(page)]) == 0
    assert g.main([str(tmp_path), '--page', str(page), '--rendered']) == 1  # no render yet
