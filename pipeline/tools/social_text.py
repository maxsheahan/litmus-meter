#!/usr/bin/env python3
"""Check (and print) the words that go with a Short on X, Facebook, Instagram and TikTok.

Max, 2026-12-05: "we need words with the x posts". Never post the video alone. package.json carries "social_text":
  line 1  the Short's title line (who, and the quote)
  line 2  the finding, e.g. "6 of 6 claims played it down. Language 1.5 of 5."
  line 3  https://litmusreport.com/
X allows 280 characters and counts any URL as 23. Usage: social_text.py <package.json>; exit 1 with the reason on failure.
"""
import json, re, sys

LINK = "https://litmusreport.com/"
X_LIMIT, X_URL_LEN = 280, 23


def x_length(text):
    return len(re.sub(r"https?://\S+", "x" * X_URL_LEN, text))


def check(text):
    problems = []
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
    if len(sys.argv) != 2:
        sys.exit("usage: social_text.py <package.json>")
    text = json.load(open(sys.argv[1])).get("social_text", "")
    if not text.strip():
        sys.exit("social_text: package.json has no social_text (Max 2026-12-05: never post a video without words)")
    problems = check(text)
    import punch_text  # Max 2026-12-18: line 1 is a punchline (the speaker's own words or a flagged hook), never a summary
    problems += punch_text.problems(sys.argv[1], ["social_text"])
    if problems:
        sys.exit("social_text: " + "; ".join(problems))
    print(text.strip())


if __name__ == "__main__":
    main()
