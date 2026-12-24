"""The full Deep Dive video uploads only at an A+ (Max 2026-12-23), and a cut under it still reaches his page with its grade."""
import json, os, subprocess, sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tools")]
import grade  # noqa: E402
import upload_youtube as U  # noqa: E402
import videos_page as vp  # noqa: E402

PKG = {"title": "Daily Deep Dive: Is US aid to Israel over?", "rubric": "deep-dive"}


@pytest.fixture
def cut(tmp_path):
    """make(low={row: score}, **checks) -> a graded final.mp4 in a run folder shaped like the task's."""
    v = tmp_path / "final.mp4"
    v.write_bytes(b"video-bytes")
    (tmp_path / "work").mkdir()

    def make(low=None, edit=None, **checks):
        (tmp_path / "work" / "checks.json").write_text(json.dumps({"fails": [], "longest_frozen": 1.5, "frozen_at": 40.0, **checks}))
        g = {"video_sha256": grade.sha256(v), "rows": {n: {"row": name, "score": (low or {}).get(n, 2), "evidence": f"seen at {n} s: {name}"}
                                                       for n, name in grade.rubric_rows().items()}}
        if edit:
            edit(g)
        (tmp_path / "grade.json").write_text(json.dumps(g))
        return str(v)
    return make


def test_every_rubric_row_is_graded_and_the_total_matches_the_rubric_text():
    rows = grade.rubric_rows()
    assert list(rows) == [str(i) for i in range(1, len(rows) + 1)] and len(rows) >= 30
    assert f"**A+ = {2 * len(rows)}:" in open(grade.RUBRIC, encoding="utf-8").read()


def test_a_plus_uploads(cut):
    assert U.rubric_problems(PKG, cut()) == []


def test_an_a_does_not_upload(cut):
    v = cut({"19": 1})  # 59 of 60: an A, which passed before 12-24
    assert grade.assess(v)["letter"] == "A"
    assert any("needs A+" in b and "row 19" in b for b in U.rubric_problems(PKG, v))


def test_letters(cut):
    low = lambda k: {str(i): 1 for i in range(1, k + 1)}
    assert [grade.assess(cut(low(k)))["letter"] for k in (5, 6, 14, 15)] == ["A", "B", "B", "below B"]
    assert grade.assess(cut({"3": 0}))["letter"] == "below B"


def test_a_deep_dive_title_cannot_declare_its_way_out(cut):
    v = cut({"19": 1})
    for declared in ("headlines", "ad", "long-form", ""):
        assert U.rubric_problems(dict(PKG, rubric=declared), v), declared


def test_only_maxs_words_on_these_bytes_waive_it(cut):
    v = cut({"19": 1})
    w = {"quote": "This one's good, put it up", "by": "Max", "video_sha256": grade.sha256(v)}
    assert U.rubric_problems(dict(PKG, rubric_waiver=w), v) == []
    assert U.rubric_problems(dict(PKG, rubric_waiver=dict(w, by="Claude")), v)
    assert U.rubric_problems(dict(PKG, rubric_waiver=dict(w, video_sha256="0" * 64)), v)


@pytest.mark.parametrize("edit, says", [
    (lambda g: g.update(video_sha256="0" * 64), "different file"),
    (lambda g: g["rows"].pop("30"), "row 30"),
    (lambda g: g["rows"]["4"].update(score=None), "row 4"),
    (lambda g: g["rows"]["4"].update(score=True), "row 4"),
    (lambda g: g["rows"]["4"].update(evidence="ok"), "no evidence"),
    (lambda g: g["rows"]["4"].update(evidence=g["rows"]["3"]["evidence"]), "same evidence"),
    (lambda g: g.update(rows=[]), "not readable"),
])
def test_an_unfinished_or_stale_grade_is_no_grade(cut, edit, says):
    v = cut(edit=edit)
    assert any(says in b for b in U.rubric_problems(PKG, v))
    assert grade.label(v) == "Not graded yet"


def test_the_measurement_outranks_the_reviewer(cut):
    assert any("row 12" in b and "2.93" in b for b in grade.problems(cut(longest_frozen=2.93)))
    assert any("own checks failed" in b for b in grade.problems(cut(fails=["sparse screen"])))


def test_no_checks_no_grade(cut, tmp_path):
    v = cut()
    os.remove(tmp_path / "work" / "checks.json")
    assert any("checks.json" in b for b in grade.problems(v))


def test_new_then_check_from_the_command_line(cut, tmp_path):
    run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, "grade.py"), *a], capture_output=True, text=True)
    v = cut({"19": 1})
    r = run("check", v)
    assert r.returncode == 1 and r.stdout.startswith("ALERT Deep Dive video: full video graded A (59 of 60)")
    open(v, "wb").write(b"re-rendered")
    assert run("check", v).returncode == 2
    assert run("new", v).returncode == 0 and run("check", v).returncode == 2  # blank rows are not a grade
    assert len(list(tmp_path.glob("grade*.json"))) == 2  # the earlier cut's grade is kept
    assert run("new", v).returncode != 0  # never wipes the grade in progress
    assert run("check", cut()).returncode == 0


def test_a_cut_under_a_plus_still_goes_on_the_page_with_its_grade(cut, tmp_path, monkeypatch):
    from PIL import Image
    monkeypatch.setenv("LITMUS_VIDEOS_LEDGER", str(tmp_path / "videos.json"))
    monkeypatch.setenv("LITMUS_RUN_MIRROR", str(tmp_path / "mirror"))
    v = cut({"19": 1})
    Image.effect_noise((108, 144), 80).convert("RGB").save(tmp_path / "cover.jpg")
    (tmp_path / "caption.txt").write_text("caption")
    run = tmp_path / "run"; run.mkdir(); (run / "production.json").write_text("{}")
    a = ["--id", "dd", "--title", PKG["title"], "--video", v, "--cover", str(tmp_path / "cover.jpg"), "--caption-file", str(tmp_path / "caption.txt"),
         "--run-dir", str(run), "--day", "2026-12-24"]
    assert vp.main(["stage", *a]) == 0
    out = str(tmp_path / "page")
    vp.main(["build", "--day", "2026-12-24", "--out", out])
    page = open(os.path.join(out, "index.html")).read()
    assert "Grade A (59 of 60), not the A+ you asked for" in page and "Humor" in page
    assert vp.main(["verify", "--day", "2026-12-24", "--out", out]) == 0
