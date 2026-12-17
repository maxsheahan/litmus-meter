import unittest
from litmus_analysis.dashboard import _chunks


def mk(text):
    return [{"w": w} for w in text.split()]


class Chunks(unittest.TestCase):
    def test_pages_fit_two_lines(self):
        ws = mk("So yes or no was Secretary Bessent telling the truth that you refused to put Megaspeed on the export control blacklist for months? Yes or no.")
        pages = _chunks(ws, 0, len(ws) - 1)
        self.assertEqual(pages[0][0], 0)
        self.assertEqual(pages[-1][1], len(ws) - 1)
        for a, b in pages:
            self.assertLessEqual(len(" ".join(w["w"] for w in ws[a:b + 1])), 52)
        for (a, b), (c, d) in zip(pages, pages[1:]):
            self.assertEqual(c, b + 1)  # no word dropped, none repeated

    def test_long_word_alone(self):
        ws = mk("a " + "x" * 80)
        pages = _chunks(ws, 0, 1)
        self.assertEqual(pages[-1][1], 1)


class MeterTally(unittest.TestCase):
    def test_counts_follow_the_meters_calls(self):
        from litmus_analysis.dashboard import meter_tally
        v1 = {"lines": [
            {"until": 10, "call": "overplaying"}, {"until": 20, "call": "downplaying"},
            {"until": 30, "call": "overplaying", "chips": [{"kind": "duck"}]}, {"until": 40}]}
        t = meter_tally(v1)
        self.assertEqual(t[-1], {"t": 30.0, "down": 1, "up": 2, "straight": 0, "ducked": 1})
        self.assertEqual(t[0]["up"], 0)


if __name__ == "__main__":
    unittest.main()
