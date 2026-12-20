#!/usr/bin/env python3
"""Check (and print) the words that go with a Short on X, Facebook, Instagram and TikTok.

Max, 2026-12-05: "we need words with the x posts". Never post the video alone. package.json carries "social_text":
  line 1  the Short's title line (who, and the quote)
  line 2  the finding, e.g. "6 of 6 claims played it down. Language 1.5 of 5."
  line 3  https://litmusreport.com/
X allows 280 characters and counts any URL as 23. Usage: social_text.py <package.json> [--allow-verb <verb> ...]; exit 1 with the reason on failure.
Two more gates from the 12-19 Massie Short: a "#702" would post as a hashtag (write "episode 702"), and a loaded verb in the title
or line 1 (presses, grills, slams, destroys...) says more than the tape shows: use the tape's own verb (asks, says), or pass
--allow-verb <verb> for one deliberate use.
"""
import json, re, sys

LINK = "https://litmusreport.com/"
X_LIMIT, X_URL_LEN = 280, 23


def x_length(text):
    return len(re.sub(r"https?://\S+", "x" * X_URL_LEN, text))


LOADED_VERBS = ("presses", "pressed", "pressing", "grills", "grilled", "slams", "slammed", "destroys", "destroyed", "blasts", "blasted",
                "torches", "shreds", "eviscerates", "demolishes", "humiliates", "busts", "exposes")
DIGIT_TAG = re.compile(r"(?<!\w)#(\d+)")


def fix_digit_tags(text):
    """'#702' becomes 'episode 702': a hashtag of digits is a dead tag on every platform (Massie Short, 2026-12-19)."""
    return DIGIT_TAG.sub(r"episode \1", text or "")


def loaded_verbs(text, allowed=()):
    words = re.findall(r"[A-Za-z']+", (text or "").lower())
    return sorted({w for w in words if w in LOADED_VERBS and w not in {a.lower() for a in allowed}})


def check(text, title="", allowed=()):
    problems = []
    if DIGIT_TAG.search(text) or DIGIT_TAG.search(title):
        problems.append("a #<digits> posts as a hashtag: write 'episode 702', not '#702' (fix_digit_tags)")
    bad = loaded_verbs((text.strip().splitlines() or [""])[0] + " " + title, allowed)
    if bad:
        problems.append("loaded verb(s) %s say more than the tape shows: use what was said (asks, says) or --allow-verb" % ", ".join(bad))
    lines = [l for l in text.strip().splitlines() if l.strip()]
    if len(lines) < 3:
        problems.append(f"needs 3 lines (title, finding, link), has {len(lines)}")
    if not lines or lines[-1].strip() != LINK:
        problems.append(f"last line must be {LINK}")
    if len(lines) >= 2 and not re.search(r"\d+ of \d+|[Tt]op \d+", lines[1]):
        problems.append("line 2 must state the count, e.g. '6 of 6 claims played it down.' (a flattery countdown: 'The week's top 5, scored line by line.')")
    if "[" in text or "?]" in text:
        problems.append("contains an unresolved transcript mark like [defended?]")
    if x_length(text) > X_LIMIT:
        problems.append(f"{x_length(text)} characters on X, limit {X_LIMIT}")
    return problems


def main():
    argv = sys.argv[1:]
    allowed = [argv[i + 1] for i, a in enumerate(argv) if a == "--allow-verb" and i + 1 < len(argv)]
    pos = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1] == "--allow-verb")]
    if len(pos) != 1:
        sys.exit("usage: social_text.py <package.json> [--allow-verb <verb> ...]")
    pkg = json.load(open(pos[0]))
    text = pkg.get("social_text", "")
    if not text.strip():
        sys.exit("social_text: package.json has no social_text (Max 2026-12-05: never post a video without words)")
    problems = check(text, pkg.get("title", ""), allowed)
    import punch_text  # Max 2026-12-18: line 1 is a punchline (the speaker's own words or a flagged hook), never a summary
    problems += punch_text.problems(pos[0], ["social_text"])
    if problems:
        sys.exit("social_text: " + "; ".join(problems))
    print(text.strip())


if __name__ == "__main__":
    main()
