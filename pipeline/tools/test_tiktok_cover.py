"""The one TikTok cover (Max 2026-12-21: "wildly inconsistently sized"; TikTok's cover editor is 3:4)."""
import json, os, sys

import pytest
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiktok_cover as tc  # noqa: E402

HAS_FONTS = any(os.path.isfile(os.path.join(d, "Inter-ExtraBold.otf")) for d in tc.FONT_DIRS)
needs_fonts = pytest.mark.skipif(not HAS_FONTS, reason="Inter fonts not installed (apt fonts-inter)")


def fake_cover(path, **over):
    """An on-spec 1080x1440 cover and its stamp, without fonts (for gates that only need a valid cover)."""
    path = str(path)
    im = Image.new("RGB", (tc.W, tc.H), tc.INK)
    d = ImageDraw.Draw(im)
    d.ellipse([400, 120, 680, 520], fill=(200, 160, 130))
    d.rectangle([70, 950, 600, 990], fill=tc.ORANGE)
    im.save(path, quality=92)
    st = {"spec": tc.SPEC, "size": [tc.W, tc.H], "face": {"h": tc.FACE_H, "top": tc.FACE_TOP, "cx": tc.FACE_CX, "scale": 0.4},
          "name_px": tc.NAME_PX, "quote_px": 96, "quote_lines": 1, "question_px": tc.QUESTION_PX, "question_lines": 1,
          "boxes": {"name": [70, 955, 600, 990], "quote": [70, 1015, 600, 1119], "question": [70, 1147, 800, 1197]},
          "text": {"name": "PETE HEGSETH · ON X", "quote": "\u201cWake up.\u201d", "question": "Who dropped Easter in Minnesota?"},
          "story": {"who": ["Hegseth"], "what": ["Easter"]},
          "dhash": tc.dhash(Image.open(path).convert("RGB"))}
    st.update(over)
    json.dump(st, open(path + ".stamp.json", "w"))
    return path


