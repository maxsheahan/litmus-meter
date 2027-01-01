import json, os, sys, unittest, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lesson_check, lesson_ids, preflight, prompt_lint

REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
REG = json.load(open(os.path.join(HERE, 'registry.json')))


class RefusedJobs(unittest.TestCase):
    MSG = 'The job was not started because of a setting on the account.'

    def fake(self, conclusion, message, *more):
        def get(path):
            if 'annotations' in path:
                return [{'message': message}]
            if path.endswith('/jobs'):
                return {'jobs': [{'id': 7}]}
            return {'workflow_runs': [{'id': 1, 'conclusion': conclusion, 'created_at': '2026-01-01T00:00:00Z'}] + list(more)}
        return get

    NOW = 1767225600 + 3600  # an hour after that run

    def test_a_job_never_started_is_reported(self):
        self.assertIn('last refused', preflight.refused_jobs(self.fake('failure', self.MSG), self.NOW))

    def test_an_old_refusal_is_not_todays_news(self):
        """12-30: a refusal of 12-29 was printed as an ALERT after a day of good jobs."""
        good = {'id': 2, 'conclusion': 'success', 'created_at': '2026-01-01T00:30:00Z'}
        self.assertIsNone(preflight.refused_jobs(self.fake('failure', self.MSG, good), self.NOW))
        self.assertIsNone(preflight.refused_jobs(self.fake('failure', self.MSG), self.NOW + 24 * 3600))

    def test_ordinary_failure_and_success_are_quiet(self):
        self.assertIsNone(preflight.refused_jobs(self.fake('failure', 'Process completed with exit code 1.'), self.NOW))
        self.assertIsNone(preflight.refused_jobs(self.fake('success', self.MSG), self.NOW))
        self.assertIsNone(preflight.refused_jobs(lambda p: {'workflow_runs': []}))


class Registry(unittest.TestCase):
    def test_registry_valid_in_this_repo(self):
        # litmus-private paths cannot be checked in this repo's CI; litmus-meter paths must exist
        p, _ = lesson_check.check(REG, None, {'litmus-meter': REPO})
        self.assertEqual(p, [])

    def test_gate_row_without_gate_enforcer_fails(self):
        bad = {'strengths': {'gate': '', 'prose': ''}, 'lessons': [
            {'id': 'x', 'title': 't', 'strength': 'gate', 'enforcers': [{'repo': 'r', 'path': 'p', 'kind': 'prose'}]}]}
        p, _ = lesson_check.check(bad)
        self.assertTrue(any('no test/gate enforcer' in x for x in p))

    def test_lesson_with_no_row_fails(self):
        text = '### 2026-12-18 — A brand new ruling nobody wired [LITMUS] [x]\nbody\n'
        p, _ = lesson_check.check(REG, lesson_ids.parse(text))
        self.assertTrue(any(x.startswith('NO ENFORCER') for x in p))

    def test_missing_enforcer_path_fails(self):
        bad = {'strengths': {'prose': ''}, 'lessons': [
            {'id': 'x', 'title': 't', 'strength': 'prose', 'enforcers': [{'repo': 'litmus-meter', 'path': 'nope/nothing.md', 'kind': 'prose'}]}]}
        p, _ = lesson_check.check(bad, None, {'litmus-meter': REPO})
        self.assertTrue(any('enforcer missing' in x for x in p))

    def test_strict_fails_on_gap(self):
        gap = {'strengths': {'gap': ''}, 'lessons': [{'id': 'x', 'title': 't', 'strength': 'gap', 'enforcers': [], 'note': 'n'}]}
        self.assertEqual(lesson_check.check(gap)[0], [])
        self.assertTrue(lesson_check.check(gap, strict=True)[0])


class Prompts(unittest.TestCase):
    GOOD = 'Run python3 pipeline/lessons/preflight.py --task paper first.\nEnd with ALERT on failure.\n'

    def test_good(self):
        self.assertEqual(prompt_lint.lint(self.GOOD), [])

    def test_no_preflight(self):
        self.assertTrue(prompt_lint.lint('Do things.\nALERT x\n'))

    def test_retired_branch(self):
        t = self.GOOD + 'Build from litmus-live.\n'
        self.assertTrue(any('litmus-live' in x for x in prompt_lint.lint(t)))

    def test_retired_window_and_golive_time_fail(self):
        for bad in ('the no-deploy-near-:20 rule stands', 'the paper must be live by 06:15 PT',
                    "no Deep Dive video is made public without Max's OK", '"held unlisted for Max\'s OK" is the expected state'):
            self.assertTrue(prompt_lint.lint(self.GOOD + '\n' + bad), bad)

    def test_retired_mentioned_as_retired_ok(self):
        t = self.GOOD + '`litmus-live` is retired, never build from it.\n'
        self.assertEqual(prompt_lint.lint(t), [])

    def test_old_host(self):
        t = self.GOOD + 'Fetch https://litmustimes.com/ and check.\n'
        self.assertTrue(any('litmustimes' in x for x in prompt_lint.lint(t)))


    def test_retired_deepdive_handoff(self):
        self.assertTrue(prompt_lint.lint(self.GOOD + 'write Resources/litmus-deep-dive/x.json\n'))


class Preflight(unittest.TestCase):
    def test_offline_runs(self):
        r = subprocess.run([sys.executable, os.path.join(HERE, 'preflight.py'), '--task', 'paper', '--offline'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('PREFLIGHT', r.stdout)


class PreflightSoft(unittest.TestCase):
    def test_unreadable_vault_warns_and_exits_zero(self):
        env = dict(os.environ, PATH='/nonexistent')  # no gh on PATH: the vault read fails
        r = subprocess.run([sys.executable, os.path.join(HERE, 'preflight.py'), '--task', 'publish'],
                           capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('WARNING vault not readable', r.stdout)

    def test_strict_exits_three(self):
        env = dict(os.environ, PATH='/nonexistent')
        r = subprocess.run([sys.executable, os.path.join(HERE, 'preflight.py'), '--task', 'publish', '--strict'],
                           capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 3)


if __name__ == '__main__':
    unittest.main()
