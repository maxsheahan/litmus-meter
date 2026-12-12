#!/usr/bin/env python3
"""Tests for end_tail.py's no-narration mode (Max 2026-12-11: music and text only). Run: python3 -B -m unittest test_end_tail"""
import os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def tone_file(path, secs, fade_from):
    """a 440 Hz tone (stands in for the music) that is silent after fade_from seconds"""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=f=440:d={secs}:sample_rate=48000",
                    "-af", f"volume=0.2,volume=enable='gte(t,{fade_from})':volume=0", "-c:a", "aac", path], check=True)


def run(path):
    return subprocess.run([sys.executable, os.path.join(HERE, "end_tail.py"), path, "none", ""], capture_output=True, text=True)


class NoNarration(unittest.TestCase):
    def test_music_to_the_end_passes(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.m4a"); tone_file(p, 6, 99)
            r = run(p); self.assertEqual(r.returncode, 0, r.stdout); self.assertIn('"PASS"', r.stdout)

    def test_music_gone_before_the_end_fails(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "b.m4a"); tone_file(p, 6, 3.0)
            r = run(p); self.assertEqual(r.returncode, 1, r.stdout); self.assertIn("bed is gone", r.stdout)


if __name__ == "__main__":
    unittest.main()
