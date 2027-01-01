"""The delivery gate, the duplicate refusal and the series-layout gate (Max 2026-12-17). Run: python3 -m pytest test_videos_page.py"""
import json, os, tempfile, unittest
import videos_page as vp
from upload_youtube import package_problems

SPEC = {"template": "template-dash2.html", "schema": "litmus.dash-spec/1", "analysis_method": "m1", "modes": [{"mode": "guest"}, {"mode": "interviewer"}]}
GOOD_PKG = {"title": "Axios question: one ask", "description": "https://litmusreport.com/\nx", "tags": ["news"], "rubric": "headlines"}


def fake_fp(seed, look="unknown", hot=None):
    """A synthetic cover fingerprint that differs from every other seed's in shapes and colours."""
    import hashlib
    h = hashlib.sha256(seed.encode()).hexdigest() * 2
    hist = [0.0] * 64; hist[hot if hot is not None else int(h[:6], 16) % 64] = 1.0
    return {"dhash": h[:64], "hist": hist, "look": look}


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
             "files": {"video": v, "cover": c}, "caption_text": "cap " + id, "layout": vp.layout_fingerprint(spec, flags), "mirror": "/x",
             "cover_fp": fake_fp(id), "cover_sha": vp.sha256(c)}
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

    def test_third_version_follows_the_chain_of_replaced_videos(self):
        e = self.entry("v1", key="cbs"); vp.stage(self.led, e); vp.record_upload(self.led, e["sha256"], "VERSIONONE1")
        e = self.entry("v2", key="cbs", supersedes="VERSIONONE1"); self.assertEqual(vp.stage(self.led, e), [])
        vp.record_upload(self.led, e["sha256"], "VERSIONTWO2")
        self.assertEqual(vp.duplicate_problems("cbs", "other", self.led, supersedes="VERSIONTWO2"), [])
        self.assertTrue(vp.duplicate_problems("cbs", "other", self.led, supersedes="VERSIONONE1"))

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

    def test_the_shared_folders_own_metadata_is_not_another_cover(self):
        """12-31: the project folder writes a metadata block into every image saved there, and the page read as NOT DELIVERED."""
        seg = lambda m, body: bytes([0xFF, m]) + (len(body) + 2).to_bytes(2, "big") + body
        jpeg = lambda extra, pixels: b"\xff\xd8" + seg(0xE0, b"JFIF") + extra + seg(0xDB, b"q" * 64) + seg(0xDA, b"h") + pixels
        e = self.entry("a"); cover = e["files"]["cover"]
        open(cover, "wb").write(jpeg(b"", b"picture")); e["cover_sha"] = vp.sha256(cover)
        vp.stage(self.led, e); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        page = os.path.join(out, "a-cover.jpg")
        open(page, "wb").write(jpeg(seg(0xEB, b"JP" * 50), b"picture"))
        self.assertEqual(vp.verify(self.led, "2026-12-17", out), [])
        open(page, "wb").write(jpeg(b"", b"another"))
        self.assertTrue(any("not the cover that passed" in b for b in vp.verify(self.led, "2026-12-17", out)))

    def test_two_writers_at_once_keep_both_entries(self):
        """12-31: two `stage` commands at once lost one cut's entry."""
        import subprocess, sys
        code = ("import sys,time,videos_page as v\n"
                "with v.locked():\n led=v.load(); time.sleep(0.4); led['entries'].append({'id':sys.argv[1]}); v.save(led)")
        ps = [subprocess.Popen([sys.executable, "-c", code, i], cwd=os.path.dirname(os.path.abspath(vp.__file__))) for i in ("a", "b", "c")]
        self.assertEqual([p.wait() for p in ps], [0, 0, 0])
        self.assertEqual(sorted(e["id"] for e in vp.load()["entries"]), ["a", "b", "c"])

    def test_every_command_that_writes_takes_the_lock(self):
        """The commands themselves, not only the helper."""
        import contextlib
        vp.save({"version": 1, "entries": [dict(self.entry("a"), status="staged")]})
        taken = []
        real, vp.locked = vp.locked, lambda *a: taken.append(1) or contextlib.nullcontext()
        try: vp.main(["shown", "--id", "a"]); vp.main(["record", "--id", "a", "--youtube-id", "yt"]); vp.main(["unseen"])
        finally: vp.locked = real
        self.assertEqual(len(taken), 2)

    def test_a_plain_download_link_is_not_delivered(self):
        """12-24: the built page's links did nothing inside the artifact and it showed Max the word 'staged'."""
        vp.stage(self.led, self.entry("a")); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        idx = os.path.join(out, "index.html"); page = open(idx).read()
        self.assertNotIn("staged", page)
        self.assertIn("claude.use('downloads')", page)
        self.assertIn('data-f="a-video.mp4"', page); self.assertIn('data-f="a-cover.jpg"', page)
        open(idx, "w").write(page.replace('data-f="a-video.mp4"', 'href="a-video.mp4" download'))
        self.assertTrue(any("no working download button for the video" in b for b in vp.verify(self.led, "2026-12-17", out)))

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


class Mirror(Base):
    def runfolder(self):
        r = os.path.join(self.d, "run"); os.makedirs(os.path.join(r, "score-cache")); 
        open(os.path.join(r, "analysis.json"), "w").write("{}"); open(os.path.join(r, "score-cache", "dial-1.json"), "w").write("{}")
        open(os.path.join(r, "big.mp4"), "wb").write(b"v"); return r

    def test_unmirrored_run_folder_is_refused(self):
        r, root = self.runfolder(), os.path.join(self.d, "shared")
        bad = vp.mirror_problems(r, "2026-12-17", "bessent", root)
        self.assertTrue(any("analysis.json missing" in b for b in bad))

    def test_mirrored_run_folder_passes_and_a_changed_file_fails(self):
        r, root = self.runfolder(), os.path.join(self.d, "shared")
        vp.mirror_run(r, "2026-12-17", "bessent", root)
        self.assertEqual(vp.mirror_problems(r, "2026-12-17", "bessent", root), [])
        self.assertTrue(os.path.isfile(os.path.join(root, "2026-12-17", "bessent", "score-cache", "dial-1.json")))
        self.assertFalse(os.path.exists(os.path.join(root, "2026-12-17", "bessent", "big.mp4")))
        open(os.path.join(r, "analysis.json"), "w").write('{"new": 1}')
        self.assertTrue(any("differs" in b for b in vp.mirror_problems(r, "2026-12-17", "bessent", root)))

    def test_no_shared_folder_or_no_run_dir_is_refused(self):
        self.assertTrue(vp.mirror_problems(self.runfolder(), "d", "i", None))
        self.assertTrue(vp.mirror_problems(None, "d", "i", "/x"))

    def test_stage_and_delivery_need_the_mirror_record(self):
        e = self.entry("a"); e.pop("mirror")
        self.assertTrue(any("not mirrored" in b for b in vp.stage(self.led, e)))
        vp.stage(self.led, self.entry("b")); out = os.path.join(self.d, "out"); vp.build(self.led, "2026-12-17", out)
        self.assertEqual(vp.verify(self.led, "2026-12-17", out), [])
        for en in self.led["entries"]:
            en["mirror"] = None
        self.assertTrue(any("not mirrored" in b for b in vp.verify(self.led, "2026-12-17", out)))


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
