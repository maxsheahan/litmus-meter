"""Tests for social_text.py and caption_txt digit tags (Massie Short lessons 16 and 17, 2026-12-19).
Run: python3 -m pytest pipeline/tools/test_social_text.py"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "shorts"))
import social_text as S
import caption_txt

OK = 'Massie asks Melania: "Where is the money"\n2 of 3 claims played up.\nhttps://litmusreport.com/'


def test_clean_text_passes():
    assert S.check(OK, 'Massie asks Von about "the money"') == []


def test_digit_hashtag_is_refused_and_rewritten():
    bad = OK.replace("Massie", "#702 Massie")
    assert any("episode 702" in p for p in S.check(bad))
    assert S.fix_digit_tags("Theo Von #702 and #teen") == "Theo Von episode 702 and #teen"


def test_loaded_verb_refused_unless_allowed():
    t = 'Massie presses Melania: "Where is the money"\n2 of 3 claims played up.\nhttps://litmusreport.com/'
    assert any("presses" in p for p in S.check(t))
    assert any("grills" in p for p in S.check(OK, "Von grills Massie"))
    assert S.check(t, "", allowed=["presses"]) == []


def test_caption_txt_rewrites_digit_tag():
    pkg = {"social_text": "Von #702: x\n2 of 3\nhttps://litmusreport.com/", "description": "https://litmusreport.com/\n#702 #Massie #news"}
    out = caption_txt.build(pkg)
    assert "#702" not in out and "episode 702" in out and "#Massie" in out
