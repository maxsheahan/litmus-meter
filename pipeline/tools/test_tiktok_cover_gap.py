"""The "What TikTok left out" cover must show the left-out fact (Max, 2026-12-23)."""
import copy, json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiktok_cover as tc

COVER = {"layout": "quote", "photo": "p.jpg", "face": {"cx": 341, "top": 160, "chin": 528}, "name": "Donald Trump",
         "role": "On Trump Accounts", "quote": "It'll be worth hundreds of thousands of dollars",
         "said": "It'll be worth hundreds of thousands of dollars when you get older, and you'll be very thankful.",
         "tag": "What TikTok left out",
         "missing": {"lead": "White House math:", "fact": "$5,800 by 18", "note": "if your family adds nothing"}}


class GapCover(unittest.TestCase):
    def render(self, d):
        from PIL import Image
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        Image.new("RGB", (720, 1280), (90, 110, 130)).save(os.path.join(t.name, "p.jpg"))
        cfg, out = os.path.join(t.name, "c.json"), os.path.join(t.name, "c.jpg")
        with open(cfg, "w") as f:
            json.dump(d, f)
        self.assertEqual(tc.render(cfg, out), [])
        return out

    def test_tag_without_the_fact_is_refused(self):
        d = copy.deepcopy(COVER)
        del d["missing"]
        self.assertTrue(any("left out" in x for x in tc.errors_in(d)))
        d["missing"] = {"lead": "White House math:", "fact": "", "note": "x"}
        self.assertTrue(any("missing needs" in x for x in tc.errors_in(d)))

    def test_tag_on_another_layout_is_refused(self):
        for lay in ("house", "split", "number"):
            self.assertTrue(any("left out" in x for x in tc.errors_in({**COVER, "layout": lay})), lay)

    def test_renders_on_spec_and_a_stamp_without_the_fact_fails(self):
        out = self.render(COVER)
        self.assertEqual(tc.check(out), [])
        with open(out + ".stamp.json") as f:
            st = json.load(f)
        self.assertIn("missing", st["boxes"])
        st["text"]["missing"] = None
        with open(out + ".stamp.json", "w") as f:
            json.dump(st, f)
        self.assertTrue(any("left out" in x for x in tc.check(out)))

    def test_grounds_take_turns_and_cream_is_out(self):
        self.assertTrue(any("never cream" in x for x in tc.errors_in({**COVER, "ground": "cream"})))
        out = self.render({**COVER, "ground": "teal"})
        self.assertEqual(tc.check(out), [])
        led = out + ".ledger.json"
        for i, g in enumerate(("teal", "ink", "orange")):
            tc.record(self.render({**COVER, "ground": g}), g, f"2026-12-{20 + i}", led)
        self.assertEqual(tc.gap_grounds(led), ["orange", "ink"])
        with open(out + ".stamp.json") as f:
            st = json.load(f)
        with open(out + ".stamp.json", "w") as f:
            json.dump({**st, "ground": "cream"}, f)
        self.assertTrue(any("cream background is out" in x for x in tc.check(out)))

    def test_plain_quote_cover_still_renders(self):
        out = self.render({k: v for k, v in COVER.items() if k not in ("missing", "tag")})
        self.assertEqual(tc.check(out), [])


if __name__ == "__main__":
    unittest.main()
