"""The delivery gate, the duplicate refusal and the series-layout gate (Max 2026-12-17). Run: python3 -m pytest test_videos_page.py"""
import json, os, tempfile, unittest
import videos_page as vp
from upload_youtube import package_problems

SPEC = {"template": "template-dash2.html", "schema": "litmus.dash-spec/1", "analysis_method": "m1", "modes": [{"mode": "guest"}, {"mode": "interviewer"}]}
GOOD_PKG = {"title": "Axios question: one ask", "description": "https://litmusreport.com/\nx", "tags": ["news"], "rubric": "headlines"}


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.environ["LITMUS_VIDEOS_LEDGER"] = os.path.join(self.d, "videos.json")
        self.led = vp.load()

    def tearDown(self):
        os.environ.pop("LITMUS_VIDEOS_LEDGER", None)

    def files(self, name, body=b"v"):
        v, c = os.path.join(self.d, name + ".mp4"), os.path.join(self.d, name + ".jpg")
        open(v, "wb").write(body); open(c, "wb").write(b"c")
        return v, c

    def entry(self, id, flags="--stills", series="Hearing cuts", spec=SPEC, body=None, **kw):
        v, c = self.files(id, body or id.encode())
        e = {"id": id, "title": f"{id} title", "series": series, "key": id, "day": "2026-12-17", "sha256": vp.sha256(v),
             "files": {"video": v, "cover": c}, "caption_text": "cap " + id, "layout": vp.layout_fingerprint(spec, flags)}
        e.update(kw)
        return e


class Duplicate(Base):
    def test_posted_clip_cannot_be_rebuilt_and_posted_again(self):
        e = self.entry("cbs"); self.assertEqual(vp.stage(self.led, e), [])
        vp.record_upload(self.led, e["sha256"], "ABCDEFGHIJK")
        v, _ = self.files("cbs2", b"another render")
        bad = vp.duplicate_problems("cbs", vp.sha256(v), self.led)
        self.assertTrue(any("already up" in b for b in bad))

    def test_supersedes_names_the_replaced_video(self):
        e = self.entry("cbs"); vp.stage(self.led, e); vp.record_upload(self.led, e["sha256"], "ABCDEFGHIJK")
        self.assertEqual(vp.duplicate_problems("cbs", "other", self.led, supersedes="ABCDEFGHIJK"), [])

    def test_same_bytes_refused_even_under_a_new_title(self):
        e = self.entry("a"); vp.stage(self.led, e); vp.record_upload(self.led, e["sha256"], "ABCDEFGHIJK")
        self.assertTrue(vp.duplicate_problems("different", e["sha256"], self.led))


class Series(Base):
    def posted(self):
        e = self.entry("axios"); vp.stage(self.led, e); vp.record_upload(self.led, e["sha256"], "AXIOSAXIOS1")

    def test_cantor_with_a_different_layout_is_refused(self):
        self.posted()
        bad = vp.stage(self.led, self.entry("cantor", spec=dict(SPEC, template="template-dash3.html")))
        self.assertTrue(any("layout differs" in b and "axios" in b for b in bad), bad)

    def test_a_different_render_flag_is_a_difference(self):
        self.posted()
        self.assertTrue(vp.stage(self.led, self.entry("cantor", flags="--stills --no-stack")))

    def test_same_layout_passes(self):
        self.posted(); self.assertEqual(vp.stage(self.led, self.entry("cantor")), [])

    def test_max_approved_difference_passes(self):
        self.posted()
        e = self.entry("cantor", flags="--other", layout_approval="Max 12:30: use the wide one")
        self.assertEqual(vp.stage(self.led, e), [])

    def test_other_series_not_compared(self):
        self.posted(); self.assertEqual(vp.stage(self.led, self.entry("x", flags="--other", series="Other")), [])


class Delivery(Base):
    def test_stage_refuses_without_a_caption(self):
        self.assertTrue(any("caption missing" in b for b in vp.stage(self.led, self.entry("a", caption_text=""))))

    def test_stage_refuses_without_a_cover_file(self):
        e = self.entry("a"); os.remove(e["files"]["cover"])
        self.assertTrue(any("cover missing" in b for b in vp.stage(self.led, e)))

    def test_not_delivered_until_the_page_is_built(self):
        vp.stage(self.led, self.entry("a"))
        self.assertTrue(vp.verify(self.led, "2026-12-17", os.path.join(self.d, "out")))

    def test_delivered_when_page_has_player_download_cover_caption(self):
        vp.stage(self.led, self.entry("a")); out = os.path.join(self.d, "out")
        vp.build(self.led, "2026-12-17", out)
        self.assertEqual(vp.verify(self.led, "2026-12-17", out), [])
        page = open(os.path.join(out, "index.html")).read()
        for needle in ("<video controls", "Download video", "Download cover", "Copy caption", "cap a"):
            self.assertIn(needle, page)

    def test_a_cut_staged_after_the_build_is_not_delivered(self):
        vp.stage(self.led, self.entry("a")); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        vp.stage(self.led, self.entry("b"))
        self.assertTrue(any("b is not on the page" in b for b in vp.verify(self.led, "2026-12-17", out)))

    def test_a_deleted_video_file_fails_the_gate(self):
        vp.stage(self.led, self.entry("a")); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        os.remove(os.path.join(out, "a-video.mp4"))
        self.assertTrue(any("video file missing" in b for b in vp.verify(self.led, "2026-12-17", out)))


class Uploader(Base):
    def test_hand_approved_upload_must_be_staged(self):
        v, _ = self.files("h")
        bad = vp.upload_problems(GOOD_PKG, v, hold=True, led=self.led)
        self.assertTrue(any("not staged" in b for b in bad))

    def test_staged_hand_approved_upload_passes_and_scheduled_needs_no_stage(self):
        e = self.entry("h"); vp.stage(self.led, e)
        self.assertEqual(vp.upload_problems(GOOD_PKG, e["files"]["video"], hold=True, led=self.led), [])
        v, _ = self.files("sched", b"s")
        self.assertEqual(vp.upload_problems(GOOD_PKG, v, hold=False, led=self.led), [])

    def test_package_problems_runs_the_ledger_gate(self):
        e = self.entry("h"); vp.stage(self.led, e); vp.record_upload(self.led, e["sha256"], "ABCDEFGHIJK"); vp.save(self.led)
        self.assertTrue(any("already up" in b for b in package_problems(GOOD_PKG, video=e["files"]["video"], env={})))

    def test_record_upload_marks_uploaded(self):
        e = self.entry("h"); vp.stage(self.led, e); r = vp.record_upload(self.led, e["sha256"], "ABCDEFGHIJK")
        self.assertEqual((r["status"], r["youtube_id"]), ("uploaded", "ABCDEFGHIJK"))


class Ready(Base):
    def test_ready_and_unshown_for_over_ten_minutes_is_flagged(self):
        import datetime
        e = self.entry("lutnick"); vp.stage(self.led, e)
        later = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=61)
        self.assertEqual([i for i, _ in vp.unseen(self.led, 10, later)], ["lutnick"])
        self.assertEqual(vp.unseen(self.led, 10), [])

    def test_shown_clears_it(self):
        import datetime
        vp.stage(self.led, self.entry("lutnick")); vp.mark_shown(self.led, "lutnick")
        later = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=61)
        self.assertEqual(vp.unseen(self.led, 10, later), [])


if __name__ == "__main__":
    unittest.main()
