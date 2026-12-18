"""check_spotlight S8 (Max 2026-12-17: every Short shows the Just the facts card): builds tiny fixtures with ffmpeg and measures them.
A finished file without the card, with a card shown too briefly, or with an intro rendered without the facts window must FAIL."""
import copy, os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_spotlight as cs
import facts_block as fb

JF = {"who": [{"name": "Howard Lutnick", "line": "Howard Lutnick is Commerce Secretary; his department licenses chip exports.", "source": "https://www.commerce.gov/about/leadership"}],
      "facts": [{"text": "He ran Cantor Fitzgerald and left it to his sons.", "source": "https://www.sec.gov/edgar/search/"}]}
IDATA = {"asked": "Did you say so?", "last": "Lutnick", "justFacts": JF}
START = 5.3


def video(path, card_secs, total=None, with_card=True, dark=False):
    """dark intro for START s, then a paper frame with ink text for card_secs (what intro_render draws), at 1080x1920 30 fps"""
    hold = fb.short_hold(JF)
    total = total or START + hold
    bg, fg = ("0x0F1014", "0xFFFFFF") if dark else ("0xF1F0ED", "0x1E1F22")
    flt = "color=c=0x2a2d33:s=1080x1920:r=30:d=%s[a];color=c=%s:s=1080x1920:r=30:d=%s,drawbox=x=60:y=330:w=780:h=200:color=%s:t=fill[b];[a][b]concat=n=2:v=1:a=0" % (START, bg, card_secs if with_card else 0.1, fg)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "nullsrc=s=16x16", "-filter_complex", flt, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(total), path], check=True)


def info(**kw):
    need, hold = fb.short_dwell(JF), fb.short_hold(JF)
    d = {"start": START, "end": round(START + hold, 3), "need": need, "hold": hold, "lines": fb.card_lines(JF)}
    d.update(kw); return {"facts": d}


class S8(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.f = os.path.join(self.d, "final.mp4")

    def run_(self, i, idata=IDATA, names=("lutnick-friendly",)):
        return cs.facts_item(self.f, self.f, i, idata, names)

    def test_card_drawn_for_its_dwell_passes(self):
        video(self.f, fb.short_hold(JF)); ok, note = self.run_(info()); self.assertTrue(ok, note)

    def test_dark_card_drawn_for_its_dwell_passes(self):
        video(self.f, fb.short_hold(JF), dark=True); ok, note = self.run_(info()); self.assertTrue(ok, note)

    def test_dark_card_up_too_briefly_fails(self):
        video(self.f, 1.0, total=START + fb.short_hold(JF), dark=True); ok, note = self.run_(info()); self.assertFalse(ok)

    def test_hold_is_whole_beats_with_the_fade(self):
        h = fb.short_hold(JF); self.assertAlmostEqual(h / fb.BEAT, round(h / fb.BEAT), places=1); self.assertGreaterEqual(h, fb.short_dwell(JF) + fb.FADE)

    def test_no_card_in_the_file_fails(self):
        video(self.f, 1, with_card=False); ok, note = self.run_(info()); self.assertFalse(ok); self.assertIn("card drawn", note)

    def test_card_up_too_briefly_fails(self):
        video(self.f, 1.0, total=START + fb.short_hold(JF)); ok, note = self.run_(info()); self.assertFalse(ok)

    def test_intro_rendered_without_the_card_fails(self):
        video(self.f, fb.short_hold(JF)); ok, note = self.run_({}); self.assertFalse(ok); self.assertIn("without the Just the facts card", note)

    def test_no_justfacts_in_the_intro_data_fails(self):
        video(self.f, fb.short_hold(JF)); d = copy.deepcopy(IDATA); del d["justFacts"]
        ok, note = self.run_(info(), d); self.assertFalse(ok); self.assertIn("justFacts is missing", note)

    def test_render_hold_must_match_the_rule(self):
        video(self.f, fb.short_hold(JF)); ok, note = self.run_(info(hold=2.0)); self.assertFalse(ok); self.assertIn("not the rule's", note)

    def test_exempt_pieces_pass_as_na(self):
        ok, note = cs.facts_item(self.f, self.f, {}, {}, ("warren-axios-20261217",)); self.assertTrue(ok); self.assertTrue(note.startswith("N/A"))


if __name__ == "__main__": unittest.main()
