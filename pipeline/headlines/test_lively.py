"""The lively format (Max 2026-12-23, "What can we do to make this more lively?"): the first cut of 12-23 fails, a lively one passes."""
import os, sys, unittest
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tools")]
import check_production  # noqa: E402,F401  (puts facts_block on the path)
import footage, lively, plan, story_mix  # noqa: E402
import cold_open

FACT = "Eisenkot said aid was not discussed in the meeting and that he would have to speak to Netanyahu."
WH = {"clip": "https://www.whitehouse.gov/x.mp4", "url": "https://www.whitehouse.gov/x", "start": 3, "secs": 2.5, "label": "Donald Trump, Dec. 22", "source": "White House"}


def prod():
    return {"date": "2026-12-24", "cold_open": {"secs": 3.0},
            "footage": {"say": {**WH, "caption": "They don't need it anymore."}, "room": {**WH, "start": 20}},
            "loop": {"question": "b0", "answer": "b3", "holds": ["not discussed"], "held_fact": FACT},
            "beats": [{"id": "b0", "line": "Trump says the aid is over. Is it?"},
                      {"id": "facts", "line": "Two leaders met.", "show": [{"quote": "Two leaders met."}]},
                      {"id": "v1", "bite": "say", "line": "They don't need it anymore."},
                      {"id": "b1", "line": "The Blaze ran hot.", "show": [{"g": "blaze"}, {"v": "room"}]},
                      {"id": "b2", "line": "Few reports say it.", "show": [{"stat": "5 of 43"}, {"v": "room", "from": 6}]},
                      {"id": "b3", "line": "The aid was not discussed, he said.", "show": [{"quote": "Eisenkot said aid was not discussed in the meeting"}]}]}


def tl(marks, clips, total=80.0, answer=50.0, question=0.0):
    items = [{"kind": "g", "name": f"c{i}", "tin": t, "tout": t + 3} for i, t in enumerate(marks)]
    items += [{"kind": "clip", "name": "room", "tin": a, "tout": z} for a, z in clips]
    return {"total": total, "opening": {"end": 5.0}, "signoff": {"start": 70.0}, "beats": [{"id": "b1", "items": items}],
            "segs": {"b0": {"vs": question, "start": question}, "b3": {"vs": answer, "start": answer}}}


class Production(unittest.TestCase):
    def bad(self, p): return " | ".join(lively.production_problems(p))

    def test_a_lively_production_passes(self):
        self.assertEqual(lively.production_problems(prod()), [])
        self.assertEqual(footage.problems(prod()), [])

    def test_the_1223_first_cut_fails_and_older_ones_are_left_alone(self):
        p = prod(); p.pop("loop"); p["beats"] = [b for b in p["beats"] if not b.get("bite")]
        for b in p["beats"]: b["show"] = [s for s in b.get("show", []) if "v" not in s]
        self.assertIn("no open loop", self.bad(p)); self.assertIn("comes back 0 times", self.bad(p)); self.assertIn("no sound clip", self.bad(p))
        p["date"] = "2026-12-23"
        self.assertEqual(lively.production_problems(p), [])

    def test_one_shot_shown_again_counts_once(self):
        p = prod(); p["beats"][4]["show"][1].pop("from")
        self.assertIn("comes back 2 times", self.bad(p))

    def test_the_answer_may_not_leak_early(self):
        p = prod(); p["beats"][1]["show"].append({"quote": FACT})
        self.assertIn("gives the answer away", self.bad(p))

    def test_a_held_fact_must_be_shown_with_the_answer(self):
        p = prod(); p["beats"][-1]["show"] = []
        self.assertIn("must quote it on screen", self.bad(p))

    def test_no_footage_ships_only_after_a_real_search_and_says_so(self):
        p = prod(); p["beats"] = [b for b in p["beats"] if not b.get("bite")]
        p["footage_short"] = {"why": "the hearing was closed", "tried": ["https://a.gov/1"]}
        self.assertIn("footage_short needs", self.bad(p)); self.assertEqual(lively.fallback_line(p), "")
        p["footage_short"]["tried"] += ["https://b.gov/1", "https://c.gov/1"]
        self.assertEqual(self.bad(p), ""); self.assertTrue(lively.fallback_line(p).startswith("FALLBACK: footage"))


