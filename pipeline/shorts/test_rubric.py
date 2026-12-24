"""Tests for the Shorts rubric (Max 2026-12-17). Run: cd pipeline/shorts && python3 -m unittest test_rubric
Every scripted row has a positive and a NEGATIVE case: the negative is the exact defect Max saw on the Lutnick/Warren Shorts."""
import copy, hashlib, json, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import numpy as np
import shorts_rubric as R
import caption_txt
import tiktok_cover as _tc

_real_cover_check = _tc.check
_tc.check = lambda p, *a, **k: [] if str(p).startswith("/fake/") else _real_cover_check(p, *a, **k)  # Fake's cover is on spec
_tc.check_for_cut = lambda p: _tc.check(p)


def words(text, t0, per=0.3):
    return [{"i": i, "w": w, "t0": round(t0 + i * per, 2), "t1": round(t0 + (i + 1) * per, 2)} for i, w in enumerate(text.split())]


def page(uid, spk, t0, text):
    w = words(text, t0)
    return {"uid": uid, "speaker": spk, "role": "interviewer" if spk == "host" else "guest", "t0": w[0]["t0"], "t1": w[-1]["t1"], "words": w}


GOOD_PAGES = [page("U1", "host", 0.0, "Did you decide that you knew better than the president on chips?"),
              page("U2", "guest", 4.5, "No. Axios is wrong and that news is false."),
              page("U3", "host", 8.5, "And which part is false?"),
              page("U4", "guest", 11.0, "Wrong, fake news, false.")]
SPOT = {"verdict": "PASS", "items": [
    {"item": "S1", "verdict": "PASS", "note": "1080x1920 30.00 fps, 100.000 s; intro 5.300 + body close 80 + end 14.7 = 100.0"},
    {"item": "S2", "verdict": "PASS", "note": "x"}, {"item": "S3", "verdict": "PASS", "note": "x"}, {"item": "S4", "verdict": "PASS", "note": "x"},
    {"item": "S5", "verdict": "PASS", "note": "x"}, {"item": "S6", "verdict": "PASS", "note": "-14.4 LUFS, true peak -2.2 dBTP"},
    {"item": "S7", "verdict": "PASS", "note": "x"}, {"item": "S8", "verdict": "PASS", "note": "x"}]}
TL = [{"t": 1.0, "guest": {"ph": {"unit": f"E1.a{k}"}, "emphasis": {"direction": d}}} for k, d in enumerate(["overplay", "overplay", "downplay", "neutral"])]
REPORT = "dash2: yes (queue, 3 model calls, dash-qa failures 0)\nupload_youtube --preflight: ok. social_text.py: exit 0. thumb_open: ok. thumb_card gate: exit 0.\n"
FILES = {
    "check-spotlight.json": SPOT,
    "dash-spec.json": {"pages": GOOD_PAGES, "timeline": TL, "interview": {"background": "Under oath at a hearing", "network": "U.S. Senate", "id": "x1", "title": "t"},
                       "speakers": {"host": {"name": "Elizabeth Warren"}, "guest": {"name": "Howard Lutnick"}}},
    "spec-v1.json": {"lines": [{"call": "overplaying"}, {"call": "overplaying"}, {"call": "downplaying"}, {"call": None}],
                     "endcard": {"url": "https://litmusreport.com/"}, "focus": {"format": "did-they-answer"}},
    "end-data.json": {"end": {"url": "https://litmusreport.com/"}},
    "thumb.json": {"words": "*2 of 3* played up"},
    "package.json": {"title": "Warren to Lutnick: \"did you ignore the President\"? Axios is wrong", "transcript": "transcript.txt",
                     "social_text": "Lutnick on Warren: \"I never ignored the President\"\n2 of 3 claims played up.\nhttps://litmusreport.com/",
                     "description": "https://litmusreport.com/\nLutnick: \"I never ignored the President\" and Warren pushes back.\n#LITMUS"},
    "judged.json": {"blind": True, "rows": {str(n): {"score": 2, "evidence": "The last line is a whole sentence and the funniest in the cut."} for n in (18, 19, 20)}},
}
TEXTS = {"caption.txt": "Warren asks Lutnick if he ignored Trump: Axios is wrong\n2 of 3 claims played up.\nhttps://litmusreport.com/\n\n#LITMUS #Warren #Lutnick\n\n--- YouTube description ---\nhttps://litmusreport.com/\nx #LITMUS #Warren #Lutnick #Nvidia #Senate #Chips\n",
         "transcript.txt": "Warren: Did you ignore the President? Lutnick: I never ignored the President and I never will. Axios is wrong.",
         "REPORT.md": REPORT}


