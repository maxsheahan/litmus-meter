"""The OLD VERSION cover on replaced uploads (Max 2026-12-23: the only Red Cross copy was deleted as an old one).
Run: python3 -m pytest pipeline/tools/test_mark_old.py"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mark_old, videos_page as vp  # noqa: E402

V1, V2, V3, OTHER = "VERSIONONE1", "VERSIONTWO2", "VERSIONTHR3", "REDCROSSVID"


def up(vid, supersedes=None, key="israel"):
    return {"id": "e-" + vid, "youtube_id": vid, "status": "uploaded", "key": key, "sha256": vid, "supersedes": supersedes}


def live(**kw):
    return {v: {"privacy": p, "title": t} for v, (p, t) in kw.items()}


class MarkOld(unittest.TestCase):
    def run_mark(self, entries, on_channel, new, state="set", only=None):
        self.led, self.set_on = {"entries": entries}, []
        def cover(vid): self.set_on.append(vid); return state
        return mark_old.mark_replaced(self.led, new, read=lambda ids: {i: on_channel[i] for i in ids if i in on_channel},
                                      set_cover=cover, only=only)

    def test_whole_chain_is_marked_and_nothing_else(self):
        ch = live(VERSIONONE1=("unlisted", "T"), VERSIONTWO2=("unlisted", "T"), VERSIONTHR3=("unlisted", "T"), REDCROSSVID=("unlisted", "R"))
        out = self.run_mark([up(V1), up(V2, V1), up(V3, V2), up(OTHER, key="red")], ch, V3)
        self.assertEqual(out, {V1: "marked", V2: "marked"})
        self.assertEqual(self.set_on, [V1, V2])
        self.assertEqual(mark_old.mark_replaced(self.led, V3, read=lambda i: self.fail("read again"), set_cover=None), {})

    def test_first_upload_marks_nothing(self):
        self.assertEqual(self.run_mark([up(V1)], {}, V1), {})

    def test_only_copy_is_never_marked(self):
        out = self.run_mark([up(V1), up(V2, V1)], live(VERSIONONE1=("unlisted", "T")), V2)
        self.assertIn("only copy", out[V1]); self.assertEqual(self.set_on, [])

    def test_wrong_id_in_supersedes_is_not_marked(self):
        ch = live(REDCROSSVID=("unlisted", "Red Cross"), VERSIONTWO2=("unlisted", "Israel"))
        out = self.run_mark([up(OTHER, key="red"), up(V2, OTHER)], ch, V2)
        self.assertTrue(out[OTHER].startswith("NOT MARKED")); self.assertEqual(self.set_on, [])
        self.assertEqual(self.run_mark([up(OTHER, key="red"), up(V2)], ch, V2, only=OTHER), {OTHER: "marked"})

    def test_public_copy_waits_then_the_next_upload_marks_it(self):
        ents = [up(V1), up(V2, V1)]
        out = self.run_mark(ents, live(VERSIONONE1=("public", "T"), VERSIONTWO2=("unlisted", "T")), V2)
        self.assertEqual(out, {V1: "waiting: still public"}); self.assertEqual(self.set_on, [])
        ch = live(VERSIONONE1=("unlisted", "T"), VERSIONTWO2=("public", "T"), REDCROSSVID=("unlisted", "R"))
        self.assertEqual(self.run_mark(self.led["entries"] + [up(OTHER, key="red")], ch, OTHER), {V1: "marked"})

    def test_deleted_copy_and_refused_cover(self):
        ents = [up(V1), up(V2, V1), up(V3, V2)]
        ch = live(VERSIONTWO2=("private", "T"), VERSIONTHR3=("unlisted", "T"))
        out = self.run_mark(ents, ch, V3, state="failed HTTP 403")
        self.assertEqual(out[V1], "gone"); self.assertIn("403", out[V2])

    def test_staged_cut_keeps_the_package_supersedes(self):
        led = {"entries": [dict(up(V2), status="staged", youtube_id=None)]}
        self.assertEqual(vp.record_upload(led, V2, V2, supersedes=V1)["supersedes"], V1)

    def test_a_failure_never_stops_the_upload(self):
        import contextlib, io, tempfile, unittest.mock as m, upload_youtube
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stderr(io.StringIO()) as err:
            path = os.path.join(d, "videos.json"); vp.save({"entries": [up(V1), up(V2, V1)]}, path)
            with m.patch.dict(os.environ, {"LITMUS_VIDEOS_LEDGER": path, "YT_CLIENT_ID": "", "YT_REFRESH_TOKEN": ""}):
                out = upload_youtube.mark_old_copies(V2)
        self.assertIn("NOT MARKED", out["error"]); self.assertIn("ALERT", err.getvalue())

    def test_card_fits_youtube(self):
        self.assertLess(os.path.getsize(mark_old.CARD), 2 * 1024 * 1024)


if __name__ == "__main__":
    unittest.main()
