import os
import shutil
import subprocess
import tempfile
import unittest
import numpy as np
import av_sync as av


class Sync(unittest.TestCase):
    def test_audio_lag_found(self):
        rng = np.random.default_rng(1)
        src = rng.standard_normal(8000 * 10).astype(np.float32)
        self.assertAlmostEqual(av.best_audio_lag(src, src[8000 * 3:8000 * 5], 8000), 3.0, places=3)

    def test_frame_lag_found(self):
        rng = np.random.default_rng(2)
        src = rng.integers(0, 255, (200, 36 * 64)).astype(np.float32)
        self.assertAlmostEqual(av.best_frame_lag(src, src[57:97]), 5.7, places=3)

    def test_kennedy_offset_fails(self):
        # 2026-12-20: sound at 600.00 s, picture at 589.90 s in the Fox source
        self.assertTrue(any("apart" in p for p in av.verdict(600.0, 589.9, 600.0)))

    def test_in_sync_passes(self):
        self.assertEqual(av.verdict(600.0, 600.03, 600.0), [])

    def test_wrong_start_fails(self):
        self.assertTrue(any("not at ss" in p for p in av.verdict(602.0, 602.0, 600.0)))

    def test_a_two_second_clip_is_probed_from_its_start(self):
        # 2026-12-28: the 2.0 s Dec. 24 bite had nothing left at the old fixed 2.0 s probe
        self.assertEqual(av.probe_window(2.0), (0.0, 2.0))
        self.assertEqual(av.probe_window(10.0), (2.0, 4.0))
        self.assertEqual(av.probe_window(4.5), (2.0, 2.5))
        with self.assertRaises(SystemExit):
            av.probe_window(0.5)

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg not installed")
    def test_short_clip_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            src, good, bad = (os.path.join(d, n) for n in ("src.mkv", "good.mkv", "bad.mkv"))
            ff = ["ffmpeg", "-v", "error", "-y"]
            subprocess.run(ff + ["-f", "lavfi", "-i", "testsrc2=s=320x180:r=30:d=20", "-f", "lavfi", "-i",
                                 "anoisesrc=d=20:r=16000:seed=7", "-c:v", "ffv1", "-c:a", "pcm_s16le", src], check=True)
            for out, vs in ((good, 8), (bad, 7)):
                subprocess.run(ff + ["-ss", str(vs), "-t", "2", "-i", src, "-ss", "8", "-t", "2", "-i", src, "-map", "0:v",
                                     "-map", "1:a", "-c:v", "ffv1", "-c:a", "pcm_s16le", out], check=True)
            self.assertEqual(av.verdict(*av.offsets(good, src, src, 8.0), 8.0), [])
            self.assertTrue(any("apart" in p for p in av.verdict(*av.offsets(bad, src, src, 8.0), 8.0)))


if __name__ == "__main__":
    unittest.main()