def tone(f0, secs, sr=16000):
    t = np.arange(int(secs * sr)) / sr
    return (0.25 * sum(np.sin(2 * np.pi * f0 * k * t) / k for k in (1, 2, 3))).astype(np.float32)


def audio_for(pages, off, f0s, total):
    a = np.zeros(int((off + total) * 16000), np.float32)
    for i, p in enumerate(pages):
        end = pages[i + 1]["t0"] if i + 1 < len(pages) else p["t1"]  # the speaker keeps talking through the gap to the next page
        s, e = int((off + p["t0"]) * 16000), int((off + end) * 16000)
        a[s:e] = tone(f0s[p["speaker"]], (e - s) / 16000)[:e - s]
    return a


class Fake(R.Ctx):
    def __init__(self, files=None, texts=None, **kw):
        super().__init__("/nonexistent/lutnick-test")
        self.F = copy.deepcopy(files if files is not None else FILES)
        self.T = dict(texts if texts is not None else TEXTS)
        self.kw = dict(dur=100.0, frame0=30.0, thumb=0.0, cover_diff=0.0, ink=0, cqa={"pages": 4, "underlines": 3, "solid": 3, "fails": []}, f0={"host": 240, "guest": 130})
        self.kw.update(kw)
        self._judged = self.F.get("judged.json")

    def path(self, name, run=False):
        if name in self.F or name in self.T:
            return "/fake/" + name
        if name in ("final.mp4", "thumb.jpg", "thumb.jpg.stamp.json", "tiktok-cover.jpg"):
            return "/fake/" + name if self.kw.get("have_" + name, True) else None
        return None

    def need(self, name, run=False):
        if not self.path(name, run):
            raise R.Missing(f"{name} is not in the run folder")
        return "/fake/" + name

    def json(self, name, run=True, required=True):
        v = self.F.get(name)
        if v is None and required:
            raise R.Missing(f"{name} is not in the run folder")
        return v

    def text(self, name, run=False, required=True):
        v = self.T.get(name)
        if v is None and required:
            raise R.Missing(f"{name} is not in the run folder")
        return v

    def duration(self):
        return self.kw["dur"]

    def frame(self, t):
        return np.full((480, 270, 3), self.kw["frame0"], int)

    def image(self, name, size=None):
        from PIL import Image
        if name == "thumb-tiktok.jpg":
            im = Image.new("RGB", (1080, 1920), (30, 30, 30))
            inner = Image.new("RGB", (810, 1440), (int(30 + self.kw["cover_diff"]),) * 3)
            im.paste(inner, (135, 240))
        else:
            im = Image.new("RGB", (1080, 1920), (30, 30, 30))
        return im if size is None else im.resize(size)

    def body_frames(self, t0, t1, step=1.0):
        out = []
        for k in range(8):
            f = np.full((480, 270, 3), 240, int)
            if self.kw["ink"]:
                f[200:260, 2:12] = 0  # ink in the left margin (x < 60 px at full size)
            out.append((t0 + k, f))
        return out

    def audio(self):
        return audio_for(self.F["dash-spec.json"]["pages"], 5.3, self.kw["f0"], 40)

    def caption_qa(self):
        return self.kw["cqa"]


import check_turns as _ct
_ct.check_footage = lambda spec, video: []  # no real ffmpeg on /fake/final.mp4; row-9 tests patch their own


def stamp_ok(ctx):
    import thumb_gate
    thumb_gate.check_thumb = lambda p: []


