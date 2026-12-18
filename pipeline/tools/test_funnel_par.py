import json, os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import funnel_par as fp


class T(unittest.TestCase):
    def d(self): return tempfile.mkdtemp()

    def test_jobs_overlap_and_are_recorded(self):
        d = self.d(); t0 = time.time()
        rc = fp.main(["run", "analysis-meter", "--dir", d, "--job", "a=sleep 1", "--job", "b=sleep 1"])
        self.assertEqual(rc, 0); self.assertLess(time.time() - t0, 1.9)
        self.assertGreater(fp.overlap(fp.load(d)["groups"]["analysis-meter"]), 0.5)

    def test_serial_jobs_fail_verify(self):
        d = self.d(); fp.record(d, "body-side", "a", 100, 110, 0); fp.record(d, "body-side", "b", 110, 120, 0)
        self.assertTrue(any("one after another" in p for p in fp.problems(d, ("body-side",))))

    def test_missing_group_fails_unless_waived_with_reason(self):
        d = self.d(); self.assertTrue(fp.problems(d, ("audit-rubric",)))
        fp.main(["waive", "audit-rubric", "--dir", d, "--reason", "audit subagent unavailable"])
        self.assertEqual(fp.problems(d, ("audit-rubric",)), [])

    def test_failed_job_fails(self):
        d = self.d(); rc = fp.main(["run", "body-side", "--dir", d, "--job", "a=exit 3", "--job", "b=sleep 0.2"])
        self.assertEqual(rc, 1); self.assertTrue(any("failed" in p for p in fp.problems(d, ("body-side",))))

    def test_marked_agent_job_overlaps_script_job(self):
        d = self.d(); fp.record(d, "audit-rubric", "audit", 100, 160, 0); fp.record(d, "audit-rubric", "rubric", 105, 130, 0)
        self.assertEqual(fp.problems(d, ("audit-rubric",)), [])

    def test_single_job_group_refused(self):
        d = self.d(); self.assertEqual(fp.main(["run", "body-side", "--dir", d, "--job", "a=true"]), 2)


class Stage(unittest.TestCase):
    def test_dash2_run_without_timing_is_refused_and_waiver_passes(self):
        import videos_page as vp
        d = tempfile.mkdtemp(); open(os.path.join(d, "dash-spec.json"), "w").write("{}")
        self.assertTrue(vp.funnel_problems(d))
        self.assertEqual(vp.funnel_problems(d, "old run, built before the funnel was parallel"), [])
        self.assertEqual(vp.funnel_problems(d), [])

    def test_non_dash2_run_is_not_checked(self):
        import videos_page as vp
        self.assertEqual(vp.funnel_problems(tempfile.mkdtemp()), [])


if __name__ == "__main__":
    unittest.main()
