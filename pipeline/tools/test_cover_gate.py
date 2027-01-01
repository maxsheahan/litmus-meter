"""The TikTok cover variety gate (Max 2026-12-17: "different looking thumbnails for every video"). Run: python3 -m pytest test_cover_gate.py"""
import json, os, tempfile, unittest
from PIL import Image, ImageDraw
import cover_gate as cg
import videos_page as vp
from test_videos_page import Base


def card(path, bg, fg, shape="top", look=None, day_dir=None):
    """A synthetic 1080x1920 cover: a background colour, a bright block, and a text-like bar placed by `shape`."""
    im = Image.new("RGB", (1080, 1920), bg); d = ImageDraw.Draw(im)
    boxes = {"top": [(60, 300, 1020, 1000), (60, 1100, 700, 1250)], "bottom": [(60, 900, 1020, 1600), (60, 320, 700, 470)],
             "left": [(60, 300, 480, 1600), (560, 400, 1020, 700)], "bars": [(60, 400, 1020, 500), (60, 700, 1020, 800), (60, 1000, 1020, 1100)]}[shape]
    for b in boxes:
        d.rectangle(b, fill=fg)
    im.save(path, quality=95)
    if look:
        json.dump({"look": look}, open(os.path.join(os.path.dirname(path), "thumb.jpg.stamp.json"), "w"))
    return path


class Fingerprint(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def fp(self, name, *a, **k):
        sub = os.path.join(self.d, name); os.makedirs(sub)
        return cg.fingerprint(card(os.path.join(sub, "thumb-tiktok.jpg"), *a, **k))

    def test_same_card_twice_is_the_same_picture(self):
        a, b = self.fp("a", "#141518", "#F07A28"), self.fp("b", "#141518", "#F07A28")
        self.assertEqual(cg.distance(a, b), 0)
        self.assertTrue(any("same picture" in w for w in cg.similar(a, b)))

    def test_a_recoloured_card_with_the_same_shapes_passes(self):
        a, b = self.fp("a", "#141518", "#F07A28"), self.fp("b", "#CF4C16", "#FFFFFF")
        self.assertEqual(cg.similar(b, a), [])

    def test_same_template_same_palette_is_refused_even_with_a_new_layout_of_blocks(self):
        a = self.fp("a", "#141518", "#F07A28", "top", "deepdive|ink|plain")
        b = self.fp("b", "#141518", "#F07A28", "bottom", "deepdive|ink|plain")
        self.assertTrue(any("same look" in w for w in cg.similar(a, b)), cg.similar(a, b))

    def test_a_new_theme_passes(self):
        a = self.fp("a", "#141518", "#F07A28", "top", "deepdive|ink|plain")
        b = self.fp("b", "#CF4C16", "#FFFFFF", "top", "deepdive|orange|plain")
        self.assertEqual(cg.similar(b, a), [])

    def test_same_look_with_different_palette_passes(self):
        a = self.fp("a", "#141518", "#F07A28", "top", "headlines|ink|plain")
        b = self.fp("b", "#EFE6D4", "#141518", "left", "headlines|ink|plain")
        self.assertEqual(cg.similar(b, a), [])

    def test_unknown_look_never_counts_as_the_same_look(self):
        a = self.fp("a", "#141518", "#F07A28", "top"); b = self.fp("b", "#141518", "#F07A28", "left")
        self.assertFalse(any("same look" in w for w in cg.similar(a, b)))

    def test_old_stamp_without_a_theme_reads_as_the_dark_card(self):
        sub = os.path.join(self.d, "s"); os.makedirs(sub)
        p = card(os.path.join(sub, "thumb-tiktok.jpg"), "#141518", "#F07A28")
        json.dump({"layout": "deepdive"}, open(os.path.join(sub, "thumb.jpg.stamp.json"), "w"))
        self.assertEqual(cg.read_look(p), "deepdive|ink|plain")

    def test_thresholds_are_the_documented_ones(self):
        self.assertEqual((cg.WINDOW_DAYS, cg.HASH_SAME, cg.HASH_NEAR, cg.OVERLAP_SHAPE, cg.OVERLAP_LOOK, cg.OVERLAP_NEAR), (14, 80, 110, 0.70, 0.75, 0.90))


class Window(unittest.TestCase):
    FP = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "a|b|c"}

    def test_a_cover_from_fifteen_days_ago_is_not_compared(self):
        self.assertEqual(cg.problems(self.FP, [dict(self.FP, id="old", day="2026-12-02")], "2026-12-17"), [])

    def test_a_cover_from_fourteen_days_ago_is_compared(self):
        self.assertTrue(cg.problems(self.FP, [dict(self.FP, id="old", day="2026-12-03")], "2026-12-17"))

    def test_a_cover_never_collides_with_itself(self):
        self.assertEqual(cg.problems(self.FP, [dict(self.FP, id="me", day="2026-12-17")], "2026-12-17", own_id="me"), [])

    def test_free_looks_drop_the_used_ones(self):
        prior = [dict(self.FP, id="x", day="2026-12-17", look="deepdive|ink|plain")]
        free = cg.free_looks("deepdive", prior, "2026-12-17")
        self.assertNotIn("deepdive|ink|plain", free); self.assertIn("deepdive|orange|flip", free)


