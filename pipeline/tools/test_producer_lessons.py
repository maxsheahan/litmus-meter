"""The Massie Short lessons are wired only if the running prompt names the tool that enforces them (Max rule 18: lessons are code, not notes).
Each lesson here has (a) a phrase in producer.md and (b) the enforcing file on disk. Run: python3 -m pytest pipeline/tools/test_producer_lessons.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..")
PROMPT = open(os.path.join(P, "prompts", "producer.md"), encoding="utf8").read()

WIRED = {   # lesson: (phrase in producer.md, enforcing file relative to pipeline/)
    1: ("format_gate.py", "tools/format_gate.py"),
    2: ("Text only", "prompts/producer.md"),
    3: ("check_marks.py out/dash-spec.json", "tools/check_marks.py"),
    4: ("Mac fetch of a PADDED window", "tools/clip_window.py"),
    5: ("clip_window.py inpoint", "tools/clip_window.py"),
    6: ("align_words.py align", "tools/align_words.py"),
    7: ("refuses a words file that is not aligned", "analysis/litmus_analysis/make_fixture.py"),
    8: ("stray one-word cross-turn", "analysis/litmus_analysis/conversation.py"),
    9: ("claude-queue.py --batch bundle", "tools/claude-queue.py"),
    10: ("meter_up.py", "tools/meter_up.py"),
    12: ("asked nothing about this one", "tools/friendly_end.py"),
    15: ("Words belong to the speaker who said them", "tools/punchline_gate.mjs"),
    16: ("never presses, grills, slams", "tools/social_text.py"),
    18: ("S9 no call badge", "tools/check_marks.py"),
    19: ("apad", "tools/thumb_open.py"),
    20: ("--check-inputs", "shorts/shorts_rubric.py"),
    21: ("Start the dash2 analysis in the background", "tools/funnel_par.py"),
    22: ("/mnt/project-files/<short>/", "prompts/producer.md"),
    23: ("review_status.py", "tools/review_status.py"),
    28: ("interview_cold_open.py cut", "tools/interview_cold_open.py"),
    "28b": ("interview_cold_open.py join-check", "tools/interview_cold_open.py"),
    27: ("interview_cold_open.py check", "tools/interview_cold_open.py"),
}


def test_every_wired_lesson_is_in_the_prompt_and_its_enforcer_exists():
    missing = [n for n, (phrase, f) in WIRED.items() if phrase not in PROMPT or not os.path.exists(os.path.join(P, f))]
    assert not missing, f"lessons not wired in producer.md or missing their enforcer: {missing}"


def test_efficiency_rules_are_in_the_prompt():
    for phrase in ("Plan text to Max first, then build once", "Never re-score for a card fix", "done / running / next tracker"):
        assert phrase in PROMPT
