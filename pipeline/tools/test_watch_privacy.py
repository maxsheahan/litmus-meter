import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from watch_privacy import changes  # noqa: E402


def r(at, p):
    return {"at": at, "privacy": p, "publishAt": None}


class TestChanges(unittest.TestCase):
    def test_no_change(self):
        self.assertEqual(changes([r("2026-12-13T18:47:00Z", "unlisted"), r("2026-12-13T18:47:30Z", "unlisted")]), [])

    def test_flip_is_timed_to_the_read_window(self):
        reads = [r("2026-12-13T18:47:00Z", "unlisted"), r("2026-12-13T18:47:30Z", "unlisted"), r("2026-12-13T18:48:00Z", "public")]
        self.assertEqual(changes(reads), [{"at": "2026-12-13T18:48:00Z", "from": "unlisted", "to": "public", "since_last_read_s": 30}])

    def test_every_transition_is_listed(self):
        reads = [r("2026-12-13T18:47:00Z", "unlisted"), r("2026-12-13T18:47:30Z", "public"), r("2026-12-13T18:48:00Z", "unlisted")]
        self.assertEqual([c["to"] for c in changes(reads)], ["public", "unlisted"])


if __name__ == "__main__":
    unittest.main()
