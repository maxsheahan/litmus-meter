"""The "What TikTok left out" workflow: the count, the gate before the render, and the clip timing. No network."""
import copy, json, os, sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import gap_build as B  # noqa: E402
import gap_gate as G  # noqa: E402
import tiktok_count as C  # noqa: E402

EX = os.path.join(HERE, "examples", "2026-12-23-trump-accounts")


def vid(day_ts, n=1):
    return str((day_ts << 32) + n)


@pytest.fixture
def run(tmp_path):
    """The worked example with a text file for each row, as `tiktok_count.py read` leaves it."""
    g, c = json.load(open(os.path.join(EX, "gap.json"))), C.load(EX)
    (tmp_path / "texts").mkdir()
    for r in c["rows"]:
        (tmp_path / "texts" / f"{r['id']}.txt").write_text("SAID (captions): claim your account today. " + (r["quote"] or "") + " " + r.get("claim_quote", ""))
    return g, c, str(tmp_path)


def test_the_worked_example_passes(run):
    assert G.errors(*run) == []
    t = C.tally(run[1])
    assert (t["n"], t["of"], t["later"]) == (0, 10, {"rank": 11, "name": "Noticias Telemundo"})


def test_creators_are_not_named_and_outlets_are(run):
    assert [t["name"] for t in C.tally(run[1])["tiles"]].count("Creator") == 2
    assert "patrioticpeach" not in B.note(run[0], run[1])
    assert B.note(run[0], run[1]).endswith("No. 11, Noticias Telemundo, did say it: up to $6,000.")


def test_merge_ranks_dedupes_and_asks_about_untagged_popular_posts():
    day = 1797900000
    row = lambda i, acc, v, d, via: {"id": vid(day, i), "account": acc, "views": v, "desc": d, "via": via}
    rows = [row(1, "nbcnews", 500, "Trump Accounts explained", "account"), row(1, "nbcnews", 510, "Trump Accounts explained", "topic page"),
            row(2, "someone", 900, "kindergarten financial literacy", "topic page"), row(3, "cnn", 800, "the weather this weekend", "account"),
            row(4, "someone2", 600, "claim it #trumpaccounts", "topic page"), {**row(5, "x", 9999, "trump account", "topic page"), "id": vid(day - 9 * 86400)}]
    top, check = C.merge(rows, C.accounts(), day - 86400, day + 86400, ["trump account"])
    assert [(r["name"], r["views"]) for r in top] == [("Creator", 600), ("NBC News", 510)]
    assert [r["account"] for r in check] == ["someone"]            # the 12-23 miss: No. 4 had no word of the story in its description
    assert top[1]["via"] == ["account", "topic page"]


def test_a_popular_post_that_names_nothing_is_asked_about():
    day = 1797900000                                   # 12-29: Aaron Parnas, "12/28", 2.1 million views, dropped in silence
    row = lambda i, acc, v, d, via="account": {"id": vid(day, i), "account": acc, "views": v, "desc": d, "via": via}
    rows = [row(1, "nbcnews", 500, "Trump Accounts explained"), row(2, "aaronparnas1", 900, "12/28 #news @x"), row(3, "cnn", 800, "the weather this weekend"),
            {**row(1, "nbcnews", 400, "Trump Accounts explained"), "via": ["account", "topic page"]}]   # as an earlier find saved it
    top, check = C.merge(rows, C.accounts(), day - 86400, day + 86400, ["trump account"])
    assert [r["account"] for r in check] == ["aaronparnas1"] and [(r["views"], r["via"]) for r in top] == [(500, ["account", "topic page"])]


def test_a_quote_max_turned_down_is_refused(run):
    g, c, base = run
    g["scenes"][0]["doc"] = {"card": True, "quote": "Did we find a statement, somewhere along the line they will be attacking? No."}
    assert any("turned this quote down" in x for x in G.errors(g, c, base))


