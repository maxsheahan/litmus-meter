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


if __name__ == "__main__":
    unittest.main()
