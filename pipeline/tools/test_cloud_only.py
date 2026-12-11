#!/usr/bin/env python3
"""Tests for the cloud-only path (Max, 2026-12-10). Run: python3 pipeline/tools/test_cloud_only.py"""
import importlib.util, json, os, subprocess, sys, tempfile, threading, time, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import source_check  # noqa: E402
import crosspost_x  # noqa: E402
import crosspost_due  # noqa: E402

spec = importlib.util.spec_from_file_location("claude_queue", os.path.join(HERE, "claude-queue.py"))
claude_queue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(claude_queue)

CAPTION = "Warsh on the email: \"I won't comment.\"\n6 of 6 claims played it down. Language 1.5 of 5.\nhttps://litmustimes.com/\n"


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
    def test_signature_matches_the_published_example(self):
        # The worked example from X's "Creating a signature" guide (statuses/update, 2011 credentials, now void).
        h = crosspost_x.oauth_header(
            "POST", "https://api.twitter.com/1.1/statuses/update.json",
            {"include_entities": "true", "status": "Hello Ladies + Gentlemen, a signed OAuth request!"},
            ("xvz1evFS4wEEPTGEFPHBog", "kAcSOqF21Fu85e7zjz7ZN2U4ZRhfV3WpwPAoE3Z7kBw",
             "370773112-GmHxMAgYyLbNEtIKZeRNFsMKPR9EyMZeS9weJAEb", "LswwdoUaIvS8ltyTt5jkRh4J50vUPVVHtR2YPi5kE"),
            nonce="kYjzVBB8Y0ZFabxSWbWovY3uYSQ2pTgmZeNu2VS4cg", timestamp=1318622958)
        self.assertIn('oauth_signature="hCtSmYh%2BiHYCEqBWrE7C7hYmtUk%3D"', h)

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
            self.assertEqual(len(out["missing_env"]), 4)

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
    X = {"X_API_KEY": "k", "X_API_SECRET": "s", "X_ACCESS_TOKEN": "t", "X_ACCESS_SECRET": "u"}

    def test_nothing_set_up_posts_nothing_and_says_why(self):
        todo, skipped = crosspost_due.plan(self.PENDING, self.RUNS, {})
        self.assertEqual(todo, [])
        why = {s["platform"]: s["why"] for s in skipped}
        self.assertEqual(why["x"], "not set up (no credentials)")
        self.assertEqual(why["tiktok"], "by hand (no cloud route yet)")

    def test_x_ready_posts_x_only(self):
        todo, _ = crosspost_due.plan(self.PENDING, self.RUNS, self.X)
        self.assertEqual([t[1] for t in todo], ["x"])

    def test_facebook_ready_by_flag_or_token(self):
        self.assertEqual([t[1] for t in crosspost_due.plan(self.PENDING, self.RUNS, {"FB_CROSSPOST": "1"})[0]], ["facebook"])
        self.assertEqual([t[1] for t in crosspost_due.plan(self.PENDING, self.RUNS, {"FB_PAGE_TOKEN": "x"})[0]], ["facebook"])

    def test_unknown_run_is_skipped_not_posted(self):
        todo, skipped = crosspost_due.plan(self.PENDING, {}, self.X)
        self.assertEqual(todo, [])
        self.assertIn("no run folder", [s for s in skipped if s["platform"] == "x"][0]["why"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
