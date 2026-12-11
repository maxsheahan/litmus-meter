import unittest

from find_shorts import branches_for, parse_short


class ParseShort(unittest.TestCase):
    def test_full(self):
        e = parse_short('slot: paper\nLITMUS-SHORT B_OWnYJCxkA unlisted 74 "Carter won\'t say" about: lead: Iran war funding\n')
        self.assertEqual(e["slot"], "paper")
        self.assertEqual(e["id"], "B_OWnYJCxkA")
        self.assertEqual(e["privacy"], "unlisted")
        self.assertEqual(e["seconds"], 74)
        self.assertEqual(e["about"], "lead: Iran war funding")
        self.assertEqual(e["status"], "uploaded")

    def test_failed_run(self):
        e = parse_short("slot: slot 2\nstatus: failed stills gate items 7, 9\n")
        self.assertEqual(e["slot"], "slot 2")
        self.assertIsNone(e["id"])
        self.assertEqual(e["status"], "failed stills gate items 7, 9")

    def test_bad_line(self):
        e = parse_short("slot: paper\nLITMUS-SHORT nope\n")
        self.assertEqual(e["status"], "bad LITMUS-SHORT line")
        self.assertIsNone(e["id"])

    def test_empty(self):
        self.assertEqual(parse_short("")["status"], "no LITMUS-SHORT line")


class Branches(unittest.TestCase):
    def test_date_filter(self):
        ls = ("a\trefs/heads/claude/producer-carter-funding-20261209\n"
              "b\trefs/heads/claude/producer-x-v2-20261209\n"
              "c\trefs/heads/claude/producer-y-20261208\n"
              "d\trefs/heads/main\n")
        self.assertEqual(branches_for("20261209", ls),
                         ["claude/producer-carter-funding-20261209",
                          "claude/producer-x-v2-20261209"])


if __name__ == "__main__":
    unittest.main()
