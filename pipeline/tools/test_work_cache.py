"""Scores are redone only when what they read changed; renders only when what they drew changed (Max 2026-12-17)."""
import os, tempfile, unittest
import work_cache as wc

PLAN = [{"group": "cantor", "brief": "Lutnick on chips", "lines": [{"id": "L1", "text": "I never said that."}]}]


class Score(unittest.TestCase):
    def setUp(self):
        self.run = tempfile.mkdtemp()

    def store(self, plan=PLAN, fp="f1"):
        d = wc.score_dir(self.run, wc.score_key(plan, "opus", fp)); os.makedirs(d); open(os.path.join(d, "dial-1.json"), "w").write("{}")

    def test_unchanged_plan_refuses_a_rescore(self):
        self.store(); ok, msg = wc.guard(PLAN, self.run, fingerprint="f1")
        self.assertFalse(ok); self.assertIn("REFUSED", msg)

    def test_first_score_is_allowed(self):
        self.assertTrue(wc.guard(PLAN, self.run, fingerprint="f1")[0])

    def test_changed_line_text_needs_a_new_score(self):
        self.store(); other = [dict(PLAN[0], lines=[{"id": "L1", "text": "I did say that."}])]
        self.assertTrue(wc.guard(other, self.run, fingerprint="f1")[0])

    def test_changed_scorer_code_needs_a_new_score(self):
        self.store(); self.assertTrue(wc.guard(PLAN, self.run, fingerprint="f2")[0])

    def test_force_needs_a_reason_and_is_logged(self):
        self.store()
        self.assertFalse(wc.guard(PLAN, self.run, force="  ", fingerprint="f1")[0])
        self.assertTrue(wc.guard(PLAN, self.run, force="stored scores came from a bad run", fingerprint="f1")[0])
        self.assertIn("bad run", open(os.path.join(self.run, "rescore-reasons.log")).read())

    def test_template_or_render_flags_are_not_in_the_score_key(self):
        a = wc.score_key(PLAN, "opus", "f1"); b = wc.score_key([dict(PLAN[0])], "opus", "f1")
        self.assertEqual(a, b)

    def test_cli_round_trip(self):
        import json
        p = os.path.join(self.run, "plan.json"); json.dump(PLAN, open(p, "w")); f = os.path.join(self.run, "dial-1.json"); open(f, "w").write("{}")
        self.assertEqual(wc.main(["score-status", p, "--run", self.run]), 10)
        self.assertEqual(wc.main(["score-store", p, "--run", self.run, f]), 0)
        self.assertEqual(wc.main(["score-status", p, "--run", self.run]), 0)
        self.assertEqual(wc.main(["rescore-guard", p, "--run", self.run]), 1)
        self.assertEqual(wc.main(["score-restore", p, "--run", self.run, "--to", os.path.join(self.run, "back")]), 0)
        self.assertTrue(os.path.isfile(os.path.join(self.run, "back", "dial-1.json")))


class Render(unittest.TestCase):
    def test_render_reused_until_template_spec_or_flags_change(self):
        d = tempfile.mkdtemp(); out = os.path.join(d, "body.mp4"); open(out, "wb").write(b"v")
        k = wc.render_key(b"spec", b"tpl1", "--stills x")
        self.assertFalse(wc.render_fresh(out, k))
        open(wc.stamp_path(out), "w").write(k)
        self.assertTrue(wc.render_fresh(out, k))
        self.assertFalse(wc.render_fresh(out, wc.render_key(b"spec", b"tpl2", "--stills x")))
        self.assertFalse(wc.render_fresh(out, wc.render_key(b"spec2", b"tpl1", "--stills x")))
        self.assertFalse(wc.render_fresh(out, wc.render_key(b"spec", b"tpl1", "--other")))
        self.assertTrue(wc.render_fresh(out, wc.render_key(b"spec", b"tpl1", "--stills   x")))


if __name__ == "__main__":
    unittest.main()
