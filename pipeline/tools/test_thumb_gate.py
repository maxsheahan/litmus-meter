"""Run: python3 -m unittest test_thumb_gate (from pipeline/tools)."""
import hashlib, json, os, tempfile, unittest
from thumb_gate import check_thumb


def make(d, layout, data=b"jpeg-bytes", stamp_data=None, punchline="quote"):
    p = os.path.join(d, "thumb.jpg"); open(p, "wb").write(data)
    if layout is not None:
        sha = hashlib.sha256(stamp_data if stamp_data is not None else data).hexdigest()
        json.dump({"layout": layout, "sha256": sha, **({"punchline": "quote"} if punchline else {})}, open(p + ".stamp.json", "w"))
    return p


class T(unittest.TestCase):
    def test_current_layout_passes(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(check_thumb(make(d, "deepdive")), [])

    def test_headlines_layout_passes(self):  # ONE G20. THIRTEEN HEADLINES. (Max 2026-12-16)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(check_thumb(make(d, "headlines")), [])

    def test_retired_stack_refused(self):  # the 12-13 Pirro rebuild
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(any("retired" in e for e in check_thumb(make(d, "stack"))))

    def test_no_stamp_refused(self):  # an old run's thumb.jpg copied in
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(check_thumb(make(d, None)))

    def test_stamp_without_punchline_proof_refused(self):  # Max 2026-12-18: a card drawn before the punchline gate
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(any("punchline" in e for e in check_thumb(make(d, "deepdive", punchline=None))))

    def test_changed_bytes_refused(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(any("sha256" in e for e in check_thumb(make(d, "deepdive", stamp_data=b"other"))))