class Footage(unittest.TestCase):
    def test_words_credit_and_source(self):
        p = prod(); p["beats"][2]["line"] = "They need it."
        self.assertIn("whole line word for word", " ".join(footage.problems(p)))
        p = prod(); p["footage"]["room"] = {**WH, "source": "", "url": "https://www.youtube.com/watch?v=x"}
        bad = " ".join(footage.problems(p))
        self.assertIn("is missing", bad); self.assertIn("not a source we use", bad)


    def test_news_clips_are_short_and_credited(self):
        """Max 12-23: "Yeah, short credited clips are okay." """
        p = prod(); p["footage"]["room"].update(url="https://www.cbsnews.com/video/x", source="CBS News")
        self.assertEqual(footage.problems(p), [])
        t = tl([], [(12, 18), (30, 34)])
        for b in t["beats"]:
            for it in b["items"]: it["source"] = "CBS News"
        self.assertEqual(footage.news_problems(p, t), [])
        t["beats"][0]["items"][1].update(tin=18, tout=22)  # two clips back to back are one long one
        self.assertIn("CBS News footage runs 10.0 s", footage.news_problems(p, t)[0])
        for u in ("https://x.com/RapidResponse47/status/1", "https://www.gov.il/x", "https://www.dvidshub.net/video/1", "https://www.gov.uk/x"):
            p["footage"]["room"]["url"] = u; self.assertEqual(footage.news_problems(p, t), [], u)
        p["footage"]["room"].update(url="https://www.cbsnews.com/video/x", source="")
        self.assertIn("is missing", " ".join(footage.problems(p)))

    def test_a_strip_is_not_footage_and_needs_a_credit_elsewhere(self):
        p = prod(); p["footage"]["strip"] = {**WH, "source": "Pool"}; p["beats"][1]["show"].append({"v": "strip", "band": True})
        self.assertIn("prints no credit", " ".join(footage.problems(p)))
        p["footage"]["strip"]["source"] = "White House"; self.assertEqual(footage.problems(p), [])
        p["beats"][4]["show"][1]["band"] = True
        self.assertIn("comes back 2 times", " ".join(lively.production_problems(p)))

    def test_a_photo_is_a_picture_not_footage(self):
        p = prod(); p["footage"]["room"] = {**WH, "clip": "https://www.whitehouse.gov/x.jpg"}
        self.assertIn("comes back 1 times", " ".join(lively.production_problems(p)))
        self.assertIn("zoompan", footage.vf({"photo": True}, 2.0))
        self.assertNotIn("boxblur", footage.vf({"w": 540, "h": 960, "crop": [540, 960, 0, 0]}, 2.0))


class Timeline(unittest.TestCase):
    CLIPS = [(12, 16), (30, 34), (52, 56)]
    MARKS = [5, 8, 16, 20, 24, 27, 34, 38, 42, 47, 56, 60, 65]

    def bad(self, *a, **k): return " | ".join(lively.timeline_problems(prod(), tl(*a, **k)))

    def test_a_lively_timeline_passes(self):
        self.assertEqual(self.bad(self.MARKS, self.CLIPS), "")

    def test_a_card_that_sits_fails(self):
        self.assertIn("one picture", self.bad([m for m in self.MARKS if m not in (38, 42)], self.CLIPS))

    def test_footage_only_early_fails(self):
        bad = self.bad(self.MARKS + [30, 52], self.CLIPS[:1])
        self.assertIn("without footage", bad); self.assertIn("second half", bad)

    def test_late_question_and_early_answer_fail(self):
        self.assertIn("open question starts", self.bad(self.MARKS, self.CLIPS, question=14))
        self.assertIn("hold it past", self.bad(self.MARKS, self.CLIPS, answer=20))


class HeldFactOnTheFactsCard(unittest.TestCase):
    def test_only_the_named_fact_may_leave_the_card(self):
        p = prod(); self.assertEqual(lively.held(p), FACT)
        p["date"] = "2026-12-23"; self.assertEqual(lively.held(p), "")


