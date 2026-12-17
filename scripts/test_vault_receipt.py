"""Tests for vault_receipt.py parser and evaluator."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vault_receipt as vr

ACC = "ROE aaaaaaaa\nROE bbbbbbbb\nREGISTRY 11111111\n"
CREATED = "2026-12-17T20:00:00Z"
GOOD = "Summary\n\nVault-read: ROE aaaaaaaa REGISTRY 11111111 2026-12-17\n"


class Receipt(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(vr.parse_line(GOOD), ("aaaaaaaa", "11111111", "2026-12-17"))
        self.assertIsNone(vr.parse_line("Vault-read: ROE aaaa REGISTRY 11111111 2026-12-17"))
        self.assertIsNone(vr.parse_line("Vault-read: ROE AAAAAAAA REGISTRY 11111111 2026-12-17"))
        self.assertIsNone(vr.parse_line(None))

    def test_pass(self):
        self.assertTrue(vr.evaluate(GOOD, CREATED, "maxsheahan", ACC)[0])

    def test_missing_fails(self):
        self.assertFalse(vr.evaluate("nothing", CREATED, "maxsheahan", ACC)[0])

    def test_date_window(self):
        old = GOOD.replace("2026-12-17", "2026-12-14")
        self.assertFalse(vr.evaluate(old, CREATED, "x", ACC)[0])
        self.assertTrue(vr.evaluate(GOOD.replace("2026-12-17", "2026-12-15"), CREATED, "x", ACC)[0])
        self.assertFalse(vr.evaluate(GOOD.replace("2026-12-17", "2026-13-17"), CREATED, "x", ACC)[0])

    def test_unaccepted_hash(self):
        self.assertFalse(vr.evaluate(GOOD.replace("aaaaaaaa", "cccccccc"), CREATED, "x", ACC)[0])
        self.assertFalse(vr.evaluate(GOOD.replace("11111111", "22222222"), CREATED, "x", ACC)[0])
        self.assertFalse(vr.evaluate(GOOD, CREATED, "x", "")[0])

    def test_exemptions(self):
        self.assertTrue(vr.evaluate("", CREATED, "dependabot[bot]", ACC)[0])
        self.assertFalse(vr.evaluate("", CREATED, "claude[bot]", ACC)[0])
        ok, msg = vr.evaluate("Receipt-exempt: docs typo", CREATED, "x", ACC)
        self.assertTrue(ok)
        self.assertIn("docs typo", msg)
        self.assertFalse(vr.evaluate("Receipt-exempt:", CREATED, "x", ACC)[0])

    def test_keep_last_five(self):
        acc = vr.load_accepted("")
        for i in range(7):
            vr.add_hash(acc, "ROE", f"{i:08x}")
        self.assertEqual(len(acc["ROE"]), 5)
        self.assertEqual(acc["ROE"][0], "00000006")
        self.assertFalse(vr.add_hash(acc, "ROE", "00000006"))
        self.assertEqual(vr.load_accepted(vr.dump_accepted(acc)), acc)


if __name__ == "__main__":
    unittest.main()