def portrait(path, w=1200, h=1500):
    im = Image.new("RGB", (w, h), (40, 60, 90))
    ImageDraw.Draw(im).ellipse([w // 2 - 200, 150, w // 2 + 200, 650], fill=(210, 170, 140))
    im.save(path)


def cfg(tmp_path, **over):
    portrait(tmp_path / "face.jpg")
    d = {"photo": "face.jpg", "face": {"cx": 600, "top": 150, "chin": 650}, "name": "Pete Hegseth", "source": "On X",
         "quote": "Wake up.", "said": "Wake up.", "question": "Who dropped Easter in Minnesota?",
         "story": {"who": ["Hegseth"], "what": ["Easter", "Minnesota"]}}
    d.update(over)
    p = tmp_path / "cover.json"
    p.write_text(json.dumps(d))
    return str(p)


def test_on_spec_fake_passes(tmp_path):
    assert tc.check(fake_cover(tmp_path / "c.jpg")) == []


def test_nine_by_sixteen_cover_fails(tmp_path):
    # anti-pattern: Easter cover-face.jpg, Cuba, Melania (1080x1920, letterboxed by TikTok's cover editor)
    p = str(tmp_path / "c.jpg")
    Image.new("RGB", (1080, 1920)).save(p)
    e = tc.check(p)
    assert any("1080x1440" in x and "9:16" in x for x in e)


def test_hand_made_cover_without_stamp_fails(tmp_path):
    # anti-pattern: the graveyard headline card was drawn by hand (cover.html), no face
    p = str(tmp_path / "c.jpg")
    Image.new("RGB", (1080, 1440)).save(p)
    assert any("no stamp" in x for x in tc.check(p))


def test_edited_after_render_fails(tmp_path):
    p = fake_cover(tmp_path / "c.jpg")
    im = Image.open(p)
    ImageDraw.Draw(im).rectangle([0, 0, 1080, 700], fill=(255, 255, 255))
    im.save(p)
    assert any("don't match the stamp" in x for x in tc.check(p))


def test_face_size_or_text_size_off_spec_fails(tmp_path):
    assert any("face" in x for x in tc.check(fake_cover(tmp_path / "a.jpg", face={"h": 700, "top": 40, "cx": 540})))
    assert any("name line" in x for x in tc.check(fake_cover(tmp_path / "b.jpg", name_px=60)))
    assert any("quote must be" in x for x in tc.check(fake_cover(tmp_path / "c.jpg", quote_px=130)))
    assert any("box" in x for x in tc.check(fake_cover(tmp_path / "d.jpg", boxes={"name": [70, 955, 1070, 990], "quote": [70, 1015, 600, 1119], "question": [70, 1147, 800, 1197]})))


def test_input_errors():
    assert "photo missing" in tc.errors_in({"name": "a", "source": "b", "quote": "q", "question": "q?"})
    assert tc.errors_in({"photo": "x", "name": "a", "source": "b", "quote": "q", "said": "q", "question": "q?",
                         "story": {"who": ["a"], "what": ["q"]}}) == []  # face is optional (detector)
    assert any("quote marks" in x for x in tc.errors_in({"photo": "x", "face": {"cx": 1, "top": 1, "chin": 100}, "name": "a", "source": "b", "quote": '"Wake up."', "question": "q?"}))
    assert any("end with ?" in x for x in tc.errors_in({"photo": "x", "face": {"cx": 1, "top": 1, "chin": 100}, "name": "a", "source": "b", "quote": "q", "question": "q"}))
    assert tc.errors_in({"photo": "x", "name": "a", "source": "b", "quote": "", "question": "", "story": {"who": ["a"], "what": ["b"]}}) == ["quote missing", "question missing"]
    assert any("said" in x for x in tc.errors_in({"photo": "x", "name": "a", "source": "b", "quote": "q", "question": "q?"}))


@needs_fonts
def test_render_is_on_spec_and_fixed(tmp_path):
    out = str(tmp_path / "tiktok-cover.jpg")
    assert tc.render(cfg(tmp_path), out) == []
    assert Image.open(out).size == (1080, 1440)
    assert tc.check(out) == []
    st = json.load(open(out + ".stamp.json"))
    assert st["face"]["h"] == tc.FACE_H and st["name_px"] == tc.NAME_PX and st["question_px"] == tc.QUESTION_PX


@needs_fonts
def test_long_quote_shrinks_within_limits_and_too_long_fails(tmp_path):
    out = str(tmp_path / "c.jpg")
    q = "...in THE TRUMP GRAVEYARD, and will stay there for all of ETERNITY!"
    assert tc.render(cfg(tmp_path, quote=q, said="and are now in THE TRUMP GRAVEYARD, and will stay there for all of ETERNITY!"), out) == []
    assert tc.QUOTE_MIN <= json.load(open(out + ".stamp.json"))["quote_px"] < tc.QUOTE_MAX
    e = tc.render(cfg(tmp_path, quote="word " * 60, said="word " * 60), str(tmp_path / "d.jpg"))
    assert any("doesn't fit" in x for x in e)


@needs_fonts
def test_narrow_photo_fails(tmp_path):
    portrait(tmp_path / "narrow.jpg", w=300, h=1500)
    e = tc.render(cfg(tmp_path, photo="narrow.jpg", face={"cx": 150, "top": 150, "chin": 650}), str(tmp_path / "c.jpg"))
    # portrait() above rewrote face.jpg only; narrow.jpg is 300 wide: at face 400 px it is 240 px of 1080
    assert any("wider frame" in x for x in e)


def test_production_derives_from_cold_open(tmp_path):
    (tmp_path / "p.jpg").write_bytes(b"x")
    prod = {"title": {"lines": ["Trump and Cuba:", "war,", "or a deal?"]},
            "cold_open": {"still": "p.jpg", "quote": "there are some\nthat are going\nto topple.", "label": "Donald Trump, Dec. 18", "source": "as quoted by ABC News"}}
    p = tmp_path / "production.json"
    p.write_text(json.dumps(prod))
    d = tc.from_production(str(p))
    assert d["name"] == "Donald Trump" and d["source"] == "via ABC News" and d["quote"] == "there are some that are going to topple."
    assert d["question"] == "Trump and Cuba: war, or a deal?" and d["photo"] == str(tmp_path / "p.jpg")
    prod["tiktok_cover"] = {"question": "War, or a deal?", "source": "Dec. 18"}
    p.write_text(json.dumps(prod))
    d = tc.from_production(str(p))
    assert d["question"] == "War, or a deal?" and d["source"] == "Dec. 18"
    prod["title"] = {"lines": ["Trump and Cuba"]}; prod.pop("tiktok_cover")
    p.write_text(json.dumps(prod))
    assert "question missing" in tc.errors_in(tc.from_production(str(p)))


def test_auto_face_finds_none_on_a_blank_frame():
    pytest.importorskip("cv2")
    assert tc.auto_face(Image.new("RGB", (800, 1000), (40, 40, 40))) is None


def test_deep_dive_tag(tmp_path):
    (tmp_path / "p.jpg").write_bytes(b"x")
    prod = {"title": {"lines": ["War, or a deal?"]}, "cold_open": {"still": "p.jpg", "quote": "q", "label": "A B, Dec. 18", "source": "Fox"}}
    (tmp_path / "production.json").write_text(json.dumps(prod))
    assert tc.from_production(str(tmp_path / "production.json"))["tag"] == "Daily Deep Dive"   # Max 12-21 picked option A
    assert any("tag must be" in x for x in tc.errors_in({"photo": "x", "name": "a", "source": "b", "quote": "q", "said": "q", "question": "q?", "tag": "Breaking"}))
    assert any("tag" in x for x in tc.check(fake_cover(tmp_path / "c.jpg", tag="Daily Deep Dive", boxes={"tag": [70, 200, 400, 258], "name": [70, 955, 600, 990], "quote": [70, 1015, 600, 1119], "question": [70, 1147, 800, 1197]})))


@needs_fonts
def test_render_with_tag_is_on_spec(tmp_path):
    out = str(tmp_path / "t.jpg")
    assert tc.render(cfg(tmp_path, tag="Daily Deep Dive"), out) == []
    assert tc.check(out) == [] and json.load(open(out + ".stamp.json"))["tag"] == "Daily Deep Dive"


def test_verbatim_quotes():
    # 12-21 split mock-up printed "some are going to topple"; Trump said "there are some that are going to topple"
    said = "there are some that are going to topple."
    assert tc.verbatim_errors("some are going to topple", said)
    assert tc.verbatim_errors("\u2026going to topple", said) == []
    assert tc.verbatim_errors("there are some\u2026going to topple", said) == []
    assert tc.verbatim_errors("Wake up.", "Wake up.") == []


def test_alt_layout_inputs():
    assert any("two of" in x for x in tc.errors_in({"layout": "split", "sides": [], "question": "War?"}))
    side = {"photo": "a.jpg", "name": "Trump", "quote": "some are going to topple", "said": "there are some that are going to topple."}
    assert any("word for word" in x for x in tc.errors_in({"layout": "split", "sides": [side, side], "question": "War, or a deal?"}))
    n = {"layout": "number", "count": {"n": 3, "of": 30}, "count_text": "Only 4 of 30 reports", "line": "x", "faces": [{"photo": "a", "name": "A"}]}
    assert any("count_text" in x for x in tc.errors_in(n))
    assert any("layout must be" in x for x in tc.errors_in({"layout": "collage"}))


FACE = {"cx": 600, "top": 150, "chin": 650}


@needs_fonts
def test_three_layouts_render_on_spec_and_do_not_repeat(tmp_path):
    portrait(tmp_path / "a.jpg", w=1600, h=2000)
    portrait(tmp_path / "b.jpg", w=1600, h=2000)
    F_ = {"cx": 800, "top": 150, "chin": 650}
    covers = {
        "split": {"layout": "split", "question": "War, or a deal?", "story": {"who": ["Trump", "D\u00edaz-Canel"], "what": ["topple"]}, "sides": [
            {"photo": "a.jpg", "face": F_, "name": "Trump", "quote": "\u2026going to topple", "said": "there are some that are going to topple."},
            {"photo": "b.jpg", "face": F_, "name": "D\u00edaz-Canel", "quote": "hell on earth for any invader", "said": "hell on earth for any invader."}]},
        "quote": {"layout": "quote", "story": {"who": ["D\u00edaz-Canel"], "what": ["invader"]}, "photo": "b.jpg", "face": F_, "name": "Miguel D\u00edaz-Canel", "role": "Cuba's president, Dec. 19",
                  "quote": "hell on earth for any invader", "said": "hell on earth for any invader."},
        "number": {"layout": "number", "story": {"who": ["Trump"], "what": ["Cuba", "prisoners"]}, "count": {"n": 3, "of": 30}, "count_text": "Only 3 of 30 reports mention the release of the prisoners",
                   "line": "reports mention that Cuba pardoned 709 prisoners.", "faces": [{"photo": "a.jpg", "face": F_, "name": "Trump"}]},
    }
    outs = {}
    for k, d in covers.items():
        p = tmp_path / f"{k}.json"
        p.write_text(json.dumps(d))
        outs[k] = str(tmp_path / f"{k}.jpg")
        assert tc.render(str(p), outs[k]) == [], k
        assert Image.open(outs[k]).size == (1080, 1440) and tc.check(outs[k]) == [], k
    assert tc.check(outs["split"], recent=[outs["quote"], outs["number"]]) == []
    assert any("repeats" in x for x in tc.check(outs["split"], recent=[outs["quote"], outs["split"]]))
    assert any("last two" in x for x in tc.check(outs["quote"], recent_layouts=["number", "quote", "house"]))


def test_ledger_records_newest_first(tmp_path):
    led = str(tmp_path / "l.json")
    a, b = fake_cover(tmp_path / "a.jpg"), fake_cover(tmp_path / "b.jpg", layout="split")
    tc.record(a, "a", "2026-12-21T10:00", led)
    tc.record(b, "b", "2026-12-21T12:00", led)
    assert tc.ledger_layouts(led) == ["split", "house"]


def test_full_deep_dive_cover_leads_with_the_count(tmp_path):
    # Max 12-22: "I need markedly different covers for my short deep dive and my long deep dive on TikTok."
    prod = {"title": {"lines": ["Red Cross", "building to", "Trump library?"]}, "played_down": {"n": 7, "of": 18},
            "cold_open": {"quote": "They're basically stealing this building.", "label": "Rep. Rosa DeLauro, Dec. 21"},
            "tiktok_cover": {"source": "MS NOW"},
            "thumbnail": {"faces": [{"photo": "t.jpg", "name": "Donald Trump"}, {"photo": "d.jpg", "name": "Rosa DeLauro"}]}}
    p = tmp_path / "production.json"
    p.write_text(json.dumps(prod))
    d = tc.from_production(str(p))
    assert d["layout"] == "number" and d["tag"] == "Daily Deep Dive" and d["count"] == {"n": 7, "of": 18}
    assert "7 of 18" in d["count_text"] and d["line"].endswith("Red Cross building to Trump library?")
    assert [f["name"] for f in d["faces"]] == ["Trump", "DeLauro"] and d["faces"][0]["photo"] == str(tmp_path / "t.jpg")
    assert tc.alt_errors(d) == []
    prod["tiktok_cover"] = {"layout": "quote"}
    p.write_text(json.dumps(prod))
    assert tc.from_production(str(p)).get("layout") == "quote"


def test_pair_must_differ(tmp_path):
    a = fake_cover(tmp_path / "a.jpg", text={"quote": "They're basically stealing this building."})
    b = fake_cover(tmp_path / "b.jpg", text={"quote": "They're basically stealing this building."})
    e = tc.pair_errors(a, b)
    assert any("both 'house'" in x for x in e) and any("same quote" in x for x in e)
    n = fake_cover(tmp_path / "n.jpg", layout="number", text={"count": {"n": 7, "of": 18}})
    assert tc.pair_errors(n, b) == []


@needs_fonts
def test_tag_on_an_alt_layout(tmp_path):
    portrait(tmp_path / "a.jpg", w=1600, h=2000)
    d = {"layout": "number", "tag": "Daily Deep Dive", "count": {"n": 7, "of": 18}, "count_text": "7 of 18 reports played something down.",
         "line": "reports played down the Red Cross sale.", "story": {"who": ["Trump"], "what": ["Red Cross"]}, "faces": [{"photo": "a.jpg", "face": {"cx": 800, "top": 150, "chin": 650}, "name": "Trump"}]}
    p = tmp_path / "n.json"
    p.write_text(json.dumps(d))
    out = str(tmp_path / "n.jpg")
    assert tc.render(str(p), out) == [] and tc.check(out) == []
    st = json.load(open(out + ".stamp.json"))
    assert st["tag"] == "Daily Deep Dive" and st["boxes"]["tag"][2] == tc.X1
    d["tag"] = "Breaking"
    p.write_text(json.dumps(d))
    assert tc.render(str(p), out) != []


def test_rubric_fails_the_teaser_cover_and_passes_a_plain_one():
    # Max 12-22: "It doesn't mention the Red Cross, doesn't mention Trump, doesn't mention his library. It just says,
    # what does your feed tell you?" (draft-v3 cover: quote layout, "Did your feed tell you?", "The other number")
    bad = {"layout": "quote", "text": {"name": "The other number", "role": "Only 1 of the top 10 told you",
                                       "quote": "Did your feed tell you?"},
           "story": {"who": ["Trump"], "what": ["Red Cross", "library"]}}
    e = tc.rubric(bad)
    assert any(x.startswith("R1") for x in e) and any(x.startswith("R3") for x in e) and any(x.startswith("R4") for x in e)
    good = {"layout": "split", "text": {"question": "Trump's library is buying the Red Cross building", "sub": "What 9 of 10 top TikToks left out",
                                        "sides": [{"name": "Trump", "quote": ""}, {"name": "Red Cross HQ", "quote": "", "kind": "place"}]},
            "story": {"who": ["Trump"], "what": ["Red Cross", "library"]}}
    assert tc.rubric(good) == []
    named_only = dict(good, story={"who": ["Trump", "DeLauro"], "what": ["Red Cross"]})
    assert any("R1" in x for x in tc.rubric(named_only))
    place_label = dict(good, story={"who": ["Cross"], "what": ["Red Cross"]})
    assert any(x.startswith("R2") for x in tc.rubric(place_label))
    assert "no story" in tc.rubric({"layout": "house", "text": {}})[0]


@needs_fonts
def test_quick_cover_in_one_command(tmp_path, monkeypatch):
    portrait(tmp_path / "a.jpg", w=1600, h=2000)
    monkeypatch.setattr(tc, "auto_face", lambda im: {"cx": 800, "top": 150, "chin": 650})
    Image.new("RGB", (1280, 996), (200, 200, 210)).save(tmp_path / "b.jpg")
    out = str(tmp_path / "q.jpg")
    assert tc.main(["quick", out, "--headline", "Trump's library is buying the Red Cross building", "--who", "Trump",
                    "--photo", str(tmp_path / "a.jpg"), "--picture", str(tmp_path / "b.jpg"), "--picture-name", "Red Cross HQ",
                    "--what", "Red Cross", "--what", "library", "--sub", "What 9 of 10 top TikToks left out"]) == 0
    assert tc.check(out) == []
