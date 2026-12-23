"""The "What TikTok left out" cover must show the left-out fact (Max, 2026-12-23)."""
import copy, json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiktok_cover as tc

RUN = os.path.join(HERE, "..", "runs", "tiktok-gap-trumpaccounts-20261223")


class GapCover(unittest.TestCase):
    def setUp(self):
        self.d = json.load(open(os.path.join(RUN, "cover.json")))

    def test_tag_without_the_fact_is_refused(self):
        d = copy.deepcopy(self.d)
        del d["missing"]
        self.assertTrue(any("left out" in x for x in tc.errors_in(d)))

    def test_renders_on_spec_with_the_fact(self):
        with tempfile.TemporaryDirectory() as t:
            out = os.path.join(t, "c.jpg")
            self.assertEqual(tc.render(os.path.join(RUN, "cover.json"), out), [])
            self.assertEqual(tc.check(out), [])
            self.assertIn("missing", json.load(open(out + ".stamp.json"))["boxes"])

    def test_plain_quote_cover_still_renders(self):
        with tempfile.TemporaryDirectory() as t:
            d = {k: v for k, v in self.d.items() if k not in ("missing", "tag")}
            d["photo"] = os.path.join(RUN, d["photo"])
            cfg, out = os.path.join(t, "c.json"), os.path.join(t, "c.jpg")
            json.dump(d, open(cfg, "w"))
            self.assertEqual(tc.render(cfg, out), [])
            self.assertEqual(tc.check(out), [])


if __name__ == "__main__":
    unittest.main()
