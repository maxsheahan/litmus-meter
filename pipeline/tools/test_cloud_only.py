#!/usr/bin/env python3
"""Tests for the cloud-only path (Max, 2026-12-10). Run: python3 pipeline/tools/test_cloud_only.py"""
import importlib.util, json, os, subprocess, sys, tempfile, threading, time, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import source_check  # noqa: E402
import crosspost_x  # noqa: E402
import crosspost_due  # noqa: E402
import crosspost_record  # noqa: E402
import find_runs  # noqa: E402

spec = importlib.util.spec_from_file_location("claude_queue", os.path.join(HERE, "claude-queue.py"))
claude_queue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(claude_queue)

CAPTION = "Warsh on the email: \"I won't comment.\"\n6 of 6 claims played it down. Language 1.5 of 5.\nhttps://litmusreport.com/\n"


class SourceCheck(unittest.TestCase):
    def test_publisher_players_pass(self):
        for url in ("https://www.senate.gov/isvp/?comm=judiciary&type=arch&filename=x", "https://www.federalreserve.gov/x.htm",
                    "https://www.nbcnews.com/meet-the-press/video/x", "https://www.cbsnews.com/video/x/"):
            self.assertEqual(source_check.check({"source_url": url})[1], [], url)

    def test_youtube_and_cspan_refused(self):
        for url in ("https://www.youtube.com/watch?v=abc", "https://youtu.be/abc", "https://m.youtube.com/shorts/abc",
                    "https://www.c-span.org/program/x", "https://www.state.gov/x", "https://archive.org/details/x"):
            self.assertEqual(len(source_check.check({"source_url": url})[1]), 1, url)

    def test_lookalike_host_not_refused(self):
        self.assertEqual(source_check.check({"source_url": "https://notyoutube.com/x"})[1], [])

    def test_compilation_segments_each_checked(self):
        pitch = {"segments": [{"source_url": "https://www.senate.gov/isvp/?x"}, {"source_url": "https://youtu.be/q"}]}
        srcs, problems = source_check.check(pitch)
        self.assertEqual(len(srcs), 2)
        self.assertEqual(len(problems), 1)

    def test_no_source_fails(self):
        self.assertEqual(len(source_check.check({"speaker": "x"})[1]), 1)

    def test_issue_body_with_fenced_json(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write("pitch text\n\n```json\n{\"source_url\": \"https://www.youtube.com/watch?v=z\"}\n```\n")
        r = subprocess.run([sys.executable, os.path.join(HERE, "source_check.py"), f.name], capture_output=True, text=True)
        os.unlink(f.name)
        self.assertEqual(r.returncode, 1)
        self.assertFalse(json.loads(r.stdout)["ok"])


class ClaudeQueue(unittest.TestCase):
    def test_round_trip_through_the_queue(self):
        with tempfile.TemporaryDirectory() as q:
            schema = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}
            p = subprocess.Popen([sys.executable, os.path.join(HERE, "claude-queue.py"), "-p", "--model", "opus",
                                  "--system-prompt", "SYS", "--json-schema", json.dumps(schema)],
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                                 env={**os.environ, "LITMUS_QUEUE": q, "LITMUS_QUEUE_TIMEOUT": "30"})
            p.stdin.write("USER MESSAGE")
            p.stdin.close()
            pend = os.path.join(q, "pending")
            for _ in range(100):
                files = [f for f in os.listdir(pend) if f.endswith(".json")] if os.path.isdir(pend) else []
                if files:
                    break
                time.sleep(0.1)
            self.assertEqual(len(files), 1)
            req = json.load(open(os.path.join(pend, files[0])))
            self.assertEqual((req["model"], req["system"], req["user"], req["schema"]), ("opus", "SYS", "USER MESSAGE", schema))
            with open(os.path.join(q, "done", files[0]), "w") as f:
                json.dump({"ok": True}, f)
            out = json.loads(p.stdout.read())
            self.assertEqual(p.wait(timeout=30), 0)
            self.assertEqual(out["structured_output"], {"ok": True})
            self.assertIn("queue", list(out["modelUsage"])[0])

    def test_timeout_fails_loudly(self):
        with tempfile.TemporaryDirectory() as q:
            r = subprocess.run([sys.executable, os.path.join(HERE, "claude-queue.py"), "-p", "--json-schema", "{}"],
                               input="x", capture_output=True, text=True,
                               env={**os.environ, "LITMUS_QUEUE": q, "LITMUS_QUEUE_TIMEOUT": "0.5"})
            self.assertEqual(r.returncode, 1)
            self.assertIn("no answer", r.stderr)