class Rows(unittest.TestCase):
    def setUp(self):
        import thumb_gate
        self._orig = thumb_gate.check_thumb
        thumb_gate.check_thumb = lambda p: []

    def tearDown(self):
        import thumb_gate
        thumb_gate.check_thumb = self._orig

    def row(self, n, **kw):
        files = kw.pop("files", None); texts = kw.pop("texts", None)
        c = Fake(files, texts, **kw)
        try:
            return R.FUNCS[n](c)
        except R.Missing as e:
            return None, str(e)

    # ---- the whole thing
    def test_a_good_short_is_an_A(self):
        res = R.grade(Fake())
        self.assertEqual(res["grade"], "A", [r for r in res["rows"] if r["score"] < 2])
        self.assertEqual(res["total"], 40)

    def test_a_zero_blocks_an_A_even_at_38(self):
        c = Fake(dur=130.0)  # row 15 -> 0; every other row 2 = 38
        res = R.grade(c)
        self.assertEqual(res["total"], 38)
        self.assertEqual(res["grade"], "C")  # a zero sends it back to production: no A, and no B either

    def test_not_measured_scores_zero_and_blocks(self):
        c = Fake(); c.F.pop("judged.json"); c._judged = None
        res = R.grade(c)
        self.assertEqual(res["unmeasured"], [18, 19, 20])
        self.assertNotEqual(res["grade"], "A")

    def test_judge_must_be_blind_and_give_evidence(self):
        c = Fake(); c._judged = {"blind": False, "rows": c._judged["rows"]}
        self.assertEqual(R.grade(c)["unmeasured"], [18, 19, 20])
        c = Fake(); c._judged = {"blind": True, "rows": {"18": {"score": 2, "evidence": "good"}}}
        self.assertEqual(R.grade(c)["unmeasured"], [18, 19, 20])

    # ---- row 1
    def test_intro_too_short_fails(self):
        f = copy.deepcopy(FILES); f["check-spotlight.json"]["items"][0]["note"] = "x; intro 0.900 + body close 80 + end 14"
        self.assertEqual(self.row(1, files=f)[0], 0)

    def test_bed_not_from_file_zero_fails(self):
        f = copy.deepcopy(FILES); f["check-spotlight.json"]["items"][3]["verdict"] = "FAIL"
        self.assertEqual(self.row(1, files=f)[0], 0)

    def test_interview_short_without_a_cold_open_scores_zero_on_row_1(self):
        f = copy.deepcopy(FILES)
        f["check-spotlight.json"]["items"].append({"item": "S10", "verdict": "FAIL", "note": "no cold open: an interview Short opens on 3-5 s"})
        s, ev = self.row(1, files=f)
        self.assertEqual(s, 0); self.assertIn("cold open", ev)
        f["check-spotlight.json"]["items"][-1] = {"item": "S10", "verdict": "PASS", "note": "cold open 4.0 s"}
        f["check-spotlight.json"]["items"][0]["note"] = "x; cold open 4.000 + intro 5.300 + body close 80"
        c = Fake(f)
        self.assertEqual(c.cold_secs(), 4.0); self.assertEqual(c.lead_secs(), 9.3)
        self.assertEqual(R.r1_intro(c)[0], 2)

    # ---- rows 2-4
    def test_opening_frame_must_be_the_thumbnail(self):
        self.assertEqual(self.row(2)[0], 2)
        self.assertEqual(self.row(2, frame0=200.0)[0], 0)

    def test_thumbnail_without_stamp_is_not_measured(self):
        self.assertIsNone(self.row(3, **{"have_thumb.jpg.stamp.json": False})[0])

    def test_thumbnail_that_fails_the_gate_scores_zero(self):
        import thumb_gate
        thumb_gate.check_thumb = lambda p: ["layout 'stack' is retired"]
        self.assertEqual(self.row(3)[0], 0)

    def test_cover_must_be_the_house_3x4_cover(self):
        import tiktok_cover
        real = tiktok_cover.check
        try:
            self.assertEqual(self.row(4)[0], 2)
            tiktok_cover.check = lambda p, *a, **k: []
            self.assertEqual(self.row(4)[0], 2)
            tiktok_cover.check = lambda p, *a, **k: ["cover must be 1080x1440 (3:4); this one is 9:16"]
            self.assertEqual(self.row(4)[0], 0)   # Max 12-21: a 9:16 cover is letterboxed by TikTok's cover editor
        finally:
            tiktok_cover.check = real

    # ---- row 5
    def test_ink_in_the_margin_fails_the_safe_box(self):
        self.assertEqual(self.row(5)[0], 2)
        self.assertEqual(self.row(5, ink=1)[0], 0)

    # ---- rows 6-8 (caption-qa results)
    def test_caption_fill_and_clip_fail(self):
        bad = {"pages": 4, "underlines": 3, "solid": 3, "fails": [{"kind": "fill", "t": 20.8, "why": "page turned early with 1 line"}]}
        self.assertEqual(self.row(6, cqa=bad)[0], 0)
        bad["fails"] = [{"kind": "clipped", "t": 9.8, "why": "page needs 3 lines"}]
        self.assertEqual(self.row(6, cqa=bad)[0], 0)

    def test_missing_punctuation_is_a_zero_on_row_6(self):
        # Max 2026-12-17: accurate punctuation. A guest turn with no period, or a question with a period, fails the captions row.
        f = copy.deepcopy(FILES)
        f["dash-spec.json"]["pages"][1]["words"][-1]["w"] = "false"
        s, ev = R.r6_captions(Fake(files=f))
        self.assertEqual(s, 0)
        self.assertIn("punctuation", ev)
        f = copy.deepcopy(FILES)
        f["dash-spec.json"]["pages"][0]["words"][-1]["w"] = "chips."
        self.assertEqual(R.r6_captions(Fake(files=f))[0], 0)

    def test_blank_band_fails(self):
        bad = {"pages": 4, "underlines": 3, "solid": 3, "fails": [{"kind": "band", "t": 30, "why": "141 px blank under host captions"}]}
        self.assertEqual(self.row(7, cqa=bad)[0], 0)
        self.assertEqual(self.row(7)[0], 2)

    def test_dotted_underline_fails_and_no_underlines_fails(self):
        bad = {"pages": 4, "underlines": 3, "solid": 2, "fails": [{"kind": "solid", "t": 5, "why": "underline style dotted"}]}
        self.assertEqual(self.row(8, cqa=bad)[0], 0)
        self.assertEqual(self.row(8, cqa={"pages": 4, "underlines": 0, "solid": 0, "fails": []})[0], 0)

    # ---- row 9: the Bessent defect (meter on the wrong speaker), judged by footage + word times, pitch only advisory
    def r9(self, footage=(), judged=None, **kw):
        import check_turns as ct
        orig = ct.check_footage
        ct.check_footage = lambda spec, video: list(footage)
        try:
            c = Fake(**kw)
            if judged:
                c._judged = judged
            return R.r9_turns(c)
        finally:
            ct.check_footage = orig

    def test_turns_with_pitch_jumps_and_clean_footage_pass(self):
        self.assertEqual(self.r9()[0], 2)

    def test_a_page_the_footage_contradicts_is_zero(self):
        s, ev = self.r9(footage=[{"t0": 20.0, "t1": 25.0, "label": "host", "host_on_screen": 0.0, "text": "The part that is clear"}])
        self.assertEqual(s, 0)
        self.assertIn("contradict the footage", ev)

    def test_loud_guest_pitch_is_not_a_fail(self):
        # Bessent 76.8-79.2 s: Lutnick's emphatic speech reads as the host's pitch. Pitch alone never fails a row.
        s, ev = self.r9(f0={"host": 200, "guest": 215})
        self.assertEqual(s, 1)
        self.assertIn("unproven", ev)

    def test_unproven_boundary_needs_a_blind_judge_to_reach_two(self):
        j = {"blind": True, "rows": {"9": {"score": 2, "evidence": "Listened at 8.5 s: the voice changes from Lutnick to Warren."}}}
        self.assertEqual(self.r9(f0={"host": 200, "guest": 215}, judged=j)[0], 2)
        j["blind"] = False
        self.assertEqual(self.r9(f0={"host": 200, "guest": 215}, judged=j)[0], 1)

    def test_listener_cutaway_confirmed_by_the_blind_judge_is_not_a_contradiction(self):
        # Massie 12-19 (lesson 25): podcast footage cuts to the listener; the footage check flags the page, the blind judge clears it
        bad = [{"t0": 20.0, "t1": 25.0, "label": "guest", "host_on_screen": 0.9, "text": "The part that is clear"}]
        ev = "Labels match every turn in the transcript; the camera cut to the host while the guest spoke at 20 s."
        j = {"blind": True, "rows": {"9": {"score": 2, "evidence": ev, "cutaway": True}}}
        s, out = self.r9(footage=bad, judged=j)
        self.assertEqual(s, 2); self.assertIn("listener cutaway", out)
        j["rows"]["9"]["cutaway"] = False                              # a judge who did not see a cutaway does not clear it
        self.assertEqual(self.r9(footage=bad, judged=j)[0], 0)
        j["blind"] = False                                             # an unblind judge never clears it
        j["rows"]["9"]["cutaway"] = True
        self.assertEqual(self.r9(footage=bad, judged=j)[0], 0)

    def test_check_inputs_lists_missing_files_up_front(self):
        self.assertEqual(R.missing_inputs(Fake()), [])
        f = copy.deepcopy(FILES); f.pop("thumb.json")
        self.assertEqual(R.missing_inputs(Fake(f, **{"have_tiktok-cover.jpg": False})), ["tiktok-cover.jpg", "thumb.json"])
        t = {k: v for k, v in TEXTS.items() if k != "REPORT.md"}
        self.assertIn("REPORT.md", R.missing_inputs(Fake(texts=t)))
        f = copy.deepcopy(FILES); f["dash-spec.json"]["speakers"]["host"]["name"] = "Theo Von"
        self.assertEqual(R.missing_inputs(Fake(f)), ["host-ref.jpg", "guest-ref.jpg"])   # a host who is not Warren needs both refs

    def test_packet_has_row_9_and_the_cover_paths(self):
        p = R.packet(Fake())
        self.assertIn("Row 9", p); self.assertIn("tiktok-cover.jpg", p); self.assertIn("cutaway", p)

    def test_thumbnail_sha_mismatch_on_the_project_files_mount_is_not_measured(self):
        import thumb_gate
        thumb_gate.check_thumb = lambda p: ["sha256 differs from its stamp"]
        c = Fake(); c.dir = "/mnt/project-files/lutnick-warren/bessent-v4"
        with self.assertRaises(R.Missing):
            R.r3_thumb_file(c)
        c.dir = "/home/user/run"
        self.assertEqual(R.r3_thumb_file(c)[0], 0)  # a local run folder with a mismatch is a real failure

    def test_grading_writes_the_judge_packet_without_being_asked(self):
        d = tempfile.mkdtemp()
        json.dump(FILES["dash-spec.json"], open(os.path.join(d, "dash-spec.json"), "w"))
        json.dump(FILES["check-spotlight.json"], open(os.path.join(d, "check-spotlight.json"), "w"))
        open(os.path.join(d, "caption.txt"), "w").write(TEXTS["caption.txt"])
        R.main(["x", d])
        pk = os.path.join(d, "judge-packet.md")
        self.assertTrue(os.path.isfile(pk))
        txt = open(pk).read()
        self.assertIn("Transcript", txt)
        self.assertNotIn("REPORT", txt.split("## Title")[1])

    # ---- row 10
    def test_question_must_open_the_cut_whole(self):
        self.assertEqual(self.row(10)[0], 2)
        f = copy.deepcopy(FILES); f["dash-spec.json"]["pages"][0]["t0"] = 3.0
        self.assertEqual(self.row(10, files=f)[0], 0)

    def test_question_with_a_hole_fails(self):
        f = copy.deepcopy(FILES)
        f["dash-spec.json"]["pages"].insert(1, page("U1", "host", 8.0, "and then she asked a second part of it"))
        f["dash-spec.json"]["pages"][2]["t0"] = 12.0  # reorder: question page 2 sits 6 s after page 1 ended
        for p in f["dash-spec.json"]["pages"][2:]:
            p["t0"] += 10; p["t1"] += 10
        self.assertEqual(self.row(10, files=f)[0], 0)

    def test_question_without_background_scores_one(self):
        f = copy.deepcopy(FILES); f["dash-spec.json"]["interview"]["background"] = ""
        self.assertEqual(self.row(10, files=f)[0], 1)

    # ---- row 11: Axios/CBS defect, the body counted 0 down / 3 up where the end screen said 2 down / 4 up
    def test_counts_must_agree_across_cover_body_end_caption(self):
        self.assertEqual(self.row(11)[0], 2)
        f = copy.deepcopy(FILES); f["thumb.json"]["words"] = "*3 of 3* played up"
        self.assertEqual(self.row(11, files=f)[0], 0)
        f = copy.deepcopy(FILES); f["dash-spec.json"]["timeline"][2]["guest"]["emphasis"]["direction"] = "neutral"
        s, ev = self.row(11, files=f)
        self.assertEqual(s, 0)
        self.assertIn("body tally", ev)

    def test_blame_instead_of_an_answer_called_straight_fails_row_11(self):
        # Max 2026-12-18: Lutnick blamed the Biden administration when asked about his own department; the meter had called those lines Straight
        f = copy.deepcopy(FILES)
        f["spec-v1.json"]["asked"] = "If your department has done such a swell job, how did China get this many chips?"
        f["spec-v1.json"]["lines"] = [{"id": "g1", "speaker": "G", "claim": True, "call": "straight", "text": "The Biden administration approved it."},
                                      {"id": "g2", "speaker": "G", "claim": True, "call": "straight", "text": "Others sold them."},
                                      {"id": "g3", "speaker": "G", "claim": True, "call": "downplaying", "text": "And that is that."},
                                      {"id": "g4", "speaker": "G", "claim": True, "call": None, "text": "x"}]
        s, ev = self.row(11, files=f)
        self.assertEqual(s, 0)
        self.assertIn("blame is a duck", ev)

    def test_quote_cover_without_a_count_scores_two(self):
        # Massie 12-19 (lesson 24): rule 12 puts the speaker's own words on the cover, so the cover cannot carry a count
        f = copy.deepcopy(FILES); f["thumb.json"]["words"] = "*I never ignored* the President"
        self.assertEqual(self.row(11, files=f)[0], 2)
        f["thumb.json"]["words"] = "*3 of 3* played up"            # a cover that DOES carry a count must still agree
        self.assertEqual(self.row(11, files=f)[0], 0)
        f.pop("thumb.json")                                         # no thumb.json at all: not compared, still 1
        self.assertEqual(self.row(11, files=f)[0], 1)

    # ---- row 12
    def test_facts_card_must_pass_and_exemption_is_by_name_only(self):
        f = copy.deepcopy(FILES); f["check-spotlight.json"]["items"][-1]["verdict"] = "FAIL"
        self.assertEqual(self.row(12, files=f)[0], 0)
        f["check-spotlight.json"]["items"][-1]["verdict"] = "PASS"
        self.assertEqual(self.row(12, files=f)[0], 2)
        f["check-spotlight.json"]["items"].pop()  # S8 absent and the piece is not exempt by name: not measured, scores 0
        self.assertIsNone(self.row(12, files=f)[0])
        f["dash-spec.json"]["interview"]["title"] = "Warren presses Lutnick on the CBS report"  # made before the rule: exempt by name
        self.assertEqual(self.row(12, files=f)[0], 2)

    # ---- row 13
    def test_caption_hashtags_links_and_words(self):
        self.assertEqual(self.row(13)[0], 2)
        t = dict(TEXTS, **{"caption.txt": "x\n#a #b #c #d #e #f\nhttps://litmusreport.com/"})
        self.assertEqual(self.row(13, texts=t)[0], 0)
        t = dict(TEXTS, **{"caption.txt": "x \u2014 y\nhttps://litmusreport.com/"})
        self.assertEqual(self.row(13, texts=t)[0], 0)
        t = dict(TEXTS, **{"caption.txt": "an accurate read\nhttps://litmusreport.com/"})
        self.assertEqual(self.row(13, texts=t)[0], 0)
        t = dict(TEXTS, **{"caption.txt": "no link here"})
        self.assertEqual(self.row(13, texts=t)[0], 0)

    # ---- row 14
    def title(self, title):
        f = copy.deepcopy(FILES); f["package.json"]["title"] = title
        return self.row(14, files=f)

    def test_title_names_the_people(self):
        self.assertEqual(self.row(14)[0], 2)
        self.assertEqual(self.title("Commerce Secretary asked about chips")[0], 0)  # a job, not a name (and a summary)
        self.assertEqual(self.title("Lutnick: \"I never ignored the President\"")[0], 1)  # a quote, but the asker is not named

    # Max 2026-12-18: the title carries the speaker's own line, never a summary
    def test_title_must_carry_the_speakers_own_line(self):
        sc, why = self.title("Warren and Lutnick clash over the Axios report")
        self.assertEqual(sc, 0); self.assertIn("carries no quoted line", why)
        sc, why = self.title("Warren to Lutnick: \"you made the President look good\"")
        self.assertEqual(sc, 0); self.assertIn("not word for word", why)
        f = copy.deepcopy(FILES); f["package.json"]["title"] = "Warren, Lutnick: making the President look bad"
        f["package.json"]["punch"] = {"title": {"kind": "hook", "why": "a sharp line of ours about the dodge"}}
        self.assertEqual(self.row(14, files=f)[0], 0)  # a flagged hook still may not read as a summary

    def test_friendly_title_names_the_outlet(self):
        f = copy.deepcopy(FILES); f["spec-v1.json"]["focus"]["format"] = "friendly"; f["dash-spec.json"]["interview"]["network"] = "Fox News"
        self.assertEqual(self.row(14, files=f)[0], 1)

    # ---- row 15
    def test_length_and_loudness(self):
        self.assertEqual(self.row(15, dur=100.0)[0], 2)
        self.assertEqual(self.row(15, dur=110.0)[0], 1)
        self.assertEqual(self.row(15, dur=125.0)[0], 0)
        f = copy.deepcopy(FILES); f["check-spotlight.json"]["items"][5]["verdict"] = "FAIL"
        self.assertEqual(self.row(15, files=f)[0], 0)

    def test_length_exemption_needs_maxs_words_and_covers_the_length(self):
        ok = {"approved_by": "Max", "quote": "126 seconds is fine.", "up_to_seconds": 127}
        f = copy.deepcopy(FILES); f.setdefault("package.json", {})["length_exemption"] = ok
        self.assertEqual(self.row(15, files=f, dur=125.0)[0], 2)
        f["package.json"]["length_exemption"] = dict(ok, up_to_seconds=120)
        self.assertEqual(self.row(15, files=f, dur=125.0)[0], 0)
        f["package.json"]["length_exemption"] = dict(ok, quote="")
        self.assertEqual(self.row(15, files=f, dur=125.0)[0], 0)
        f["package.json"]["length_exemption"] = dict(ok, approved_by="Claude")
        self.assertEqual(self.row(15, files=f, dur=125.0)[0], 0)

    # ---- row 16
    def test_end_screen(self):
        self.assertEqual(self.row(16)[0], 2)
        f = copy.deepcopy(FILES); f["spec-v1.json"]["endcard"]["url"] = "litmustimes.com"
        self.assertEqual(self.row(16, files=f)[0], 1)
        f["check-spotlight.json"]["items"][4]["verdict"] = "FAIL"
        self.assertEqual(self.row(16, files=f)[0], 0)

    def test_friendly_end_beats_are_held_twice(self):
        f = copy.deepcopy(FILES); f["spec-v1.json"]["focus"]["format"] = "friendly"
        self.assertEqual(self.row(16, files=f)[0], 1)
        f["end-data.json"]["hold_x"] = 2
        self.assertEqual(self.row(16, files=f)[0], 2)

    # ---- row 17
    def test_gates_must_be_recorded(self):
        self.assertEqual(self.row(17)[0], 2)
        self.assertEqual(self.row(17, texts=dict(TEXTS, **{"REPORT.md": "dash2: yes\n"}))[0], 0)

    # ---- row 18
    def test_cut_that_stops_mid_sentence_is_zero_whatever_the_judge_says(self):
        f = copy.deepcopy(FILES)
        f["dash-spec.json"]["pages"][-1]["words"][-1]["w"] = "but"
        s, ev = self.row(18, files=f)
        self.assertEqual(s, 0)
        self.assertIn("mid-sentence", ev)

    # ---- helpers
    def test_caption_txt_helper_caps_hashtags(self):
        pkg = {"social_text": "Title #x\nline #y\nhttps://litmusreport.com/", "description": "https://litmusreport.com/\n#a #b #c #d #e #f #g", "tags": ["t1", "t2"]}
        out = caption_txt.build(pkg)
        tk = out.split("--- YouTube")[0]
        self.assertLessEqual(len(R.hashtags(tk)), 5)
        self.assertEqual(R.caption_problems(out), [])