class OutOfFootage(unittest.TestCase):
    """12-23 test build: a card that faded in as footage ended left three blank frames."""
    def test_a_card_after_footage_does_not_fade_in(self):
        P = {"footage": {"room": WH}, "beats": [{"id": "b0", "line": "Hook?"}, {"id": "v1", "bite": "room", "line": "So."},
             {"id": "b1", "line": "He lost. His bill won.", "show": [{"quote": "He lost.", "in": "start", "out": "end"}]}],
             "closing": {"beat": "b1", "payoff": {"lines": ["His bill", "won."], "in": "won"}}}
        w = lambda *x: [[i * 0.7, i * 0.7 + 0.5, s] for i, s in enumerate(x)]
        v = {"segs": [{"seg": "b0", "secs": 1.0, "iv": w("Hook?")}, {"seg": "v1", "secs": 2.0, "iv": w("So."), "bite": True},
                      {"seg": "b1", "secs": 4.0, "iv": w("He", "lost.", "His", "bill", "won.")},
                      {"seg": "signoff", "secs": 4.0, "iv": w("The", "full", "litmus", "dot", "com.")}]}
        t = plan.build(P, v, {})
        clip, card = t["beats"][0]["items"][0], t["beats"][1]["items"][0]
        self.assertEqual((clip["kind"], clip["tout"], card["fx"]), ("clip", card["tin"], "none"))


class Music(unittest.TestCase):
    """12-23: the theme sat 19.5 dB under the voice, no beat to hear. The lively mix sits 8-16 under and comes up in the gaps."""
    def test_a_buried_theme_fails_and_a_loud_one_too(self):
        self.assertTrue(story_mix.level_problems(19.5, 6.5)); self.assertTrue(story_mix.level_problems(6.0, 3.0))
        self.assertEqual(story_mix.level_problems(9.1, 3.1), [])


if __name__ == "__main__":
    unittest.main()


# 2026-12-24: the clip's room tone stopped dead where the theme starts, and the run mixed the tail by hand
def _tone(level, secs, sr=48000):
    return (np.random.default_rng(1).standard_normal(int(secs * sr)) * level).astype(np.float32)


def test_room_tone_runs_past_the_cut_and_fades():
    x, k = np.concatenate([_tone(.2, 1), _tone(.01, 1.5)]), int(2 * 48000)
    tail, kind = cold_open.room_tail(x, k, 48000)
    assert kind == "its own" and len(tail) == int(cold_open.TAIL_SECS * 48000)
    assert np.abs(tail[:2400]).max() > .01 and np.abs(tail[-480:]).max() < .002


def test_the_next_word_is_never_let_in():
    x, k = np.concatenate([_tone(.2, 1), _tone(.01, 1), _tone(.2, 1)]), int(2 * 48000)
    tail, kind = cold_open.room_tail(x, k, 48000)
    assert kind == "mirrored" and np.abs(tail).max() < .06
    assert cold_open.room_tail(x[:k], k, 48000)[1] == "mirrored"      # the file ends at the cut
    assert cold_open.room_tail(_tone(.2, 3), k, 48000) == (None, "none")


def _clip(path, black):
    """2 s of moving picture; black = (from, to) seconds where it is black, or None."""
    import subprocess
    hole = f",drawbox=color=black:t=fill:enable='between(t,{black[0]},{black[1]})'" if black else ""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=360x640:r=30:d=2", "-vf", "format=yuv420p" + hole, str(path)], check=True)
    return str(path)


def test_a_clip_that_goes_black_is_caught(tmp_path):
    """12-29: 0.7 s of black under the speaker's words passed every check."""
    whole, holed = _clip(tmp_path / "a.mp4", None), _clip(tmp_path / "b.mp4", (0.8, 1.5))
    assert cold_open.dark_spells("-i", whole) == []
    spells = cold_open.dark_spells("-i", holed)
    assert len(spells) == 1 and abs(spells[0][0] - 0.8) < 0.1 and abs(spells[0][1] - 0.7) < 0.1
    assert "black" in cold_open.dark_problems("x", spells)[0]
    assert cold_open.dark_problems("x", spells, "a blackout is the story") == []


