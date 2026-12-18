"""The spec is checked before the render, and the render and its side jobs overlap (Max 2026-12-17)."""
import json, os, sys, tempfile, time, unittest
import render_run as rr

GOOD = {"pages": [{"role": "interviewer", "words": [{"w": "Did"}, {"w": "he"}, {"w": "answer?"}]},
                  {"role": "guest", "words": [{"w": "No."}]}]}
BAD = {"pages": [{"role": "interviewer", "words": [{"w": "Did"}, {"w": "he"}, {"w": "answer"}]}]}


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def spec(self, data):
        p = os.path.join(self.d, "spec.json"); json.dump(data, open(p, "w")); return p

    def touch_cmd(self, name):
        return [sys.executable, "-c", f"open({os.path.join(self.d, name)!r}, 'w').write('x')"]

    def test_unpunctuated_spec_is_refused_and_nothing_renders(self):
        self.assertTrue(rr.pre_problems(self.spec(BAD)))
        rc = rr.main(["--spec", self.spec(BAD), "--out", os.path.join(self.d, "b.mp4"), "--"] + self.touch_cmd("rendered"))
        self.assertEqual(rc, 1); self.assertFalse(os.path.exists(os.path.join(self.d, "rendered")))

    def test_good_spec_renders(self):
        rc = rr.main(["--spec", self.spec(GOOD), "--out", os.path.join(self.d, "b.mp4"), "--"] + self.touch_cmd("rendered"))
        self.assertEqual(rc, 0); self.assertTrue(os.path.exists(os.path.join(self.d, "rendered")))

    def test_jobs_run_at_the_same_time(self):
        sleep = f"{sys.executable} -c 'import time; time.sleep(0.6)'"
        t = time.time(); res = rr.run_jobs({"cover": sleep, "mix": sleep, "caption": sleep})
        self.assertLess(time.time() - t, 1.5)  # three 0.6 s jobs one after another would take 1.8 s
        self.assertTrue(all(rc == 0 for n, (rc, _) in res.items() if n != "_wall"))

    def test_a_failed_side_job_fails_the_run(self):
        rc = rr.main(["--spec", self.spec(GOOD), "--job", "cover=exit 3", "--out", os.path.join(self.d, "b.mp4"), "--"] + self.touch_cmd("r2"))
        self.assertEqual(rc, 1)

    def test_fresh_render_is_skipped(self):
        out, tpl = os.path.join(self.d, "b.mp4"), os.path.join(self.d, "t.html"); open(tpl, "w").write("t")
        args = ["--spec", self.spec(GOOD), "--template", tpl, "--out", out, "--"]
        self.assertEqual(rr.main(args + [sys.executable, "-c", f"open({out!r}, 'w').write('video')"]), 0)
        self.assertEqual(rr.main(args + self.touch_cmd("second")), 0)
        self.assertFalse(os.path.exists(os.path.join(self.d, "second")))


if __name__ == "__main__":
    unittest.main()