class XOAuth(unittest.TestCase):
    def test_result_is_read_from_the_job_log(self):
        import x_dispatch as d
        log = "2026-12-30T13:26:01Z   echo X_RESULT {json}\n2026-12-30T13:26:09Z X_RESULT {\"status\": \"posted\", \"url\": \"https://x.com/litmusnewshq/status/1\"}\n"
        self.assertEqual(d.outcome(d.parse(log))[:2], (0, '{"platform": "x", "url": "https://x.com/litmusnewshq/status/1"}'))
        self.assertEqual(d.outcome({"status": "not set up", "missing": ["X_CLIENT_ID"]})[0], 3)
        self.assertEqual(d.outcome({"status": "error", "error": "no"})[0], 1)
        self.assertEqual(d.outcome(d.parse("nothing"))[0], 1)

    def test_dry_run_without_keys_posts_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            v, c = os.path.join(d, "final.mp4"), os.path.join(d, "caption.txt")
            open(v, "wb").write(b"\0" * 1000)
            open(c, "w").write(CAPTION)
            env = {k: v for k, v in os.environ.items() if not k.startswith("X_")}
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_x.py"), v, c], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            out = json.loads(r.stdout)
            self.assertTrue(out["dry_run"])
            self.assertEqual(len(out["missing_env"]), 1)

    def test_refuses_bad_words(self):
        with tempfile.TemporaryDirectory() as d:
            v, c = os.path.join(d, "final.mp4"), os.path.join(d, "caption.txt")
            open(v, "wb").write(b"\0")
            open(c, "w").write("just a title\n")
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_x.py"), v, c, "--dry-run"], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)


class CrosspostPlan(unittest.TestCase):
    PENDING = [{"video_id": "AAAAAAAAAAA", "title": "t", "missing": ["facebook", "instagram", "x", "tiktok"]}]
    RUNS = {"AAAAAAAAAAA": {"branch": "claude/producer-a-20261210", "folder": "pipeline/runs/a-20261210"}}

    def test_no_facebook_key_posts_x_only_and_says_why(self):
        todo, skipped = crosspost_due.plan(self.PENDING, self.RUNS, {})
        self.assertEqual([t[1] for t in todo], ["x"])
        why = {s["platform"]: s["why"] for s in skipped}
        self.assertEqual(why["facebook"], "not set up (no credentials)")
        self.assertEqual(why["tiktok"], "by hand (no cloud route yet)")

    def test_facebook_ready_by_flag_or_token(self):
        self.assertEqual([t[1] for t in crosspost_due.plan(self.PENDING, self.RUNS, {"FB_CROSSPOST": "1"})[0]], ["facebook", "x"])
        self.assertEqual([t[1] for t in crosspost_due.plan(self.PENDING, self.RUNS, {"FB_PAGE_TOKEN": "x"})[0]], ["facebook", "x"])

    def test_unknown_run_is_skipped_not_posted(self):
        todo, skipped = crosspost_due.plan(self.PENDING, {}, {})
        self.assertEqual(todo, [])
        self.assertIn("no run folder", [s for s in skipped if s["platform"] == "x"][0]["why"])