class Stage(Base):
    def setUp(self):
        super().setUp()

    def put(self, id, fp, **kw):
        e = self.entry(id, **kw); e["cover_fp"] = fp; return e

    def test_a_second_cover_that_looks_like_the_first_is_refused_at_stage(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "deepdive|ink|plain"}
        self.assertEqual(vp.stage(self.led, self.put("cantor", fp)), [])
        bad = vp.stage(self.led, self.put("bessent", dict(fp, dhash="0" * 63 + "f")))
        self.assertTrue(any("cover too close to cantor" in b for b in bad), bad)

    def test_a_cover_with_a_new_look_stages(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "deepdive|ink|plain"}
        vp.stage(self.led, self.put("cantor", fp))
        other = {"dhash": "f" * 32 + "0" * 32, "hist": [0.0] * 63 + [1.0], "look": "deepdive|orange|flip"}
        self.assertEqual(vp.stage(self.led, self.put("bessent", other)), [])

    def test_a_cover_posted_outside_the_ledger_counts(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "deepdive|ink|plain"}
        self.led["covers"] = [dict(fp, id="axios-v4", day="2026-12-17")]
        self.assertTrue(vp.stage(self.led, self.put("bessent", fp)))

    def test_a_cut_without_a_fingerprint_is_refused(self):
        e = self.entry("a"); e.pop("cover_fp")
        self.assertTrue(any("not fingerprinted" in b for b in vp.stage(self.led, e)))

    def test_restaging_a_cut_with_a_new_cover_does_not_collide_with_its_old_one(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "deepdive|ink|plain"}
        vp.stage(self.led, self.put("bessent", fp))
        other = {"dhash": "f" * 32 + "0" * 32, "hist": [0.0] * 63 + [1.0], "look": "deepdive|orange|flip"}
        self.assertEqual(vp.stage(self.led, self.put("bessent", other)), [])

    def test_verify_fails_when_two_covers_on_the_page_match(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "deepdive|ink|plain"}
        a, b = self.put("a", fp), self.put("b", fp)
        self.led["entries"] = [dict(a, status="staged", ready_at="2026-12-17T10:00:00+00:00"), dict(b, status="staged", ready_at="2026-12-17T11:00:00+00:00")]
        out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        bad = vp.verify(self.led, "2026-12-17", out)
        self.assertTrue(any(x.startswith("b: cover too close to a") for x in bad), bad)
        self.assertFalse(any(x.startswith("a: cover too close") for x in bad), bad)

    def test_verify_fails_when_the_page_cover_is_not_the_checked_one(self):
        fp = {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": "x"}
        a = self.put("a", fp); vp.stage(self.led, a); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        open(os.path.join(out, "a-cover.jpg"), "wb").write(b"swapped")
        self.assertTrue(any("not the cover that passed" in x for x in vp.verify(self.led, "2026-12-17", out)))

    def test_check_says_what_staging_will_say(self):
        """12-31: `check --stamp` said ok for two covers that staging then refused, because staging reads the stamp beside the cover."""
        fp = lambda look: {"dhash": "0" * 64, "hist": [1.0] + [0.0] * 63, "look": look}
        seen = []
        cg_fp, cg.fingerprint = cg.fingerprint, lambda path, stamp=None: seen.append(stamp) or dict(fp("quote|ink|plain" if stamp else "headlines|teal|plain"), dhash="f" * 64)
        reg = os.path.join(self.d, "reg.json"); json.dump({"covers": [dict(fp("headlines|teal|plain"), id="old", day="2026-12-30")]}, open(reg, "w"))
        try: code = cg.main(["check", "--cover", "c.jpg", "--day", "2026-12-31", "--registry", reg, "--stamp", "c.jpg.stamp.json"])
        finally: cg.fingerprint = cg_fp
        self.assertEqual((code, seen), (1, ["c.jpg.stamp.json", None]))


if __name__ == "__main__":
    unittest.main()
