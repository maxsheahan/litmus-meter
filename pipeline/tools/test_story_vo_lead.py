#!/usr/bin/env python3
"""Music first (Max 2026-12-16): the opening segment's voice starts two beats in. Run: python3 -B -m unittest test_story_vo_lead"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import story_vo


class MusicFirst(unittest.TestCase):
    def test_first_lead_is_two_beats(self):
        self.assertAlmostEqual(story_vo.FIRST_LEAD, 2 * story_vo.BT)
        self.assertGreaterEqual(story_vo.FIRST_LEAD, 1.32)

    def test_first_segment_holds_longer(self):
        # a 2.3 s line needs more beats when it leads with two beats of music
        self.assertGreater(story_vo.beats_needed("b0", 2.3, first=True), story_vo.beats_needed("b0", 2.3))

    def test_later_segments_unchanged(self):
        self.assertEqual(story_vo.beats_needed("b1", 2.3), story_vo.beats_needed("b1", 2.3, first=False))


if __name__ == "__main__":
    unittest.main()