def test_a_post_that_names_nothing_is_settled_by_its_captions(monkeypatch):
    def fake(cmd, timeout=90):
        if "/1" in cmd[-1]:
            open(cmd[cmd.index("-o") + 1].replace("%(ext)s", "eng-US.vtt"), "w").write("WEBVTT\n\n00:00 --> 00:01\nthe offensive weapons in Cuba\n")
    monkeypatch.setattr(C, "run", fake)
    r = {"account": "x", "id": "1"}
    assert C.heard(r, ["offensive weapons"]) is True and C.heard(r, ["farm bill"]) is False and C.heard({**r, "id": "2"}, ["farm bill"]) is None


def test_a_late_big_word_is_said():
    l = {"start": 4.0, "words": [["It", 4.0, 4.1], ["grows", 4.2, 4.5], ["fifty-eight", 7.0, 7.5]], "scene": {"big_at": "fifty"}}
    assert B.hole(l) == 3.0 and B.hole({**l, "scene": {}}) == 0


def test_the_caption_may_quote_the_missing_fact(run):
    g, c, base = run
    t = g["caption"]["text"]
    g["caption"]["text"] = t + ' "' + " ".join(g["missing"]["quote"].split()[:5]) + '"'
    assert G.errors(g, c, base) == []
    g["caption"]["text"] = t + ' "words from nowhere at all"'
    assert any("missing.quote" in x for x in G.errors(g, c, base))


def test_the_fact_is_found_as_a_whole_number():
    assert C.has_fact("grows to $5,800 by 18", ["5,800"]) and not C.has_fact("costs $15,800 or 5,8001", ["5,800"])


@pytest.mark.parametrize("change, says", [
    (lambda g, c: c["rows"][2].update(says=None), '"says" is not filled in'),
    (lambda g, c: c["rows"][2].update(says=True, quote="words it never said"), "not word for word"),
    (lambda g, c: c["rows"][2].update(hit=["5,800"]), 'give "why_not"'),
    (lambda g, c: c["rows"][2]["read"].update(screen=False), "on-screen text was not read"),
    (lambda g, c: c.update(check=[{"id": "1", "account": "patrioticpeach", "views": 855400}]), "would make the top 10"),
    (lambda g, c: g["missing"].update(condition=""), "missing.condition is empty"),
    (lambda g, c: g["missing"].update(url="https://www.tiktok.com/@x/video/1"), "primary source"),
    (lambda g, c: g["hook"].update(big="HOW MUCH?"), "from the first frame"),
    (lambda g, c: g["hook"].update(below=""), "must carry missing.condition"),
    (lambda g, c: g["hook"].update(top="Trump: “millions”"), "not in clip.said"),
    (lambda g, c: g["scenes"][2].update(line="We read ten TikToks. None gave it."), "we found"),
    (lambda g, c: g["scenes"][2].update(line="We read the ten most-viewed TikToks we found. Nobody told you."), "claims more"),
    (lambda g, c: g["scenes"].pop(), "the question last"),
    (lambda g, c: g["caption"].update(text="Trump on accounts. litmusreport.com"), "speaker"),
    (lambda g, c: g["cover"].pop("missing"), "cover"),
])
def test_the_gate_refuses(run, change, says):
    g, c, base = copy.deepcopy(run[0]), copy.deepcopy(run[1]), run[2]
    change(g, c)
    assert any(says in x for x in G.errors(g, c, base)), G.errors(g, c, base)


def wider(g, c):
    """12-26, food stamps: nine of the ten were about the farm bill or food stamps in general, one about the order."""
    c.update(claim="Trump's food stamp fraud order", covers="the farm bill and food stamps")
    for r in c["rows"][1:10]:
        r.pop("claim_quote"); r.update(on_claim=False, about="the farm bill signing")
    g["scenes"][2]["line"] = "We read the ten most-viewed TikToks we found on the farm bill and food stamps. None did."
    g["caption"]["text"] = g["caption"]["text"].replace("TikToks we found", "TikToks we found on the farm bill and food stamps")


