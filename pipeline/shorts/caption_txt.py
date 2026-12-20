#!/usr/bin/env python3
"""Write caption.txt from package.json (Max 2026-12-17: every Short ships a paste-ready TikTok caption, at most 5 hashtags).

Usage: caption_txt.py <package.json> <caption.txt>
caption.txt = the TikTok caption (package social_text, then up to 5 hashtags taken from the description) followed by
"--- YouTube description ---" and the description and tags, the layout crosspost_*.py and the review page read.
"""
import json, os, re, sys

MAX_HASHTAGS = 5


def fix_digit_tags(t):
    """'#702' would post as a hashtag: 'episode 702' (Massie Short 2026-12-19)."""
    return re.sub(r"(?<!\w)#(\d+)", r"episode \1", t or "")


def build(pkg):
    desc = fix_digit_tags(pkg.get("description", ""))
    tags = list(dict.fromkeys(re.findall(r"(?<!\w)#\w+", desc)))[:MAX_HASHTAGS]
    tk = fix_digit_tags(pkg.get("social_text", "")).strip()
    tk = re.sub(r"(?<!\w)#\w+", "", tk).strip()
    out = tk + ("\n\n" + " ".join(tags) if tags else "")
    yt = desc.strip() + ("\n\nTags: " + ", ".join(pkg.get("tags", [])) if pkg.get("tags") else "")
    return out + "\n\n--- YouTube description ---\n" + yt + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    pkg = json.load(open(sys.argv[1]))
    # Max 2026-12-18: line 1 of the caption is the speaker's own punchline, never a summary (punchline_gate.mjs)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
    import punch_text
    bad = punch_text.problems(sys.argv[1], ["social_text", "description"])
    if bad:
        sys.exit("caption_txt: " + "; ".join(bad))
    open(sys.argv[2], "w").write(build(pkg))
