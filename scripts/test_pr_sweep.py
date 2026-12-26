"""Tests for pr_sweep.py pure logic (unittest; runs under pytest too)."""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pr_sweep as ps

NOW = dt.datetime(2026, 12, 17, 18, 0, tzinfo=dt.timezone.utc)
OLD = "2026-12-17T16:00:00Z"
NEW = "2026-12-17T17:58:00Z"


def pr(**kw):
    d = {"number": 7, "title": "Add thing", "draft": False, "labels": [], "mergeable_state": "clean", "created_at": OLD}
    d.update(kw)
    return d


def run(name="ci", status="completed", conclusion="success"):
    return {"name": name, "status": status, "conclusion": conclusion}


class Green(unittest.TestCase):
    def test_clean_with_success_run(self):
        self.assertTrue(ps.is_green(pr(), [run()], [], NOW, True))

    def test_neutral_and_skipped_ok(self):
        self.assertTrue(ps.is_green(pr(), [run(conclusion="neutral"), run("b", conclusion="skipped")], [], NOW, True))

    def test_red_run_blocks_and_is_named(self):
        b = ps.blockers(pr(mergeable_state="unstable"), [run(), run("lint", conclusion="failure")], [], NOW, True)
        self.assertIn("red: lint", b)

    def test_pending_run_blocks(self):
        self.assertFalse(ps.is_green(pr(), [run(status="in_progress", conclusion=None)], [], NOW, True))

    def test_own_job_ignored(self):
        self.assertTrue(ps.is_green(pr(), [run(), run("pr-sweep", "in_progress", None)], [], NOW, True))

    def test_ci_repo_with_no_runs_blocks(self):
        self.assertFalse(ps.is_green(pr(), [], [], NOW, True))

    def test_no_ci_repo_needs_age(self):
        self.assertFalse(ps.is_green(pr(created_at=NEW), [], [], NOW, False))
        self.assertTrue(ps.is_green(pr(), [], [], NOW, False))

    def test_no_ci_failed_status_blocks(self):
        self.assertFalse(ps.is_green(pr(), [], [{"state": "failure", "context": "x"}], NOW, False))

    def test_draft_dirty_behind(self):
        self.assertIn("draft", ps.blockers(pr(draft=True), [run()], [], NOW, True))
        self.assertIn("merge conflict", ps.blockers(pr(mergeable_state="dirty"), [run()], [], NOW, True))
        self.assertFalse(ps.is_green(pr(mergeable_state="behind"), [run()], [], NOW, True))
        self.assertFalse(ps.is_green(pr(mergeable_state="blocked"), [run()], [], NOW, True))

    def test_hold_title_and_label(self):
        self.assertFalse(ps.is_green(pr(title="WIP: thing"), [run()], [], NOW, True))
        self.assertFalse(ps.is_green(pr(title="[hold] thing"), [run()], [], NOW, True))
        self.assertFalse(ps.is_green(pr(labels=[{"name": "do-not-merge"}]), [run()], [], NOW, True))
        self.assertTrue(ps.is_green(pr(title="Withhold nothing"), [run()], [], NOW, True))


class Branches(unittest.TestCase):
    def test_ignores(self):
        self.assertTrue(ps.ignored_branch("crawl-data", NOW, NOW))
        self.assertTrue(ps.ignored_branch("gh-pages", NOW, NOW))
        self.assertTrue(ps.ignored_branch("claude/daily-build-2026-12-17-u1225", NOW, NOW))
        self.assertTrue(ps.ignored_branch("daily-build-2026-12-17", NOW, NOW))
        old = NOW - dt.timedelta(days=4)
        self.assertTrue(ps.ignored_branch("edition-live", old, NOW))
        self.assertFalse(ps.ignored_branch("edition-live", NOW - dt.timedelta(days=1), NOW))
        self.assertFalse(ps.ignored_branch("feature/x", old, NOW))

    def test_orphan(self):
        recent = NOW - dt.timedelta(days=2)
        f = lambda **k: ps.is_orphan_branch(**{**dict(name="f", default_branch="main", ahead_by=2, last_commit=recent, now=NOW, has_open_pr=False, has_merged_pr=False), **k})
        self.assertTrue(f())
        self.assertFalse(f(ahead_by=0))
        self.assertFalse(f(has_open_pr=True))
        self.assertFalse(f(has_merged_pr=True))
        self.assertFalse(f(last_commit=NOW - dt.timedelta(days=8)))
        self.assertFalse(f(name="main"))


class FakeGh:
    """One recent branch whose compare call fails with `err`."""
    repo, dry = "o/r", True

    def __init__(self, err):
        self.err = err

    def has_ci(self):
        return True

    def open_prs(self):
        return []

    def api(self, path, ok_fail=False, **k):
        assert ok_fail and "/compare/" in path
        return None, self.err

    def get_json(self, path, **k):
        if "/branches" in path:
            return [{"name": "claude/mac-ask", "commit": {"sha": "abc"}}]
        if "/commits/" in path:
            return {"commit": {"committer": {"date": NOW.isoformat()}}}
        return [] if "/pulls" in path else {"default_branch": "main"}


class UnrelatedBranch(unittest.TestCase):
    """12-24 and 12-25: claude/mac-ask shares no history with main, and the daily report died on it."""

    def test_report_survives_it(self):
        ps.run_report(FakeGh('{"message":"No common ancestor between main and claude/mac-ask."}'), NOW)

    def test_any_other_failure_is_still_loud(self):
        with self.assertRaises(RuntimeError):
            ps.run_report(FakeGh("HTTP 502"), NOW)


class Report(unittest.TestCase):
    def test_text(self):
        t = ps.build_report("o/r", NOW, [(pr(), ["red: lint"])], [("feat", 3, NOW)], [pr(number=9, title="Done")])
        self.assertTrue(t.startswith("**1 PR stuck, 1 branch without a PR**"))
        self.assertIn("[#7](https://github.com/o/r/pull/7)", t)
        self.assertIn("red: lint", t)
        self.assertIn("`feat`", t)
        self.assertIn("[#9]", t)
        self.assertIn("10:00am PT", t)

    def test_nothing(self):
        self.assertTrue(ps.build_report("o/r", NOW, [], [], []).startswith("**Nothing stuck**"))


if __name__ == "__main__":
    unittest.main()