class Gate(unittest.TestCase):
    """upload_youtube.py refuses a Short below an A, and an A graded on other bytes."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.v = os.path.join(self.d, "final.mp4")
        open(self.v, "wb").write(b"video-bytes")
        for n in ("calls-3run.json", "dash-spec.json", "intro.mp4", "end.mp4"):      # a Producer run folder (format_gate.py, Max 2026-12-19)
            open(os.path.join(self.d, n), "w").write("{}")
        json.dump({"verdict": "PASS"}, open(os.path.join(self.d, "check-spotlight.json"), "w"))
        self.sha = hashlib.sha256(b"video-bytes").hexdigest()
        import upload_youtube as U
        self.U = U

    def tearDown(self):
        shutil.rmtree(self.d)

    def write(self, **kw):
        g = {"version": R.VERSION, "grade": "A", "total": 40, "zeros": [], "unmeasured": [], "video_sha256": self.sha}
        g.update(kw)
        json.dump(g, open(os.path.join(self.d, "rubric.json"), "w"))

    def test_no_rubric_refuses(self):
        self.assertTrue(any("no rubric.json" in b for b in self.U.rubric_problems({}, self.v)))

    def test_a_passes(self):
        self.write()
        self.assertEqual(self.U.rubric_problems({}, self.v), [])

    def test_below_a_refuses(self):
        self.write(grade="B", total=34)
        self.assertTrue(any("only an A uploads" in b for b in self.U.rubric_problems({}, self.v)))

    def test_a_with_a_zero_or_unmeasured_row_refuses(self):
        self.write(zeros=[9])
        self.assertTrue(self.U.rubric_problems({}, self.v))
        self.write(unmeasured=[3])
        self.assertTrue(self.U.rubric_problems({}, self.v))

    def test_grade_of_other_bytes_refuses(self):
        self.write(video_sha256="0" * 64)
        self.assertTrue(any("different file" in b for b in self.U.rubric_problems({}, self.v)))

    def test_hand_edited_old_version_refuses(self):
        self.write(version="shorts-rubric/0")
        self.assertTrue(self.U.rubric_problems({}, self.v))

    def test_formats_with_their_own_rubric_are_named_not_silent(self):
        self.assertEqual(self.U.rubric_problems({"rubric": "headlines"}, self.v), [])
        self.assertTrue(any("no grade.json" in b for b in self.U.rubric_problems({"rubric": "deep-dive"}, self.v)))  # Max 12-23: A+, test_grade.py
        self.assertTrue(self.U.rubric_problems({"rubric": "anything-else"}, self.v))

    def test_package_problems_without_a_video_is_unchanged(self):
        pkg = {"title": "t", "description": "https://litmusreport.com/\nx", "tags": []}
        self.assertEqual(self.U.package_problems(pkg), [])
        self.assertTrue(self.U.package_problems(pkg, video=self.v))


class CaptionQA(unittest.TestCase):
    """caption-qa.mjs on the real template and a real spec (Bessent). Skipped where playwright or the fonts are absent."""

    FONTS = os.environ.get("F") or "/tmp/fs/node_modules/@fontsource"
    ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
    SPEC = os.path.join(HERE, "fixtures", "dash-spec-bessent.json")

    def run_qa(self, spec):
        out = os.path.join(tempfile.mkdtemp(), "cqa.json")
        p = subprocess.run(["node", os.path.join(self.ROOT, "scripts", "shorts", "caption-qa.mjs"), spec, self.FONTS, out], capture_output=True, text=True)
        return p.returncode, (json.load(open(out)) if os.path.isfile(out) else None), p.stderr

    def setUp(self):
        if not os.path.isdir(self.FONTS) or subprocess.run(["node", "-e", "require('playwright')"], capture_output=True).returncode:
            self.skipTest("playwright or fontsource not installed (setup.sh installs both)")

    def template_variant(self, edit):
        t = open(os.path.join(self.ROOT, "scripts", "shorts", "template-dash2.html")).read()
        t2 = edit(t)
        self.assertNotEqual(t, t2)
        d = tempfile.mkdtemp()
        tp = os.path.join(d, "t.html")
        open(tp, "w").write(t2)
        spec = json.load(open(self.SPEC)); spec["template"] = tp
        sp = os.path.join(d, "spec.json"); json.dump(spec, open(sp, "w"))
        return sp

    def test_current_template_passes(self):
        rc, res, err = self.run_qa(self.SPEC)
        self.assertEqual(rc, 0, (res or {}).get("fails") or err)
        self.assertGreater(res["underlines"], 0)

    def test_dotted_underline_fails(self):
        rc, res, _ = self.run_qa(self.template_variant(lambda t: t.replace("underline solid", "underline dotted")))
        self.assertEqual(rc, 1)
        self.assertTrue(any(f["kind"] == "solid" for f in res["fails"]))

    def test_unpaged_captions_fail_fill_or_clip(self):
        # the pre-PR-98 template drew raw pages with no measured repaging: pages run to 3-4 lines or turn early
        rc, res, _ = self.run_qa(self.template_variant(lambda t: t.replace("PAGES=repage(spec.pages)", "PAGES=spec.pages")))
        self.assertEqual(rc, 1)
        self.assertTrue(any(f["kind"] in ("clipped", "fill") for f in res["fails"]))

    def test_blank_band_under_host_captions_fails(self):
        rc, res, _ = self.run_qa(self.template_variant(lambda t: t.replace("?1148:1076)", "?1148:1190)").replace("==='guest'?1148:1076", "==='guest'?1148:1190")))
        self.assertEqual(rc, 1)
        self.assertTrue(any(f["kind"] == "band" for f in res["fails"]), res["fails"][:3])


if __name__ == "__main__":
    unittest.main()