class EveryVideo(unittest.TestCase):
    """Max 2026-12-13: "Cross post always": deep dives, countdowns and long form as well as daily Shorts, loudly."""

    def test_routes_by_kind_length_and_file(self):
        r = crosspost_record.routes
        self.assertEqual(r("short", 60, True), {"facebook": "reel", "x": "video"})
        self.assertEqual(r("short", 107, True), {"facebook": "video", "x": "video"})   # deep dive past the 90 s Reels cap
        self.assertEqual(r("short", 170, True), {"facebook": "video", "x": "link"})    # past Max's 2:20 X cap
        self.assertEqual(r("long", 600, False), {"facebook": "link", "x": "link"})     # long form not in git
        self.assertEqual(r("short", None, True)["x"], "link")                          # unknown length never risks X

    def test_branches_are_main_and_dated_claude_branches(self):
        ls = "\n".join(f"0 refs/heads/{b}" for b in ("main", "claude/producer-a-20261213", "claude/countdown-ring-20261213",
                                                      "claude/producer-old-20261201", "claude/project-thread-x", "feat/y-20261213"))
        self.assertEqual(find_runs.branches_for(["20261213"], ls),
                         ["main", "claude/countdown-ring-20261213", "claude/producer-a-20261213"])

    def test_record_wins_and_old_runs_still_found(self):
        files = ["pipeline/runs/dd/CROSSPOST.json", "pipeline/runs/dd/final-720.mp4",
                 "pipeline/runs/p/SHORT.txt", "pipeline/runs/p/final.mp4", "long/ring/CROSSPOST.json"]
        texts = {"pipeline/runs/dd/CROSSPOST.json": json.dumps({"video_id": "jHm231Sp1Dk", "video": "final-720.mp4", "kind": "short", "seconds": 106.7}),
                 "pipeline/runs/p/SHORT.txt": 'slot: paper\nLITMUS-SHORT 0caR31PBv7c unlisted 118 "t" about: x\n',
                 "long/ring/CROSSPOST.json": json.dumps({"video_id": "AAAAAAAAAAA", "video": "long.mp4", "kind": "long"})}
        runs = find_runs.runs_from_tree(files, texts.__getitem__)
        self.assertEqual(runs["jHm231Sp1Dk"]["video"], "final-720.mp4")
        self.assertEqual(runs["0caR31PBv7c"]["seconds"], 118)
        self.assertIsNone(runs["AAAAAAAAAAA"]["video"])  # named but not committed: link posts
        self.assertEqual(runs["AAAAAAAAAAA"]["kind"], "long")

    def test_missing_keys_and_lost_runs_are_alerts(self):
        pend = [{"video_id": "AAAAAAAAAAA", "missing": ["facebook", "x", "tiktok"]}, {"video_id": "BBBBBBBBBBB", "missing": ["x"]}]
        todo, skipped = crosspost_due.plan(pend, {"AAAAAAAAAAA": {"branch": "main", "folder": "f"}}, {"FB_CROSSPOST": "1"})
        lines = crosspost_due.alerts(skipped, [])
        self.assertEqual([t[:2] for t in todo], [("AAAAAAAAAAA", "facebook"), ("AAAAAAAAAAA", "x")])
        gone = crosspost_due.alerts([{"video_id": "BBBBBBBBBBB", "platform": "x", "why": "not set up (no credentials)"}], [])
        self.assertTrue(gone[0].startswith("ALERT: x keys missing") and "BBBBBBBBBBB" in gone[0], gone)
        self.assertFalse(any("tiktok" in l for l in lines))  # by hand is not an alert
        _, skipped = crosspost_due.plan(pend[1:], {}, {})
        self.assertIn("no run folder", crosspost_due.alerts(skipped, [])[0])

    def test_old_uploads_are_not_considered(self):
        import datetime as dt
        now = dt.datetime(2027, 1, 13, 17, tzinfo=dt.timezone.utc)
        pend = [{"video_id": "a", "published": "2027-01-13T16:36:00Z"}, {"video_id": "b", "published": "2027-01-04T01:00:00Z"}]
        self.assertEqual([p["video_id"] for p in crosspost_due.recent(pend, 2, now)], ["a"])

    def test_older_videos_stay_off_x_and_facebook(self):
        """Max 2026-12-30: "None, just new ones"."""
        import datetime as dt
        now = dt.datetime(2026, 12, 31, 6, tzinfo=dt.timezone.utc)
        pend = [{"video_id": "waltz", "published": "2026-12-30T13:26:00Z"}, {"video_id": "warship", "published": "2026-12-26T13:30:00Z"}]
        self.assertEqual([p["video_id"] for p in crosspost_due.recent(pend, 400, now)], ["waltz"])

    def test_commands_per_route(self):
        files = {"video": "/t/final-720.mp4", "caption": "/t/caption.txt"}
        info = {"branch": "main", "folder": "pipeline/runs/dd", "video": "final-720.mp4", "kind": "short"}
        route, cmd = crosspost_due.platform_cmd("facebook", "jHm231Sp1Dk", info, files, 106.7)
        self.assertEqual(route, "video")
        self.assertIn("https://raw.githubusercontent.com/maxsheahan/litmus-meter/main/pipeline/runs/dd/final-720.mp4", cmd)
        route, cmd = crosspost_due.platform_cmd("x", "jHm231Sp1Dk", {**info, "kind": "long"}, {"video": None, "caption": "/t/c"}, None)
        self.assertEqual((route, cmd[-1]), ("link", "--link"))
        self.assertTrue(cmd[1].endswith("x_dispatch.py"))

    def test_x_link_post_dry_run(self):
        with tempfile.TemporaryDirectory() as d:
            c = os.path.join(d, "caption.txt")
            open(c, "w").write(CAPTION)
            env = {k: v for k, v in os.environ.items() if not k.startswith("X_")}
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_x.py"), c, c, "--link", "https://youtu.be/AAAAAAAAAAA"],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(json.loads(r.stdout)["link"])
        self.assertEqual(crosspost_x.with_link(CAPTION, "L").splitlines()[-2:], ["L", "https://litmusreport.com/"])

    def test_record_is_written_and_missing_keys_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            json.dump({"social_text": CAPTION}, open(os.path.join(d, "package.json"), "w"))
            open(os.path.join(d, "upload.json"), "w").write('{"id": "jHm231Sp1Dk", "privacy": "unlisted"}\n')
            env = {k: v for k, v in os.environ.items() if not (k.startswith("X_") or k.startswith("FB_"))}
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_record.py"), d], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertIn("ALERT: cross-post keys missing", r.stderr)
            rec = json.load(open(os.path.join(d, "CROSSPOST.json")))
            self.assertEqual((rec["video_id"], rec["video"]), ("jHm231Sp1Dk", None))
            env.update({"FB_CROSSPOST": "1"})
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_record.py"), d], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_record_refuses_without_words(self):
        with tempfile.TemporaryDirectory() as d:
            json.dump({"social_text": "only a title"}, open(os.path.join(d, "package.json"), "w"))
            r = subprocess.run([sys.executable, os.path.join(HERE, "crosspost_record.py"), d, "--id", "jHm231Sp1Dk"],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertFalse(os.path.exists(os.path.join(d, "CROSSPOST.json")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