def test_footage_frames_refuse_black_past_the_clips_own_secs(tmp_path):
    import json
    import pytest
    (tmp_path / "footage").mkdir()
    item = {"kind": "clip", "name": "threat", "dir": "footage/threat", "from": 0.0, "n": 54}  # on screen 1.8 s
    (tmp_path / "timeline.json").write_text(json.dumps({"beats": [{"items": [item]}]}))
    meta = {"path": _clip(tmp_path / "b.mp4", (1.2, 1.9)), "w": 360, "h": 640, "secs": 2.0, "start": 0, "photo": False}
    put = lambda **k: (tmp_path / "footage" / "meta.json").write_text(json.dumps({"threat": {**meta, **k}}))
    put()
    with pytest.raises(ValueError, match="threat: the picture is black"):
        footage.frames(str(tmp_path))
    put(dark_ok="the lights went out")
    assert footage.frames(str(tmp_path)) == 1


FACE = os.path.join(HERE, "..", "tiktok_gap", "examples", "2026-12-23-trump-accounts", "trump-frame.jpg")  # face box x 215-484, y 228-497 of 720x1280


def _face_clip(path, down):
    """1 s of 1080x1920 with that face pushed `down` pixels: about 400 px wide, its top at y 342 + down."""
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "1", "-i", FACE, "-vf", f"scale=1080:1920,pad=1080:{1920 + down}:0:{down}:gray,crop=1080:1920:0:0,fps=30,format=yuv420p", str(path)], check=True)
    return str(path)


def _put_footage(tmp_path, clip, **k):
    import json
    (tmp_path / "footage").mkdir(exist_ok=True)
    (tmp_path / "timeline.json").write_text(json.dumps({"beats": [{"items": [{"kind": "clip", "name": "ask", "dir": "footage/ask", "from": 0.0, "n": 30}]}]}))
    (tmp_path / "footage" / "meta.json").write_text(json.dumps({"ask": {"path": clip, "w": 1080, "h": 1920, "secs": 1.0, "start": 0, "photo": False, **k}}))


def test_a_label_over_a_face_is_caught(tmp_path):
    """12-30: the name label and caption covered Mike Waltz's face in two clips and every check passed."""
    import pytest
    _put_footage(tmp_path, _face_clip(tmp_path / "high.mp4", 0))
    assert footage.frames(str(tmp_path)) == 1
    low = _face_clip(tmp_path / "low.mp4", 650)  # the face runs y 990-1400, the label sits at 1140
    _put_footage(tmp_path, low)
    with pytest.raises(ValueError, match="ask: the name label or caption covers a face"):
        footage.frames(str(tmp_path))
    _put_footage(tmp_path, low, face_ok="a poster on the wall")
    assert footage.frames(str(tmp_path)) == 1


def test_the_cold_opens_own_boxes_count(tmp_path):
    line = "Colleagues, he was damn right to give that order."
    assert cold_open.cold_boxes(line) == [(60, 1280, 860, 1430), (60, 1078, 860, 1250)]  # two caption lines above the name
    assert len(cold_open.cold_boxes("")) == 1
    for down, bad in ((0, 0), (600, 1)):
        pics = cold_open.bare_pictures(_face_clip(tmp_path / f"{down}.mp4", down), 0, 1.0, str(tmp_path))
        assert len(cold_open.face_problems("the clip", pics, cold_open.cold_boxes(line))) == bad


def test_one_stray_find_does_not_stop_a_video():
    face = (300, 1000, 400, 400)
    assert cold_open.covered([face], [cold_open.LABEL_BOX]) and not cold_open.covered([(300, 700, 400, 480)], [cold_open.LABEL_BOX])


