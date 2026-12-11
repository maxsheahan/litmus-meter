#!/usr/bin/env python3
"""Tests for focus_end.py (the beat grid and the end-screen data). Run: python3 -B -m unittest test_focus_end"""
import json, os, unittest
import numpy as np
from focus_end import build, fit_grid, onset_env, SR

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "focus")


def clicks(h, t0, secs=12.0, accent_beats=True):
    """a click on every half-beat from t0; beats (even clicks) louder, the way a drum bed puts the kick on the beat"""
    pcm = np.zeros(int(secs * SR), dtype=np.float64)
    rng = np.random.default_rng(0)
    for i, t in enumerate(np.arange(t0, secs - 0.05, h)):
        k = int(t * SR); amp = 1.0 if (i % 2 == 0 or not accent_beats) else 0.45
        pcm[k:k + 400] += amp * rng.standard_normal(400) * np.exp(-np.arange(400) / 80)
    return pcm


class Grid(unittest.TestCase):
    def test_finds_the_half_beat_and_the_beat_of_a_click_track(self):
        env, dt = onset_env(clicks(0.333, 0.12))
        t0, h = fit_grid(env, dt, 11.5)
        self.assertAlmostEqual(h, 0.333, delta=0.002)
        self.assertAlmostEqual(t0, 0.12, delta=0.02)   # the accented click, not the off-beat at 0.453

    def test_a_beat_just_before_zero_is_kept_not_pushed_a_bar_later(self):
        env, dt = onset_env(clicks(0.333, 0.656))   # beats at 0.656 - 0.666 = -0.01 (unheard) and 0.656
        t0, h = fit_grid(env, dt, 11.5)
        self.assertAlmostEqual(t0, -0.01, delta=0.02)

    def test_another_tempo_and_phase(self):
        env, dt = onset_env(clicks(0.325, 0.25))
        t0, h = fit_grid(env, dt, 11.5)
        self.assertAlmostEqual(h, 0.325, delta=0.002)
        self.assertAlmostEqual(t0, 0.25, delta=0.02)


class Data(unittest.TestCase):
    def test_warsh_end_screen_data_carries_the_focus_calm_and_beat(self):
        s = json.load(open(os.path.join(HERE, "warsh.json")))
        d = build("did-they-answer", s, (0.04, 0.3334))
        self.assertEqual((d["focus"]["lead"], d["focus"]["also"]), ("ducked", ["down", "target"]))
        self.assertEqual(d["focus"]["calm"]["heat"], 1.3)
        self.assertEqual(d["beat"], {"t0": 0.04, "h": 0.3334})
        self.assertEqual((d["ducked"], d["questions"], d["last"]), (6, 11, "Warsh"))

    def test_a_focus_already_in_the_spec_wins(self):
        s = json.load(open(os.path.join(HERE, "carter.json")))
        s["focus"] = {"lead": "down", "also": [], "calm": None}
        self.assertEqual(build("did-they-answer", s, (0, 0.33))["focus"]["lead"], "down")



class Hold(unittest.TestCase):
    def test_hold_flag_is_kept_out_of_the_positional_args(self):
        import focus_end
        seen = {}
        orig_build, orig_grid = focus_end.build, focus_end.music_grid
        focus_end.music_grid = lambda path: (0.0, 0.333)
        focus_end.build = lambda fmt, spec, grid, bg=None: seen.update(fmt=fmt) or {"focus": {"lead": "down", "also": []}, "beat": {"t0": 0.0, "h": 0.333}}
        try:
            import tempfile
            with tempfile.TemporaryDirectory() as d:
                out = os.path.join(d, "o.json")
                spec = os.path.join(HERE, "warsh.json")
                self.assertEqual(focus_end.main(["did-they-answer", spec, "m.mp3", out, "--hold", "1.334"]), 0)
                self.assertEqual(json.load(open(out))["hold"], 1.334)
                self.assertEqual(seen["fmt"], "did-they-answer")
        finally:
            focus_end.build, focus_end.music_grid = orig_build, orig_grid

if __name__ == "__main__":
    unittest.main()
