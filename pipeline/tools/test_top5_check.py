import copy, json, os, unittest
import top5_check as t5

REF = os.path.join(os.path.dirname(__file__), "..", "top5", "ref-2026-12-20", "production.json")


def ref():
    return json.load(open(REF))


class Top5(unittest.TestCase):
    def test_reference_build_passes(self):
        self.assertEqual(t5.check(ref()), [])

    def fails(self, p, word):
        errs = t5.check(p)
        self.assertTrue(any(word in e for e in errs), errs)

    def test_over_three_minutes(self):
        p = ref(); p["total_s"] = 181.0; self.fails(p, "under 180")

    def test_late_narrator(self):
        p = ref(); p["open"]["at"] = p["cold_open"]["end"] + 4; self.fails(p, "right after the cold open")

    def test_unnamed_story(self):
        p = ref(); p["slots"][0]["name"]["text"] = "Vance was booed at AmericaFest."; self.fails(p, "names the story first")

    def test_clip_cut_off(self):
        p = ref(); c = p["slots"][2]["clip"]; c["last_word"] = c["dur"] - 0.05; self.fails(p, "after the last word")

    def test_hot_card_without_marks(self):
        p = ref()
        for c in p["slots"][0]["cards_list"]:
            if c["heat"] >= t5.HOT:
                c["marks"] = []
        self.fails(p, "has no hot marks")

    def test_hand_picked_mark(self):
        p = ref(); c = p["slots"][0]["cards_list"][1]; c["read_quotes"] = []; self.fails(p, "page's own read")

    def test_narrator_skips_hot_words(self):
        p = ref(); v = p["slots"][1]["voice"]; v["text"] = "Fifteen reports left out the email."; self.fails(p, "read the marked hot words")

    def test_cards_over_music(self):
        p = ref(); s = p["slots"][3]; s["voice"]["at"] += 5; s["voice"]["end"] += 0; self.fails(p, "no voice or clip")

    def test_countdown_order(self):
        p = ref(); p["slots"] = list(reversed(p["slots"])); self.fails(p, "count down")


if __name__ == "__main__":
    unittest.main()