def _flash_clip(path, peak, hold=0.0):
    """2 s of moving picture that fades to white and back, `peak` seconds in, over 0.3 s; hold = the last picture held that long."""
    import subprocess
    a = f"(1-min(1,abs(T-{peak})/0.15))"
    vf = f"format=yuv420p,geq=lum='lum(X,Y)*(1-{a})+235*{a}':cb='(cb(X,Y)-128)*(1-{a})+128':cr='(cr(X,Y)-128)*(1-{a})+128'" + (f",tpad=stop_mode=clone:stop_duration={hold}" if hold else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=180x320:r=30:d=2", "-vf", vf, str(path)], check=True)
    return str(path)


def test_a_flash_to_white_is_caught(tmp_path):
    """12-31: NBC's clip flashed white after Donald Trump's last word and the cut showed it for 0.6 s; every check passed."""
    assert cold_open.flash_spells("-i", _clip(tmp_path / "a.mp4", None)) == []
    spells = cold_open.flash_spells("-i", _flash_clip(tmp_path / "b.mp4", 1.2))
    assert len(spells) == 1 and abs(spells[0][0] - 1.1) < 0.1
    assert "washes out to white" in cold_open.flash_problems("x", spells)[0]
    assert cold_open.flash_problems("x", spells, "the bomb's own flash") == []


def test_wash_rules_on_measured_numbers():
    talk = [(30, 200)] * 60
    run = lambda tail: cold_open.wash_spells(*zip(*(talk + tail)))
    assert run([(90, 205)] * 10)                                   # stopped on a grey, half-washed picture and held it
    assert not run([(90 + i % 3, 205 - i % 2) for i in range(20)])  # a hard cut to a hazy scene moves on and never reaches white
    assert not run([(200, 235)] * 2 + talk)                        # a press camera's flash
    assert run([(90, 205), (160, 225), (230, 235), (160, 225), (90, 205)] + talk)


def test_footage_frames_refuse_a_flash(tmp_path):
    import json
    import pytest
    (tmp_path / "footage").mkdir()
    (tmp_path / "timeline.json").write_text(json.dumps({"beats": [{"items": [{"kind": "clip", "name": "noplan", "dir": "footage/noplan", "from": 0.0, "n": 60}]}]}))
    meta = {"path": _flash_clip(tmp_path / "b.mp4", 1.8), "w": 180, "h": 320, "secs": 2.0, "start": 0, "photo": False}
    put = lambda **k: (tmp_path / "footage" / "meta.json").write_text(json.dumps({"noplan": {**meta, **k}}))
    put()
    with pytest.raises(ValueError, match="noplan: the picture washes out"):
        footage.frames(str(tmp_path))
    put(flash_ok="lightning")
    assert footage.frames(str(tmp_path)) == 1


def _two_shots(path, at):
    """2 s: one picture, then another from `at` seconds on."""
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=180x320:r=30:d={at}", "-f", "lavfi", "-i", f"smptebars=s=180x320:r=30:d={2 - at}",
                    "-filter_complex", "[0][1]concat=n=2,format=yuv420p", str(path)], check=True)
    return str(path)


def test_footage_frames_refuse_a_clip_that_runs_into_another_shot(tmp_path):
    """2027-01-01: three clips ran on into the next shot, one under the wrong name; every check passed."""
    import json
    import pytest
    (tmp_path / "footage").mkdir()
    (tmp_path / "timeline.json").write_text(json.dumps({"beats": [{"items": [{"kind": "clip", "name": "carney", "dir": "footage/carney", "from": 0.0, "n": 60}]}]}))
    put = lambda src, **k: (tmp_path / "footage" / "meta.json").write_text(json.dumps({"carney": {"path": src, "w": 180, "h": 320, "secs": 2.0, "start": 0, "photo": False, **k}}))
    two = _two_shots(tmp_path / "two.mp4", 1.8)
    put(two)
    with pytest.raises(ValueError, match="carney: the picture cuts to another shot 1.8 s"):
        footage.frames(str(tmp_path))
    put(two, cut_ok="both shots are the same plant")
    assert footage.frames(str(tmp_path)) == 1
    put(_clip(tmp_path / "one.mp4", None))
    assert footage.frames(str(tmp_path)) == 1


def test_one_run_at_a_time_in_a_work_folder(tmp_path):
    """2027-01-01: two renders of one work folder at once broke each other."""
    import pytest
    import run
    held = run.only_run(str(tmp_path))
    with pytest.raises(SystemExit, match="another run is using"):
        run.only_run(str(tmp_path))
    held.close()
    run.only_run(str(tmp_path)).close()