def test_ten_on_a_wider_story_pass_when_the_script_says_so(run):
    g, c, base = run
    wider(g, c)
    assert G.errors(g, c, base) == []
    assert "we found on the farm bill and food stamps, " in B.note(g, c) and "1 of the 10 is about Trump's food stamp fraud order." in B.note(g, c)


@pytest.mark.parametrize("change, says", [
    (lambda g, c: g["scenes"][2].update(line="We read the ten most-viewed TikToks we found on this. None told you that."), 'the tally says "on this"'),
    (lambda g, c: g["scenes"][2].update(line="We read the ten most-viewed TikToks we found. None told you that."), "the tally line must say what the ten cover"),
    (lambda g, c: g["scenes"][2].update(text="said it about this"), 'the tally says "about this"'),
    (lambda g, c: g["caption"].update(text=g["caption"]["text"].replace(" on the farm bill and food stamps", "")), "the caption must say what the ten cover"),
    (lambda g, c: c.pop("covers"), "only 1 of the 10 are on the claim"),
    (lambda g, c: c.pop("claim"), '"claim" is empty'),
    (lambda g, c: c["rows"][3].pop("on_claim"), '"on_claim" is not filled in'),
    (lambda g, c: c["rows"][3].pop("about"), 'say what it is "about"'),
    (lambda g, c: c["rows"][0].update(claim_quote="words it never said"), '"claim_quote" is not word for word'),
    (lambda g, c: c["rows"][0].update(on_claim=False, about="the farm bill"), "none of the 10 is about the claim"),
])
def test_the_words_never_claim_more_than_the_ten_cover(run, change, says):
    g, c, base = run
    wider(g, c); change(g, c)
    assert any(says in x for x in G.errors(g, c, base)), G.errors(g, c, base)


def test_on_this_is_fine_when_all_ten_are(run):
    g, c, base = run
    g["scenes"][2]["line"] = "We read the ten most-viewed TikToks we found on this. None gave you the fifty-eight hundred."
    assert G.errors(g, c, base) == []


def test_a_fact_most_of_them_gave_is_not_left_out(run):
    g, c, base = run
    for r in c["rows"][:4]:
        r.update(says=True, quote="claim your account today")
    assert any("did not leave it out" in x for x in G.errors(g, c, base))


def test_no_render_before_max_has_seen_the_script(run, monkeypatch, tmp_path):
    g, c, base = run
    del g["script_ok"]
    json.dump(g, open(os.path.join(base, "gap.json"), "w")); C.save(base, c)
    monkeypatch.setattr(sys, "argv", ["gap_build.py", "run", os.path.join(base, "gap.json"), "--out", str(tmp_path / "out")])
    with pytest.raises(SystemExit, match="has not seen this script"):
        B.main()


def nightly(g):
    g.pop("script_ok", None); g.update(held=True, date="2026-12-30", slug="some-story")


def test_a_nightly_video_needs_most_of_the_ten_on_the_claim(run, monkeypatch, tmp_path):
    monkeypatch.setenv("LITMUS_GAP_DONE", str(tmp_path / "none"))
    g, c, base = run
    nightly(g)
    assert G.errors(g, c, base) == []
    wider(g, c)
    assert any("only 1 of the 10 are about the claim itself" in x for x in G.errors(g, c, base))
    g["script_ok"] = "yes, Max 5:10 PM"        # a thin count he has read and approved still builds
    assert G.errors(g, c, base) == []


