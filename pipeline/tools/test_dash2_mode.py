import os
import stat
import tempfile
import unittest

from dash2_mode import alert, probe


def _bin(d, name, body):
    p = os.path.join(d, name)
    open(p, "w").write("#!/bin/sh\n" + body + "\n")
    os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR)
    return p


class Probe(unittest.TestCase):
    def test_signed_in_is_direct(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(probe(_bin(d, "claude", "cat >/dev/null; echo ok")), "direct")

    def test_not_signed_in_is_queue(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(probe(_bin(d, "claude", "echo 'Authentication error' >&2; exit 1")), "queue")

    def test_missing_binary_is_queue(self):
        self.assertEqual(probe("/nonexistent/claude"), "queue")

    def test_queue_bin_is_queue(self):
        self.assertEqual(probe("/x/pipeline/tools/claude-queue.py"), "queue")


class Alert(unittest.TestCase):
    def test_alert_is_first_line_and_keeps_report(self):
        with tempfile.TemporaryDirectory() as d:
            r = os.path.join(d, "REPORT.md")
            open(r, "w").write("# run\nbody\n")
            line = alert(r, "no subagent\n tool")
            txt = open(r).read()
            self.assertTrue(txt.startswith("ALERT: dashboard v2 NOT used: no subagent tool\n"))
            self.assertIn("# run\nbody", txt)
            self.assertEqual(line, txt.splitlines()[0])


if __name__ == "__main__":
    unittest.main()
