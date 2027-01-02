"""The morning page holds the day's three videos, and one made the evening before says so (Max 2027-01-01)."""
import json, os
import pytest
import videos_page as vp


@pytest.fixture
def shop(tmp_path, monkeypatch):
    monkeypatch.setenv("LITMUS_VIDEOS_LEDGER", str(tmp_path / "videos.json"))

    def entry(i, day, series=None, here=True):
        v, c = tmp_path / f"{i}.mp4", tmp_path / f"{i}.jpg"
        v.write_bytes(b"v"); c.write_bytes(b"c")
        if not here:  # staged on a disk that is gone; its own page is in the shared folder
            d = tmp_path / "share" / "tiktok-gap" / f"{day}-x" / "videos-page"; d.mkdir(parents=True, exist_ok=True)
            (d / f"{i}-video.mp4").write_bytes(b"v"); (d / f"{i}-cover.jpg").write_bytes(b"c"); v.unlink(); c.unlink()
        seed = vp.hashlib.sha256(i.encode()).hexdigest()
        hist = [0.0] * 64; hist[int(seed[:6], 16) % 64] = 1.0
        return {"id": i, "title": i, "series": series, "day": day, "status": "staged", "files": {"video": str(v), "cover": str(c)}, "caption_text": "cap",
                "mirror": str(tmp_path / "share" / "runs" / day / i), "ready_at": day, "cover_fp": {"dhash": seed, "hist": hist, "look": "unknown"}}
    return tmp_path, entry


def page(tmp, entries, day, *args):
    json.dump({"version": 1, "entries": entries}, open(tmp / "videos.json", "w"))
    out = str(tmp / "page")
    vp.main(["build", "--day", day, "--out", out])
    return vp.main(["verify", "--day", day, "--out", out, *args]), open(os.path.join(out, "index.html")).read()


def test_the_morning_page_takes_last_nights_video_and_dates_it(shop):
    tmp, entry = shop
    led = [entry("deepdive-cars-20270101", "2027-01-01"), entry("dd30-cars-20270101", "2027-01-01"),
           entry("tiktok-gap-rubio-20261231", "2026-12-31", vp.GAP, here=False), entry("tiktok-gap-old-20261230", "2026-12-30", vp.GAP)]
    code, html = page(tmp, led, "2027-01-01", "--three")
    assert code == 0 and "tiktok-gap-rubio-20261231" in html and "tiktok-gap-old" not in html
    assert html.count("the evening before") == 1 and "Made Thursday, December 31" in html


def test_a_page_short_of_three_is_refused_until_the_reason_is_given(shop, capsys):
    tmp, entry = shop
    led = [entry("deepdive-cars-20270101", "2027-01-01"), entry("dd30-cars-20270101", "2027-01-01")]
    assert page(tmp, led, "2027-01-01", "--three")[0] == 1
    assert "What TikTok left out missing" in capsys.readouterr().out
    assert page(tmp, led, "2027-01-01", "--three", "--missing", "no good story last night")[0] == 0
    assert "TELL MAX" in capsys.readouterr().out
    assert page(tmp, led, "2027-01-01")[0] == 0   # one video at a time still passes


def test_the_evenings_own_video_replaces_last_nights(shop):
    tmp, entry = shop
    led = [entry("tiktok-gap-iran-20270101", "2027-01-01", vp.GAP), entry("tiktok-gap-rubio-20261231", "2026-12-31", vp.GAP)]
    code, html = page(tmp, led, "2027-01-01")
    assert code == 0 and "rubio" not in html and "the evening before" not in html


def test_kinds_by_the_ids_in_use():
    for i, k in (("deepdive-canada-cars-20270101", 0), ("dd30-canada-cars-20270101", 1), ("deepdive-cuba-strikes-20261224-30s", 1), ("deepdive-eisenkot-20261223-dd30", 1), ("tiktok-gap-x-1", 2)):
        assert vp.kind({"id": i}) == vp.THREE[k]
    assert vp.kind({"id": "cantor-v6c"}) is None