@pytest.mark.parametrize("date, slug, change, says", [
    ("2026-12-23", "trump-accounts", {}, "the same story as"),
    ("2026-12-23", "trump-accounts", {"topic": "Another name for it"}, "the same claim as"),
    ("2026-12-01", "trump-accounts", {}, None),
    ("2026-12-30", "other", {"topic": "x", "claim": "y"}, "tonight already has a video"),
    ("2026-12-30", "some-story", {}, None),   # tonight's own folder, built again
])
def test_a_nightly_video_never_repeats_a_story(run, monkeypatch, tmp_path, date, slug, change, says):
    g, c, base = run
    nightly(g)
    d = tmp_path / "done" / f"{date}-{slug}"; d.mkdir(parents=True)
    json.dump({**g, "date": date, "missing": {}}, open(d / "gap.json", "w")); C.save(str(d), {**c, **change}); (d / "cut-1080.mp4").write_bytes(b"x")
    monkeypatch.setenv("LITMUS_GAP_DONE", str(tmp_path / "done"))
    bad = G.errors(g, c, base)
    assert any(says in x for x in bad) if says else bad == []


def test_clip_words_take_their_times_from_what_is_heard():
    heard = [("It'll", 0.0, .2), ("be", .24, .3), ("worth", .36, .5), ("hundreds", .56, 1.0), ("a", 1.02, 1.3), ("thousands", 1.38, 1.7), ("older.", 3.06, 3.4)]
    w = B.place("It'll be worth hundreds of thousands older.", heard, 3.5)
    assert [x[0] for x in w][4] == "of" and .56 < w[4][1] < 1.38 and w[-1][1] == 3.06
    with pytest.raises(SystemExit, match="end of clip.said"):
        B.place("It'll be worth hundreds of thousands to you.", heard[:-1], 2.0)
    with pytest.raises(SystemExit, match="does not say"):
        B.place("Something else was said by another person entirely today.", heard, 3.5)


def test_every_account_line_is_well_formed():
    a = C.accounts()
    assert len(a) > 100 and all(v["kind"] in ("outlet", "official", "commentator") and v["name"] for v in a.values())


def test_numbers_do_not_count_as_words_not_heard():
    assert B.plain_words("grows to about fifty-eight hundred by eighteen.") == B.plain_words("grows to about $5,800 by 18.") == ["grows", "to", "about", "by"]


def test_an_opener_nobody_can_hear_is_refused(monkeypatch):
    """2027-01-01: "heard 92%" passed a video whose first words, the speaker's, came out as other words. Heard texts are the real ones."""
    said = "They're really misbehaving. Nothing, nothing imminent, but Iran is misbehaving."
    tape = lambda *texts: monkeypatch.setattr(B, "hear", lambda *a, t=iter(texts): [(w, 0, 0) for w in next(t).split()])
    tape("I don't like misbehaving Mr. President Nothing imminent but Iran is misbehaving", "[BLANK_AUDIO]", "A day later, American forces struck.")
    assert B.opener_heard(said, "x.mp4", 5.8)[0] < B.OPENER_HEARD
    tape("we don't want dominion, we don't want domination, we don't even look to interfere", "We don't want dominion, we don't want domination. We're not even looking to interfere.")
    assert B.opener_heard("We don't want dominion. We don't want domination. We're not even looking to interfere.", "x.mp4", 5)[0] == 1


def test_the_cover_is_compared_before_the_render(monkeypatch, tmp_path):
    """2027-01-01: the finished video's cover was refused at staging, after the render."""
    import json
    import cover_gate
    from PIL import Image
    jpg = tmp_path / "c.jpg"; Image.effect_noise((1080, 1440), 90).convert("RGB").save(jpg)
    monkeypatch.setenv("LITMUS_VIDEOS_LEDGER", str(tmp_path / "videos.json"))
    g = {"date": "2027-01-01", "slug": "iran"}
    assert B.cover_look(g, str(jpg)) == []
    old = dict(cover_gate.fingerprint(str(jpg)), id="tiktok-gap-cuba-20261229", day="2026-12-29")
    json.dump({"entries": [], "covers": [old]}, open(tmp_path / "videos.json", "w"))
    assert "tiktok-gap-cuba-20261229" in B.cover_look(g, str(jpg))[0]
    json.dump({"entries": [], "covers": [dict(old, id="tiktok-gap-iran-20270101")]}, open(tmp_path / "videos.json", "w"))
    assert B.cover_look(g, str(jpg)) == []   # its own earlier try
