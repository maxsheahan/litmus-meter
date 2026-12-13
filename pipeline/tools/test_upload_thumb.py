"""Thumbnail re-set after processing (Max 2026-12-13). Run: python3 -m unittest test_upload_thumb (from pipeline/tools)."""
import unittest
from upload_youtube import wait_processed


class T(unittest.TestCase):
    def test_waits_until_succeeded(self):
        seq = iter(["processing", "processing", "succeeded"]); slept = []
        self.assertEqual(wait_processed(lambda: next(seq), sleep=slept.append), "succeeded")
        self.assertEqual(len(slept), 2)

    def test_gives_up_at_timeout(self):
        slept = []
        self.assertEqual(wait_processed(lambda: "processing", timeout=60, every=20, sleep=slept.append), "processing")
        self.assertEqual(len(slept), 3)

    def test_stops_on_failure(self):
        self.assertEqual(wait_processed(lambda: "failed", sleep=lambda s: None), "failed")
