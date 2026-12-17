import datetime, tempfile, os, unittest
import eta

NOW = datetime.datetime(2026, 12, 17, 20, 0, tzinfo=datetime.timezone.utc)


class T(unittest.TestCase):
    def test_promise_names_the_check_time(self):
        led = {"promises": []}; pid, line = eta.promise(led, "Cantor re-render", 10, now=NOW)
        self.assertIn("12:10 PM PT", line); self.assertIn("I check at 12:10 PM PT", line)

    def test_missed_eta_shows_as_overdue_until_an_outcome_is_recorded(self):
        led = {"promises": []}; eta.promise(led, "x", 10, now=NOW)
        later = NOW + datetime.timedelta(minutes=12)
        self.assertEqual(len(eta.overdue(led, later)), 1)
        self.assertEqual(eta.overdue(led, NOW + datetime.timedelta(minutes=5)), [])
        led["promises"][0]["outcome"] = "met"
        self.assertEqual(eta.overdue(led, later), [])

    def test_cli_refuses_a_zero_minute_eta_and_exits_1_when_overdue(self):
        os.environ["LITMUS_ETA_FILE"] = os.path.join(tempfile.mkdtemp(), "l.json")
        self.assertEqual(eta.main(["promise", "--what", "x", "--minutes", "0"]), 1)
        self.assertEqual(eta.main(["promise", "--what", "x", "--minutes", "1"]), 0)
        led = eta.load(os.environ["LITMUS_ETA_FILE"]); led["promises"][0]["due"] = "2000-01-01T00:00:00+00:00"; eta.save(led, os.environ["LITMUS_ETA_FILE"])
        self.assertEqual(eta.main(["overdue"]), 1)
        self.assertEqual(eta.main(["missed", "--id", "1", "--state", "still rendering"]), 0)
        self.assertEqual(eta.main(["overdue"]), 0)


if __name__ == "__main__":
    unittest.main()
